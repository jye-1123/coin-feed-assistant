"""화면 스모크 테스트: 목록, 상세, 작성 화면이 뜨는지 확인합니다."""


def test_home_shows_feed_with_author_tags_and_date(client):
    html = client.get("/").get_data(as_text=True)
    for text in ["지금 꼭 봐야 할 소식", "인기 소식", "키워드로 보는 이슈", "오늘의 시장 분위기",
                 "관심 코인", "마켓", "투자 조언이 아닙니다", "AI 도우미",
                 "#ETF", "student03", "12.11 14:30"]:
        assert text in html, text


def test_detail_page_shows_comments_and_ai_button(client):
    res = client.get("/posts/3")
    html = res.get_data(as_text=True)
    assert res.status_code == 200
    assert "커뮤니티 반응" in html and "분석 보기" in html and "투자 조언이 아닙니다" in html


def test_detail_page_404(client):
    assert client.get("/posts/9999").status_code == 404


def test_write_page_has_form_and_ai_check_button(client):
    html = client.get("/posts/new").get_data(as_text=True)
    assert 'name="title"' in html and 'name="tags"' in html and "AI로 점검" in html
