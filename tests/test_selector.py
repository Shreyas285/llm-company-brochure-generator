from brochure.selector import normalize_url


def test_relative_url():

    result = normalize_url("https://example.com", "/about")

    assert result == "https://example.com/about"


def test_email_link():

    result = normalize_url("https://example.com", "mailto:test@example.com")

    assert result is None


def test_external_link():

    result = normalize_url("https://example.com", "https://another.com/about")

    assert result is None


def test_fragment():

    result = normalize_url("https://example.com", "/careers#jobs")

    assert result == "https://example.com/careers"


def test_empty_link():

    result = normalize_url("https://example.com", "")

    assert result is None
