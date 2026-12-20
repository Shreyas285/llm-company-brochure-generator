import requests
from bs4 import BeautifulSoup

HEADERS = {
    "User-Agent": (
        "Mozilla/5.0 (Windows NT 10.0; Win64; x64) "
        "AppleWebKit/537.36 (KHTML, like Gecko) "
        "Chrome/131.0.0.0 Safari/537.36"
    )
}


def fetch_website_contents(url: str) -> str:
    """
    Return the title and contents of a website.
    Limit the result to 2,000 characters.
    """

    response = requests.get(url, headers=HEADERS, timeout=15)

    response.raise_for_status()

    soup = BeautifulSoup(response.content, "html.parser")

    title = soup.title.get_text(strip=True) if soup.title else "No title found"

    if soup.body:
        for irrelevant in soup.body(["script", "style", "img", "input"]):
            irrelevant.decompose()

        text = soup.body.get_text(separator="\n", strip=True)

    else:
        text = ""

    return (title + "\n\n" + text)[:2_000]


def fetch_website_links(url: str) -> list[str]:
    """
    Return links extracted from a website.
    """

    response = requests.get(url, headers=HEADERS, timeout=15)

    response.raise_for_status()

    soup = BeautifulSoup(response.content, "html.parser")

    links = [link.get("href") for link in soup.find_all("a")]

    return [link.strip() for link in links if link and link.strip()]
