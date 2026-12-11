"""스캐폴딩 스모크 테스트: 홈 화면과 더미 API가 응답하는지 확인합니다."""
import pytest

from app import create_app


@pytest.fixture
def client():
    app = create_app()
    app.config.update(TESTING=True)
    return app.test_client()


def test_home_renders_feed_and_disclaimer(client):
    res = client.get("/")
    html = res.get_data(as_text=True)
    assert res.status_code == 200
    assert "오늘의 시장 분위기" in html
    assert "투자 조언이 아닙니다" in html
    assert "AI 도우미" in html


def test_list_posts_returns_dummy_posts(client):
    res = client.get("/api/posts")
    assert res.status_code == 200
    assert len(res.get_json()) > 0


def test_get_post_not_found(client):
    assert client.get("/api/posts/9999").status_code == 404


def test_unimplemented_endpoints_return_501(client):
    assert client.post("/api/rag/ask", json={"question": "x"}).status_code == 501
    assert client.post("/api/agent/run", json={"request": "x"}).status_code == 501
