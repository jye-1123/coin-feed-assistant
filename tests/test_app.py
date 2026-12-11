"""스캐폴딩 스모크 테스트: 홈, 상세 화면과 더미 API가 응답하는지 확인합니다."""
import pytest

from app import create_app, store


@pytest.fixture
def client():
    store.reset()
    app = create_app()
    app.config.update(TESTING=True)
    return app.test_client()


def test_home_renders_feed_sections(client):
    html = client.get("/").get_data(as_text=True)
    for text in ["지금 꼭 봐야 할 소식", "인기 소식", "키워드로 보는 이슈", "오늘의 시장 분위기",
                 "관심 코인", "마켓", "투자 조언이 아닙니다", "AI 도우미", "오늘, 2026년 12월 11일 금요일"]:
        assert text in html


def test_detail_page_shows_comments_and_ai_button(client):
    res = client.get("/posts/3")
    html = res.get_data(as_text=True)
    assert res.status_code == 200
    assert "커뮤니티 반응" in html and "분석 보기" in html and "투자 조언이 아닙니다" in html


def test_detail_page_404(client):
    assert client.get("/posts/9999").status_code == 404


def test_list_posts_returns_dummy_posts(client):
    res = client.get("/api/posts")
    assert res.status_code == 200
    assert len(res.get_json()) >= 10


def test_get_post_not_found(client):
    assert client.get("/api/posts/9999").status_code == 404


def test_create_comment_saves_in_memory(client):
    res = client.post("/api/posts/2/comments", json={"author": "tester", "body": "좋은 소식이네요"})
    assert res.status_code == 201
    comments = client.get("/api/posts/2").get_json()["comments"]
    assert comments[-1]["body"] == "좋은 소식이네요"


def test_create_comment_validates_input(client):
    res = client.post("/api/posts/2/comments", json={"author": "", "body": "x"})
    assert res.status_code == 400
    assert res.get_json()["error"] == "invalid_input"


def test_reaction_increments_and_validates(client):
    before = client.get("/api/posts/1").get_json()["reactions"]["bearish"]
    res = client.post("/api/posts/1/reactions", json={"type": "bearish"})
    assert res.status_code == 200 and res.get_json()["bearish"] == before + 1
    assert client.post("/api/posts/1/reactions", json={"type": "moon"}).status_code == 400


def test_unimplemented_endpoints_return_501(client):
    assert client.post("/api/posts", json={}).status_code == 501
    assert client.post("/api/rag/ask", json={"question": "x"}).status_code == 501
    assert client.post("/api/agent/run", json={"request": "x"}).status_code == 501
