from privacy_filter.regex_privacy_filter import RegexPrivacyFilter

privacy_filter = RegexPrivacyFilter()


def test_removes_phone_number():
    result = privacy_filter.redact("mostly for gaming, ring 087 123 4567")
    assert "087" not in result.clean_text
    assert "phone number" in result.removed


def test_removes_email():
    result = privacy_filter.redact("send details to mary@gmail.com")
    assert "mary@gmail.com" not in result.clean_text
    assert "email" in result.removed


def test_removes_name_with_title():
    result = privacy_filter.redact("it's for Mrs Murphy")
    assert "Murphy" not in result.clean_text
    assert "name" in result.removed


def test_removes_name_after_my_name_is():
    result = privacy_filter.redact("my name is John and I want a quiet one")
    assert "John" not in result.clean_text


def test_removes_several_details_at_once():
    result = privacy_filter.redact("Mrs Murphy, mary@gmail.com, 0871234567")
    assert "name" in result.removed
    assert "email" in result.removed
    assert "phone number" in result.removed


def test_leaves_normal_text_alone():
    text = "mostly for gaming, under 500 euro"
    result = privacy_filter.redact(text)
    assert result.clean_text == text
    assert result.removed == []


def test_empty_text():
    result = privacy_filter.redact("")
    assert result.clean_text == ""
    assert result.removed == []