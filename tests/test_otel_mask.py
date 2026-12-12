"""otel 본문 가림 — 긴 한 덩어리 본문에서 멈추지 않고, 가릴 것은 그대로 가리는지.

2026-12-12: DAG 파일 PUT(본문 180 KB, base64 한 덩어리)에서 이메일 정규식이 O(n²) 로 돌아
/workflows/resync 가 워커 타임아웃(60s)으로 죽었다 — 10-13 이후 DAG 가 한 번도 반영되지 않은 원인.
"""
import base64
import json
import time

from app.otel import mask_body


def test_long_base64_body_is_fast():
    # 파이썬 소스의 base64 — 무작위 바이트와 달리 '/' 가 드물어 [\w.+-] 덩어리가 길다(실제 DAG 파일과 같다).
    source = ("def step(x):\n    return {'value': x * 2, 'label': '단계'}\n" * 2500).encode()
    blob = base64.b64encode(source).decode()  # ≈ 180 KB, '@' 없음
    body = json.dumps({"content": blob, "message": "DAG 갱신", "sha": "abc"})
    started = time.monotonic()
    out = mask_body(body)
    assert time.monotonic() - started < 1.0
    assert len(out) < 4100 and out.endswith("자)")


def test_masks_still_apply():
    body = json.dumps({"password": "pw", "note": "mail a.b+c@example.co.kr 010-1234-5678",
                       "url": "https://x/y?sig=abcd&a=1"})
    out = mask_body(body)
    assert "[이메일]" in out and "[전화번호]" in out
    assert "a.b+c@" not in out and "pw" not in out and "sig=****" in out


def test_value_across_cut_is_masked_whole():
    text = "x " * 1995 + "eyJhbGciOiJIUzI1NiJ9.eyJzdWIiOiIxMjM0NTY3ODkwIn0.c2lnbmF0dXJlc2lnbmF0dXJl" + " y" * 500
    out = mask_body(text)
    assert "eyJhbGci" not in out
