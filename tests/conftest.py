import pytest

from app import create_app


@pytest.fixture
def app(tmp_path):
    """테스트마다 새 SQLite 파일을 만들고 시드 데이터를 넣습니다."""
    app = create_app(database_url=f"sqlite:///{tmp_path / 'test.db'}")
    app.config.update(TESTING=True)
    return app


@pytest.fixture
def client(app):
    return app.test_client()
