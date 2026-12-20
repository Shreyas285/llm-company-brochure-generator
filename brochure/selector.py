from urllib.parse import urldefrag, urljoin, urlsplit

from brochure.config import MODEL, get_client
from brochure.models import RelevantLinks
from brochure.prompts import LINK_SYSTEM_PROMPT, get_links_user_prompt
from brochure.scraper import fetch_website_links


def normalize_url(base_url: str, link: str) -> str | None:
    """Convert valid same-host links into absolute URLs."""

    link = link.strip()

    if not link or link.startswith("#"):
        return None

    try:
        absolute_url = urljoin(base_url, link)

        absolute_url = urldefrag(absolute_url).url

        parsed_url = urlsplit(absolute_url)

        base_host = urlsplit(base_url).hostname

        if parsed_url.scheme not in ("http", "https"):
            return None

        if parsed_url.hostname != base_host:
            return None

        return absolute_url

    except ValueError:
        return None


def select_relevant_links(url: str) -> dict:

    print(f"Selecting relevant links using {MODEL}")

    raw_links = fetch_website_links(url)

    valid_links = []

    for link in raw_links:
        normalized = normalize_url(url, link)

        if normalized and normalized not in valid_links:
            valid_links.append(normalized)

    print(f"Extracted links: {len(raw_links)}")
    print(f"Unique valid links: {len(valid_links)}")

    if not valid_links:
        return {"links": []}

    client = get_client()

    response = client.responses.parse(
        model=MODEL,
        instructions=LINK_SYSTEM_PROMPT,
        input=get_links_user_prompt(url, valid_links),
        text_format=RelevantLinks,
    )

    result = response.output_parsed

    if response.status != "completed" or result is None:
        raise ValueError("Failed to generate structured relevant links.")

    selected_links = []

    seen = set()

    for link in result.links:
        normalized = normalize_url(url, link.url)

        if normalized not in valid_links:
            continue

        if normalized in seen:
            continue

        selected_links.append({"type": link.type, "url": normalized})

        seen.add(normalized)

    selected_links = selected_links[:15]

    print(f"Selected relevant links: {len(selected_links)}")

    return {"links": selected_links}
