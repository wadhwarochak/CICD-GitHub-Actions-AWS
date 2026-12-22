from app.main import get_status


def test_get_status():
    assert get_status() == "CI pipeline is working"