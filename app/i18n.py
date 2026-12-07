"""API 오류 응답 메시지 다국어화(콘솔 i18n 계약의 서버 쪽).

콘솔(api-client)은 요청마다 `Accept-Language: <ko|en|ja|zh|es>` 를 보낸다. 오류 응답(4xx/5xx)의
JSON 본문 `message` 를 그 언어로 바꿔 돌려준다. 원문(한국어)은 코드에 그대로 두고, 번역은 같은
폴더의 `i18n_messages.py`(CATALOG 상수)에 있다 — 파일을 읽지 않는 파이썬 모듈이라 파일시스템 접근을
막는 서비스 가드 테스트에도 걸리지 않는다.

- `exact`: 한국어 원문 → 언어별 번역.
- `patterns`: f-string 처럼 값이 끼는 메시지. 정규식으로 원문을 맞추고 `{0}`.. 자리에 값을 넣는다.
- 카탈로그에 없거나 맞는 패턴이 없으면 원문 그대로 둔다(기본 언어 ko).
- 2xx 응답은 건드리지 않는다 — 정상 본문의 `message` 는 커밋 메시지·대화 내용 같은 데이터일 수 있다.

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


def request_lang() -> str:
    """Accept-Language 에서 지원 언어 하나를 고른다(q 값 순서는 머리글 순서를 따른다)."""
    header = request.headers.get("Accept-Language", "") if request else ""
    for part in header.split(","):
        code = part.split(";", 1)[0].strip().lower()[:2]
        if code in SUPPORTED_LANGS:
            return code
    return DEFAULT_LANG


@lru_cache(maxsize=1)
def _catalog():
    exact = CATALOG.get("exact", {})
    patterns = []
    for item in CATALOG.get("patterns", []):
        try:
            patterns.append((re.compile(item["re"], re.DOTALL), item))
        except (re.error, KeyError):
            continue
    # 고정 글자가 많은(더 구체적인) 패턴을 먼저 본다.
    patterns.sort(key=lambda p: -len(re.sub(r"\{\d+\}", "", p[1].get("ko", ""))))
    return exact, patterns


def translate(message: str, lang: str | None = None) -> str:
    """한국어 원문 메시지를 lang 으로. 모르는 메시지는 그대로 돌려준다."""
    lang = lang or request_lang()
    if lang == DEFAULT_LANG or not isinstance(message, str) or not message:
        return message
    exact, patterns = _catalog()
    hit = exact.get(message)
    if hit and hit.get(lang):
        return hit[lang]
    for rx, item in patterns:
        m = rx.match(message)
        if m and item.get(lang):
            try:
                return item[lang].format(*m.groups())
            except (IndexError, KeyError, ValueError):
                return message
    return message


def register_i18n(app) -> None:
    """오류 응답 본문의 message 를 요청 언어로 바꾸는 after_request 훅을 단다."""

    @app.after_request
    def _localize_error(response):
        if response.status_code < 400 or response.direct_passthrough or not response.is_json:
            return response
        lang = request_lang()
        response.vary.add("Accept-Language")
        if lang == DEFAULT_LANG:
            return response
        data = response.get_json(silent=True)
        if not isinstance(data, dict) or not isinstance(data.get("message"), str):
            return response
        localized = translate(data["message"], lang)
        if localized != data["message"]:
            data["message"] = localized
            response.set_data(json.dumps(data, ensure_ascii=False))
        return response
