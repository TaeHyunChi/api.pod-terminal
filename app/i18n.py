"""API 오류 응답 메시지 다국어화(콘솔 i18n 계약의 서버 쪽).

콘솔(api-client)은 요청마다 `Accept-Language: <ko|en|ja|zh|es>` 를 보낸다. 오류 응답(4xx/5xx)의
JSON 본문 `message` 를 그 언어로 바꿔 돌려준다. 원문(한국어)은 코드에 그대로 두고, 번역은 같은
폴더의 `i18n_messages.py`(CATALOG 상수)에 있다 — 파일을 읽지 않는 파이썬 모듈이라 파일시스템 접근을
막는 서비스 가드 테스트에도 걸리지 않는다.

- `exact`: 한국어 원문 → 언어별 번역.
- `patterns`: f-string 처럼 값이 끼는 메시지. 정규식으로 원문을 맞추고 `{0}`.. 자리에 값을 넣는다.
- `terms`: 메시지 자리에 끼는 한국어 값(예: "이 에이전트"). 패턴에 맞으면 끼운 값도 terms · exact · 패턴(한 단계)으로 바꾼다
  — 다른 서비스에서 받은 오류를 덧붙인 메시지("… 실패: <받은 메시지>")도 그렇게 바뀐다.
- 카탈로그는 모든 서비스가 같은 것(전 서비스 메시지 합본)을 쓴다 — 다른 서비스의 오류를 그대로 넘겨도 번역된다.
- 카탈로그에 없거나 맞는 패턴이 없으면 원문 그대로 둔다(기본 언어 ko).
- 2xx 응답은 `message` 를 건드리지 않는다(커밋 메시지·대화 내용 같은 데이터일 수 있다). 안내 필드(DATA_KEYS:
  reason · problems · warnings · hint · note …)만, 그것도 카탈로그에 있는 문구일 때만 바꾼다.
- SSE(text/event-stream) 응답은 `event: error` 의 data 와 `{"error": {...}}` 의 message 만 바꾼다(스트림을 감싸서).

이 파일은 모든 api.* 서비스에 같은 내용으로 들어간다. 카탈로그는 저장소 루트의
`scripts/i18n/build_server_catalogs.py` 가 소스에서 다시 만든다(메시지를 추가·수정하면 다시 실행).
"""

from __future__ import annotations

import json
import re
from functools import lru_cache

from flask import request

from .i18n_messages import CATALOG

SUPPORTED_LANGS = ("ko", "en", "ja", "zh", "es")
DEFAULT_LANG = "ko"
#: 2xx 본문에서도 바꾸는 안내 필드 — scripts/i18n/extract.py 의 DATA_KEYS 와 같다.
DATA_KEYS = frozenset(
    {"reason", "reasons", "problems", "warnings", "warning", "hint", "hints", "note", "notes", "caution"}
)
_DATA_KEY_BYTES = tuple(f'"{k}"'.encode() for k in DATA_KEYS)
_HANGUL = re.compile("[\uac00-\ud7a3]")
_MAX_DEPTH = 2


def request_lang() -> str:
    """Accept-Language 에서 지원 언어 하나를 고른다(q 값 순서는 머리글 순서를 따른다)."""
    try:
        header = request.headers.get("Accept-Language", "") if request else ""
    except RuntimeError:  # 요청 밖(스트림 생성기 · 백그라운드 스레드)
        return DEFAULT_LANG
    for part in header.split(","):
        code = part.split(";", 1)[0].strip().lower()[:2]
        if code in SUPPORTED_LANGS:
            return code
    return DEFAULT_LANG


@lru_cache(maxsize=1)
def _catalog():
    exact = CATALOG.get("exact", {})
    terms = CATALOG.get("terms", {})
    patterns = []
    for item in CATALOG.get("patterns", []):
        try:
            patterns.append((re.compile(item["re"], re.DOTALL), item))
        except (re.error, KeyError):
            continue
    # 고정 글자가 많은(더 구체적인) 패턴을 먼저 본다.
    patterns.sort(key=lambda p: -len(re.sub(r"\{\d+\}", "", p[1].get("ko", ""))))
    return exact, terms, patterns


def _lookup(message: str, lang: str, depth: int) -> str | None:
    """번역을 찾으면 그 문자열, 못 찾으면 None."""
    exact, terms, patterns = _catalog()
    hit = exact.get(message) or terms.get(message)
    if hit and hit.get(lang):
        return hit[lang]
    stripped = message.strip()
    if stripped != message:
        found = _lookup(stripped, lang, depth)
        if found is not None:
            return message[: len(message) - len(message.lstrip())] + found + message[len(message.rstrip()):]
    if depth > _MAX_DEPTH:
        return None
    for rx, item in patterns:
        m = rx.match(message)
        if m and item.get(lang):
            values = [_value(g, lang, depth + 1) for g in m.groups()]
            try:
                return item[lang].format(*values)
            except (IndexError, KeyError, ValueError):
                return None
    return None


def _value(value: str, lang: str, depth: int) -> str:
    """패턴에 끼운 값 — 한국어면 terms · exact · 패턴으로 바꿔 본다(못 찾으면 그대로)."""
    if not value or not _HANGUL.search(value):
        return value
    found = _lookup(value, lang, depth)
    return value if found is None else found


def translate(message: str, lang: str | None = None) -> str:
    """한국어 원문 메시지를 lang 으로. 모르는 메시지는 그대로 돌려준다."""
    lang = lang or request_lang()
    if lang == DEFAULT_LANG or not isinstance(message, str) or not message or not _HANGUL.search(message):
        return message
    found = _lookup(message, lang, 0)
    return message if found is None else found


def _localize_data(node, lang: str, in_data_key: bool = False):
    """본문을 돌며 DATA_KEYS 아래 문자열(과 그 리스트)만 바꾼다. 바뀐 게 있으면 (새 값, True)."""
    if isinstance(node, dict):
        changed = False
        out = {}
        for key, value in node.items():
            new, ch = _localize_data(value, lang, key in DATA_KEYS)
            out[key] = new
            changed |= ch
        return (out if changed else node), changed
    if isinstance(node, list):
        changed = False
        out = []
        for value in node:
            new, ch = _localize_data(value, lang, in_data_key)
            out.append(new)
            changed |= ch
        return (out if changed else node), changed
    if in_data_key and isinstance(node, str):
        new = translate(node, lang)
        return new, new != node
    return node, False


def _localize_error_body(data: dict, lang: str) -> bool:
    changed = False
    if isinstance(data.get("message"), str):
        new = translate(data["message"], lang)
        if new != data["message"]:
            data["message"], changed = new, True
    err = data.get("error")
    if isinstance(err, dict) and isinstance(err.get("message"), str):  # OpenAI 호환 형식
        new = translate(err["message"], lang)
        if new != err["message"]:
            err["message"], changed = new, True
    elif isinstance(err, str):
        new = translate(err, lang)
        if new != err:
            data["error"], changed = new, True
    return changed


_SSE_DATA = re.compile(r"^data: ?(.*)$")


def _localize_sse_chunk(chunk: str, lang: str) -> str:
    """한 조각 안의 이벤트들 — error 이벤트의 data 와 {"error": {...}} 의 message 만 바꾼다."""
    lines = chunk.split("\n")
    event = "message"
    for i, line in enumerate(lines):
        if line.startswith("event:"):
            event = line[6:].strip()
            continue
        if line == "":
            event = "message"
            continue
        m = _SSE_DATA.match(line)
        if not m or not _HANGUL.search(line):
            continue
        try:
            data = json.loads(m.group(1))
        except ValueError:
            continue
        if not isinstance(data, dict):
            continue
        changed = False
        if event == "error":
            changed = _localize_error_body(data, lang)
        elif isinstance(data.get("error"), (dict, str)):
            holder = {"error": data["error"]}
            changed = _localize_error_body(holder, lang)
            data["error"] = holder["error"]
        if changed:
            lines[i] = "data: " + json.dumps(data, ensure_ascii=False)
    return "\n".join(lines)


def localize_stream(chunks, lang: str):
    """SSE 본문 이터러블을 감싼다 — 오류 이벤트의 메시지만 lang 으로(요청 밖에서 돌아도 된다)."""
    try:
        for chunk in chunks:
            if isinstance(chunk, bytes):
                if b"error" in chunk:
                    try:
                        chunk = _localize_sse_chunk(chunk.decode("utf-8"), lang).encode("utf-8")
                    except UnicodeDecodeError:
                        pass
            elif isinstance(chunk, str) and "error" in chunk:
                chunk = _localize_sse_chunk(chunk, lang)
            yield chunk
    finally:
        close = getattr(chunks, "close", None)
        if close is not None:
            close()


def register_i18n(app) -> None:
    """응답의 사용자 안내 문구를 요청 언어로 바꾸는 after_request 훅을 단다."""

    @app.after_request
    def _localize(response):
        lang = request_lang()
        response.vary.add("Accept-Language")
        if lang == DEFAULT_LANG:
            return response
        if response.mimetype == "text/event-stream":
            if response.is_streamed:
                response.response = localize_stream(response.response, lang)
            return response
        if response.direct_passthrough or response.is_streamed or not response.is_json:
            return response
        if response.status_code < 400:
            raw = response.get_data()
            if not any(k in raw for k in _DATA_KEY_BYTES):
                return response
            data = response.get_json(silent=True)
            new, changed = _localize_data(data, lang)
            if changed:
                response.set_data(json.dumps(new, ensure_ascii=False))
            return response
        data = response.get_json(silent=True)
        if not isinstance(data, dict):
            return response
        changed = _localize_error_body(data, lang)
        new, data_changed = _localize_data(data, lang)
        if changed or data_changed:
            response.set_data(json.dumps(new, ensure_ascii=False))
        return response
