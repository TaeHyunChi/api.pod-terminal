import os
import pytest

from app import create_app
from app.config import TestConfig


@pytest.fixture
def app():
    application = create_app(TestConfig())
    application.testing = True
    return application


@pytest.fixture
def client(app):
    return app.test_client()

# 테스트는 공용 키(HS256)로 토큰을 만들어 쓴다. 운영 기본은 HS256 을 받지 않으므로(app/iam_tokens.py)
# 테스트 프로세스에서만 수용을 켠다.
os.environ.setdefault("IAM_ACCEPT_LEGACY_HS256", "true")
