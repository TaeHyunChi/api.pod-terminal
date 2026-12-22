"""IAM 토큰 검증(플랫폼 서비스용 단일 파일) — 원본: lib.iam-common `iam_common/verifier.py`.

이 파일은 모든 플랫폼 서비스에 **같은 내용으로** 들어간다. 고칠 때는 lib.iam-common 에서 고치고
`tools/sync-platform.sh` 로 다시 퍼뜨린다(서비스에서 직접 고치지 않는다).

IAM 이 서명한 RS256 토큰을 받는다(`IAM_JWKS_URL` 이 있어야 한다). 예전 공용 시크릿(JWT_SECRET)으로
서명한 HS256 토큰은 기본으로 받지 않는다 — `IAM_ACCEPT_LEGACY_HS256=true` 를 명시한 곳(IAM 없는 예전
설치 · 공용 키로 토큰을 만드는 테스트)에서만 받는다.

설정(Flask config 에 없으면 환경 변수에서 읽는다):
  IAM_ISSUER      RS256 토큰의 `iss`. 예: https://api.example.com/api/v1
  IAM_JWKS_URL    IAM 공개키 주소. 예: http://iam-auth.oncloud-ai-iam.svc:8200/api/v1/.well-known/jwks.json
  IAM_AUDIENCE    이 서비스가 속한 솔루션 id(기본 platform). RS256 토큰의 `aud` 에 들어 있어야 한다.
                  쉼표로 여러 개를 주면 그중 하나만 맞아도 받는다 — 다른 솔루션 콘솔의 토큰으로도 불리는
                  서비스가 쓴다(예: toolgateway,platform).
  IAM_ACCEPT_LEGACY_HS256   true 면 HS256 도 받는다(기본 false — 2026-12-22 전환 완료 뒤 기본을 뒤집었다).
  JWT_SECRET · JWT_ISSUER · JWT_AUDIENCE   예전 HS256 검증 설정.
"""


import json
import logging
import os
import threading
import time
import urllib.request
from collections.abc import Callable

import jwt

log = logging.getLogger(__name__)

#: 지원하는 토큰 계약 버전(`ver` 클레임).
SUPPORTED_VERSIONS = (1,)


class TokenError(Exception):
    """검증 실패. `code` 는 기존 서비스들이 쓰던 오류 코드와 같다."""

    def __init__(self, code: str, message: str):
        super().__init__(message)
        self.code = code
        self.message = message


class JwksCache:
    """JWKS 를 받아 kid → 공개키로 캐시한다.

    - `ttl` 초 동안은 다시 받지 않는다.
    - 모르는 kid 를 만나면 즉시 한 번 다시 받는다(키 교체 직후). 단 `min_refresh` 초에 한 번만 —
      아무 kid 나 넣은 토큰으로 IAM 을 두드리게 만들 수 없도록.
    - 다시 받기에 실패하면 가진 키를 계속 쓴다. IAM 이 잠시 멈춰도 검증은 이어진다.
    """

    def __init__(
        self,
        url: str | None = None,
        *,
        loader: Callable[[], dict] | None = None,
        ttl: float = 300.0,
        min_refresh: float = 30.0,
        timeout: float = 5.0,
    ):
        if not url and not loader:
            raise ValueError("JWKS url 또는 loader 가 필요합니다.")
        self._url = url
        self._loader = loader
        self._ttl = ttl
        self._min_refresh = min_refresh
        self._timeout = timeout
        self._keys: dict[str, object] = {}
        self._fetched_at = 0.0
        self._lock = threading.Lock()

    def _load(self) -> dict:
        if self._loader:
            return self._loader()
        with urllib.request.urlopen(self._url, timeout=self._timeout) as resp:  # noqa: S310 (설정한 주소)
            return json.loads(resp.read().decode("utf-8"))

    def _refresh(self) -> None:
        try:
            document = self._load()
            keys = {}
            for item in document.get("keys", []):
                if item.get("kty") != "RSA" or not item.get("kid"):
                    continue
                keys[item["kid"]] = jwt.PyJWK.from_dict(item).key
            if keys:
                self._keys = keys
        except Exception as exc:  # 네트워크·형식 오류 — 가진 키로 계속 간다
            log.warning("JWKS 를 받지 못했습니다(%s). 캐시한 키 %d개로 계속합니다.", exc, len(self._keys))
        finally:
            self._fetched_at = time.monotonic()

    def get(self, kid: str):
        now = time.monotonic()
        with self._lock:
            age = now - self._fetched_at
            if not self._keys or age > self._ttl:
                self._refresh()
            elif kid not in self._keys and age > self._min_refresh:
                self._refresh()
            return self._keys.get(kid)


class TokenVerifier:
    """IAM 토큰 검증기.

    issuer        — 기대하는 `iss`. RS256 토큰에는 필수로 검사한다.
    audience      — 이 서비스가 속한 솔루션 id(문자열 또는 목록 — 목록이면 하나만 맞으면 된다).
                    토큰 `aud` 에 들어 있어야 한다. None 이면 검사하지 않는다
                    (IAM 자신의 서비스처럼 모든 솔루션의 토큰을 받는 경우).
    jwks          — JwksCache. 없으면 RS256 토큰을 받지 않는다.
    legacy_secret — 예전 HS256 공용 시크릿. 없으면 HS256 토큰을 받지 않는다.
    """

    def __init__(
        self,
        *,
        issuer: str | None = None,
        audience: str | list[str] | tuple[str, ...] | None = None,
        jwks: JwksCache | None = None,
        legacy_secret: str | None = None,
        legacy_issuer: str | None = None,
        legacy_audience: str | None = None,
        leeway: float = 0.0,
    ):
        self.issuer = issuer
        self.audience = audience
        self.jwks = jwks
        self.legacy_secret = legacy_secret or None
        self.legacy_issuer = legacy_issuer
        self.legacy_audience = legacy_audience
        self.leeway = leeway

    @property
    def configured(self) -> bool:
        return bool(self.jwks or self.legacy_secret)

    def verify(self, token: str) -> dict:
        if not self.configured:
            log.error("검증 키(JWKS · 시크릿)가 설정되지 않아 토큰을 검증할 수 없습니다.")
            raise TokenError("AUTH_NOT_CONFIGURED", "서버 인증 설정이 올바르지 않습니다.")
        try:
            header = jwt.get_unverified_header(token)
        except jwt.InvalidTokenError as exc:
            log.info("invalid token header: %s", exc)
            raise TokenError("INVALID_TOKEN", "유효하지 않은 토큰입니다.") from None

        alg = header.get("alg")
        try:
            if alg == "RS256" and self.jwks:
                return self._verify_rs256(token, header)
            if alg == "HS256" and self.legacy_secret:
                return self._verify_legacy(token)
        except jwt.ExpiredSignatureError:
            raise TokenError("TOKEN_EXPIRED", "토큰이 만료되었습니다.") from None
        except jwt.InvalidTokenError as exc:
            log.info("invalid token: %s", exc)
            raise TokenError("INVALID_TOKEN", "유효하지 않은 토큰입니다.") from None
        log.info("받지 않는 서명 알고리즘: %s", alg)
        raise TokenError("INVALID_TOKEN", "유효하지 않은 토큰입니다.")

    def _verify_rs256(self, token: str, header: dict) -> dict:
        kid = header.get("kid")
        key = self.jwks.get(kid) if kid else None
        if key is None:
            raise jwt.InvalidTokenError(f"알 수 없는 kid: {kid!r}")
        options = {"require": ["exp", "iss", "sub"]}
        kwargs: dict = {}
        if self.issuer:
            kwargs["issuer"] = self.issuer
        if self.audience:
            # 목록이면 그중 하나만 토큰 `aud` 에 있어도 통과한다(PyJWT 동작).
            kwargs["audience"] = (
                self.audience if isinstance(self.audience, str) else list(self.audience)
            )
        else:
            options["verify_aud"] = False
        claims = jwt.decode(
            token, key, algorithms=["RS256"], options=options, leeway=self.leeway, **kwargs
        )
        version = claims.get("ver", 1)
        if version not in SUPPORTED_VERSIONS:
            raise jwt.InvalidTokenError(f"지원하지 않는 토큰 버전: {version!r}")
        return claims

    def _verify_legacy(self, token: str) -> dict:
        options = {"require": ["exp"]}
        kwargs: dict = {}
        if self.legacy_audience:
            kwargs["audience"] = self.legacy_audience
        else:
            options["verify_aud"] = False
        if self.legacy_issuer:
            kwargs["issuer"] = self.legacy_issuer
        claims = jwt.decode(
            token,
            self.legacy_secret,
            algorithms=["HS256"],
            options=options,
            leeway=self.leeway,
            **kwargs,
        )
        claims.setdefault("_legacy", True)
        return claims


# --- 서비스에서 쓰는 진입점 -------------------------------------------------------------------

_verifiers: dict[tuple, TokenVerifier] = {}
_verifiers_lock = threading.Lock()


def _setting(config, name: str):
    value = config.get(name) if config is not None else None
    if value in (None, ""):
        value = os.environ.get(name)
    return value if value not in (None, "") else None


def _audiences(value) -> tuple[str, ...] | None:
    """`IAM_AUDIENCE` → 받는 대상 목록. 쉼표·공백으로 나눈다. 비면 None(검사하지 않음)."""
    if value is None:
        return None
    if isinstance(value, (list, tuple, set)):
        items = [str(v).strip() for v in value]
    else:
        items = str(value).replace(",", " ").split()
    items = tuple(dict.fromkeys(i for i in items if i))
    return items or None


def _truthy(value, default: bool) -> bool:
    if value is None:
        return default
    if isinstance(value, bool):
        return value
    return str(value).strip().lower() in ("1", "true", "yes", "on")


def verifier_for(config, *, verify_aud: bool = True) -> TokenVerifier:
    """설정에 맞는 검증기(프로세스 안에서 설정 값별로 하나 — JWKS 캐시를 요청 사이에 나눠 쓴다)."""
    accept_legacy = _truthy(_setting(config, "IAM_ACCEPT_LEGACY_HS256"), False)
    key = (
        _setting(config, "IAM_ISSUER"),
        _setting(config, "IAM_JWKS_URL"),
        _audiences(_setting(config, "IAM_AUDIENCE") or "platform") if verify_aud else None,
        _setting(config, "JWT_SECRET") if accept_legacy else None,
        _setting(config, "JWT_ISSUER"),
        _setting(config, "JWT_AUDIENCE") if verify_aud else None,
    )
    with _verifiers_lock:
        found = _verifiers.get(key)
        if found is None:
            issuer, jwks_url, audience, secret, legacy_issuer, legacy_audience = key
            found = TokenVerifier(
                issuer=issuer,
                audience=audience,
                # 발급자를 모르면 RS256 을 받지 않는다 — 아무 발급자의 토큰이나 통과시키지 않도록.
                jwks=JwksCache(jwks_url) if (jwks_url and issuer) else None,
                legacy_secret=secret,
                legacy_issuer=legacy_issuer,
                legacy_audience=legacy_audience,
            )
            _verifiers[key] = found
        return found


def decode(token: str, config, *, verify_aud: bool = True) -> dict:
    """토큰을 검증해 클레임을 돌려준다. 실패하면 TokenError(code, message).

    verify_aud=False — 예전 코드가 `aud` 를 보지 않던 자리(WebSocket `?token=` 등)에서 쓴다.
    """
    claims = verifier_for(config, verify_aud=verify_aud).verify(token)
    return _with_service_admin(claims, config)


#: 이 범위를 가진 서비스 토큰은 플랫폼 서비스에서 관리자 Role 을 가진 호출자로 대우한다.
SERVICE_ADMIN_SCOPE = "iam.service.admin"


def _with_service_admin(claims: dict, config) -> dict:
    """IAM 이 발급한 서비스 토큰이 `iam.service.admin` 범위를 가지면 관리자 Role 을 실어 돌려준다.

    스케줄러(Airflow)와 다른 솔루션의 백엔드는 예전에 공용 키로 관리자 Role 을 적은 토큰을 스스로 서명해 플랫폼을
    불렀다. IAM 의 서비스 토큰에는 역할이 없으므로, 그 자리를 이 범위가 대신한다 — 등록부가 관리자 승인을 거쳐
    클라이언트에만 주는 범위이고, 서비스들의 관리자 판정(`ADMIN_ROLE_ID in roleIds`)은 그대로 둔다.

    사람 토큰(`typ: user` · `agent`)과 공용 키 토큰에는 적용하지 않는다 — 권한 목록에 이 키를 적어 넣어도
    관리자가 되지 않는다.
    """
    if claims.get("_legacy") or claims.get("typ") != "service":
        return claims
    if SERVICE_ADMIN_SCOPE not in (claims.get("permissions") or []):
        return claims
    admin_role = _setting(config, "ADMIN_ROLE_ID") or "seed-admin"
    roles = [r for r in (claims.get("roleIds") or []) if isinstance(r, str)]
    if admin_role not in roles:
        roles.append(admin_role)
    return {**claims, "roleIds": roles}
