from app.main import get_status


def test_get_status():
    assert get_status() == "CI pipeline is working"


def test_get_status_is_not_empty():
    assert get_status()



def test_get_status_expected_failure():
    assert get_status() == "CI pipeline is successful"