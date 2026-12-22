"""서비스 토큰(플랫폼 서비스용 단일 파일) — 원본: lib.iam-common `iam_common/service_token.py`.

이 파일은 플랫폼 서비스에 **같은 내용으로** 들어간다. 고칠 때는 lib.iam-common 에서 고치고
`tools/patch_platform.py` 로 다시 퍼뜨린다(서비스에서 직접 고치지 않는다).

서비스가 공용 시크릿(JWT_SECRET)으로 `svc:` 토큰을 직접 서명하던 것을 대신한다. IAM 에 등록한 서비스
클라이언트 자격으로 `POST /auth/token`(client_credentials)을 불러 RS256 토큰을 받고 만료 직전까지 캐시한다.

설정(Flask config 에 없으면 환경 변수에서 읽는다) — 셋이 모두 있어야 켜진다:
  IAM_TOKEN_URL       예: http://iam-auth.oncloud-ai-iam.svc.cluster.local:8200/api/v1/auth/token
  IAM_CLIENT_ID       등록된 서비스 클라이언트 id. 토큰의 `sub` 는 `svc:<id>` 가 된다.
  IAM_CLIENT_SECRET   그 비밀값

쓰는 법:

    token = iam_service.require_client_token(current_app.config)

공용 시크릿으로 직접 서명하는 경로는 없다(받는 쪽이 HS256 을 받지 않는다). 자격이 없거나 발급하지 못하면
`ServiceTokenUnavailable` 이 난다 — 호출부가 자기 오류로 바꿔 올리거나 그대로 둔다.

사용자를 대신하는 토큰(스케줄 실행 · 배치)은 `delegated_token(config, user_id)`, 사람 없는 에이전트 실행은
`agent_run_token(config, agent_id, source, ttl)` 로 받는다(`POST /auth/delegate`).

`client_token` · `delegated_token` · `agent_run_token` 은 자격이 없거나 발급하지 못하면 None 을 돌려준다(경고 로그).
못 받은 것을 그냥 넘기지 않으려면 `require_client_token` 을 쓴다.
"""

import base64
import json
import logging
import os
import threading
import time
import urllib.error
import urllib.parse
import urllib.request

log = logging.getLogger(__name__)

_lock = threading.Lock()
#: (token_url, client_id) → (token, expires_at)
_cache: dict[tuple, tuple[str, float]] = {}
#: 발급 실패 뒤 다시 시도하기까지 — 닿지 않는 IAM 을 요청마다 두드리지 않는다.
_RETRY_AFTER = 15.0
_failed_at: dict[tuple, float] = {}


def _setting(config, name: str):
    value = config.get(name) if config is not None else None
    if value in (None, ""):
        value = os.environ.get(name)
    return value if value not in (None, "") else None


def configured(config) -> bool:
    return all(_setting(config, k) for k in ("IAM_TOKEN_URL", "IAM_CLIENT_ID", "IAM_CLIENT_SECRET"))


def _fetch(url: str, client_id: str, secret: str, timeout: float) -> tuple[str, float]:
    basic = base64.b64encode(f"{client_id}:{secret}".encode()).decode()
    req = urllib.request.Request(  # noqa: S310 (설정한 주소)
        url,
        data=urllib.parse.urlencode({"grant_type": "client_credentials"}).encode(),
        headers={
            "Authorization": f"Basic {basic}",
            "Content-Type": "application/x-www-form-urlencoded",
        },
        method="POST",
    )
    with urllib.request.urlopen(req, timeout=timeout) as resp:  # noqa: S310
        body = json.loads(resp.read().decode("utf-8"))
    token = body.get("access_token")
    if not token:
        raise ValueError("응답에 access_token 이 없습니다.")
    return token, time.time() + float(body.get("expires_in", 300))


def client_token(config, *, skew: float = 30.0, timeout: float = 5.0) -> str | None:
    """IAM 서비스 클라이언트 토큰. 자격이 없거나 발급하지 못하면 None."""
    url = _setting(config, "IAM_TOKEN_URL")
    client_id = _setting(config, "IAM_CLIENT_ID")
    secret = _setting(config, "IAM_CLIENT_SECRET")
    if not (url and client_id and secret):
        return None
    key = (url, client_id)
    with _lock:
        now = time.time()
        found = _cache.get(key)
        if found and now < found[1] - skew:
            return found[0]
        if now - _failed_at.get(key, 0.0) < _RETRY_AFTER:
            return None
        try:
            found = _fetch(url, client_id, secret, timeout)
        except urllib.error.HTTPError as exc:
            log.warning("IAM 서비스 토큰 발급 실패(%s, client=%s)", exc.code, client_id)
        except Exception as exc:  # noqa: BLE001 - 연결 실패·형식 오류 모두 예전 경로로
            log.warning("IAM 서비스 토큰 발급 실패(client=%s): %s", client_id, exc)
        else:
            _cache[key] = found
            _failed_at.pop(key, None)
            return found[0]
        _failed_at[key] = now
        return None


class ServiceTokenUnavailable(RuntimeError):
    """IAM 서비스 토큰을 받지 못했다 — 자격(IAM_TOKEN_URL · IAM_CLIENT_ID · IAM_CLIENT_SECRET)이 없거나 발급 실패."""


def require_client_token(config, *, timeout: float = 5.0) -> str:
    """IAM 서비스 클라이언트 토큰. 받지 못하면 `ServiceTokenUnavailable` — 공용 시크릿 서명으로 내려가지 않는다."""
    token = client_token(config, timeout=timeout)
    if token:
        return token
    if not configured(config):
        raise ServiceTokenUnavailable(
            "IAM 서비스 클라이언트 자격이 없습니다(IAM_TOKEN_URL · IAM_CLIENT_ID · IAM_CLIENT_SECRET)."
        )
    raise ServiceTokenUnavailable("IAM 에서 서비스 토큰을 받지 못했습니다.")


def _delegate(config, body: dict, timeout: float) -> str | None:
    """`POST /auth/delegate` — 이 서비스의 클라이언트 토큰으로 부른다. 실패하면 None."""
    url = _setting(config, "IAM_DELEGATE_URL")
    if not url:
        token_url = _setting(config, "IAM_TOKEN_URL") or ""
        if not token_url.endswith("/token"):
            return None
        url = token_url[: -len("/token")] + "/delegate"
    bearer = client_token(config, timeout=timeout)
    if not bearer:
        return None
    req = urllib.request.Request(  # noqa: S310 (설정한 주소)
        url,
        data=json.dumps(body).encode("utf-8"),
        headers={"Authorization": f"Bearer {bearer}", "Content-Type": "application/json"},
        method="POST",
    )
    try:
        with urllib.request.urlopen(req, timeout=timeout) as resp:  # noqa: S310
            return json.loads(resp.read().decode("utf-8")).get("token") or None
    except urllib.error.HTTPError as exc:
        log.warning("IAM 위임 토큰 발급 실패(%s, client=%s)", exc.code, _setting(config, "IAM_CLIENT_ID"))
    except Exception as exc:  # noqa: BLE001
        log.warning("IAM 위임 토큰 발급 실패(client=%s): %s", _setting(config, "IAM_CLIENT_ID"), exc)
    return None


def delegated_token(
    config, user_id: str | None, *, ttl_seconds: int | None = None, context: dict | None = None, timeout: float = 5.0
) -> str | None:
    """사용자를 대신해 부를 토큰(스케줄 실행 · 배치) — 클라이언트에 범위 `iam.token.delegate` 가 있어야 한다.

    역할 · 권한은 IAM 이 **지금의 사용자**에서 다시 읽는다(저장해 둔 옛 역할을 싣지 않는다). 자격이 없거나,
    사용자가 없거나, 발급하지 못하면 None — 호출부가 서비스 토큰으로 내려가거나 실패로 처리한다.
    캐시하지 않는다(작업마다 한 번 받는 토큰이다).
    """
    if not user_id or not configured(config):
        return None
    body: dict = {"userId": user_id}
    if ttl_seconds:
        body["ttlSeconds"] = int(ttl_seconds)
    if context:
        body["context"] = context
    return _delegate(config, body, timeout)


def agent_run_token(config, agent_id: str, source: str, ttl_seconds: int, *, timeout: float = 5.0) -> str | None:
    """사람 없는 에이전트 실행의 실행기 토큰(`sub: ext:<source>`) — 범위 `iam.token.agent-run`. 못 받으면 None."""
    if not configured(config):
        return None
    body = {"agentRun": {"agentId": agent_id, "source": source}, "ttlSeconds": int(ttl_seconds)}
    return _delegate(config, body, timeout)


def reset() -> None:
    """캐시를 비운다(테스트용)."""
    with _lock:
        _cache.clear()
        _failed_at.clear()
