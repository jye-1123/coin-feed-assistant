"""시드: 비어 있을 때만 넣고, 다시 실행해도 중복되지 않는지."""
from db.repository import count_posts
from db.seed import load_seed_posts, seed_if_empty


def test_seed_runs_once(app):
    total = len(load_seed_posts())
    assert total >= 30
    assert count_posts() == total
    assert seed_if_empty() == 0
    assert count_posts() == total
