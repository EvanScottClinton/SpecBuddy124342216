from auth.mock_auth import DEMO_TOKEN, MockAuth

auth = MockAuth()


def test_correct_token_gives_staff_member():
    user = auth.verify(DEMO_TOKEN)
    assert user.name == "Demo Staff Member"


def test_wrong_token_gives_none():
    assert auth.verify("wrong-token") is None


def test_empty_token_gives_none():
    assert auth.verify("") is None