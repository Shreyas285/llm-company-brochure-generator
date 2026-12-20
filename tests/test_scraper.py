from unittest.mock import Mock, patch

from brochure.scraper import fetch_website_contents, fetch_website_links


@patch("brochure.scraper.requests.get")
def test_fetch_website_contents(mock_get):

    response = Mock()

    response.content = b"""
    <html>
        <head>
            <title>Test Company</title>
        </head>
        <body>
            <p>Welcome to our company</p>
            <script>Unwanted script</script>
        </body>
    </html>
    """

    mock_get.return_value = response

    result = fetch_website_contents("https://example.com")

    assert "Test Company" in result
    assert "Welcome to our company" in result
    assert "Unwanted script" not in result


@patch("brochure.scraper.requests.get")
def test_fetch_website_links(mock_get):

    response = Mock()

    response.content = b"""
    <html>
        <body>
            <a href="/about">About</a>
            <a href="/careers">Careers</a>
            <a>Missing link</a>
        </body>
    </html>
    """

    mock_get.return_value = response

    result = fetch_website_links("https://example.com")

    assert result == ["/about", "/careers"]
