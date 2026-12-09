"""오류·안내 문구 다국어 훅(app/i18n.py) — scripts/i18n/test_i18n_template.py 가 모든 api.* 에 같은 내용으로 넣는다.

서비스 앱 없이 작은 Flask 앱에 훅만 달아 본다(카탈로그는 전 서비스 합본이라 아래 문구가 어디에나 있다).
"""

import json

from flask import Flask, Response, jsonify

from app.i18n import localize_stream, register_i18n, translate

AUTH_KO = "Authorization: Bearer <token> 헤더가 필요합니다."


def _app():
    app = Flask(__name__)
    register_i18n(app)

    @app.get("/err")
    def err():
        return jsonify({"code": "UNAUTHORIZED", "message": AUTH_KO}), 401

    @app.get("/openai-err")
    def openai_err():
        return jsonify({"error": {"message": AUTH_KO, "type": "auth"}}), 401

    @app.get("/ok")
    def ok():
        return jsonify({"message": AUTH_KO, "problems": [AUTH_KO, "모르는 문구"], "reason": AUTH_KO})

    @app.get("/stream")
    def stream():
        def gen():
            yield "event: delta\ndata: " + json.dumps({"text": AUTH_KO}, ensure_ascii=False) + "\n\n"
            yield "event: error\ndata: " + json.dumps({"code": "X", "message": AUTH_KO}, ensure_ascii=False) + "\n\n"

        return Response(gen(), mimetype="text/event-stream")

    return app


def test_error_message_follows_accept_language():
    client = _app().test_client()
    ko = client.get("/err").get_json()["message"]
    en = client.get("/err", headers={"Accept-Language": "en-US,en;q=0.9"}).get_json()["message"]
    assert ko == AUTH_KO
    assert en != AUTH_KO and "Authorization" in en


def test_openai_style_error_is_translated():
    body = _app().test_client().get("/openai-err", headers={"Accept-Language": "ja"}).get_json()
    assert body["error"]["message"] != AUTH_KO


def test_success_body_only_data_keys_change():
    body = _app().test_client().get("/ok", headers={"Accept-Language": "en"}).get_json()
    assert body["message"] == AUTH_KO  # 2xx 의 message 는 데이터일 수 있다
    assert body["reason"] != AUTH_KO
    assert body["problems"][0] != AUTH_KO
    assert body["problems"][1] == "모르는 문구"


def test_sse_error_event_translated_but_not_deltas():
    resp = _app().test_client().get("/stream", headers={"Accept-Language": "en"})
    text = resp.get_data(as_text=True)
    delta, error = [e for e in text.split("\n\n") if e]
    assert AUTH_KO in delta
    assert AUTH_KO not in error and "Authorization" in error


def test_korean_default_and_unknown_lang_keep_original():
    client = _app().test_client()
    assert client.get("/err", headers={"Accept-Language": "fr"}).get_json()["message"] == AUTH_KO


def test_pattern_values_are_translated_recursively():
    # 덧붙인 다른 메시지도 바뀐다 — "{0}" 자리의 한국어 값은 terms · exact 로.
    assert translate(AUTH_KO, "en") != AUTH_KO
    assert translate("항목을(를) 찾을 수 없습니다.", "en") == translate("항목을(를) 찾을 수 없습니다.", "en")
    assert "항목" not in translate("항목을(를) 찾을 수 없습니다.", "en")


def test_localize_stream_outside_request_and_closes_source():
    closed = []

    def gen():
        try:
            yield ("event: error\ndata: " + json.dumps({"message": AUTH_KO}, ensure_ascii=False) + "\n\n").encode()
        finally:
            closed.append(True)

    out = b"".join(localize_stream(gen(), "en")).decode()
    assert AUTH_KO not in out
    assert closed == [True]
