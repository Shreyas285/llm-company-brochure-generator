from requests.exceptions import RequestException

from brochure.scraper import fetch_website_contents
from brochure.selector import select_relevant_links


def fetch_page_and_all_relevant_links(url: str) -> str:

    print(f"Fetching landing page: {url}")

    contents = fetch_website_contents(url)

    relevant_links = select_relevant_links(url)

    result = f"## Landing Page\n\n{contents}\n"

    result += "\n## Relevant Links\n"

    for link in relevant_links["links"]:
        try:
            print(f"Fetching: {link['type']}")

            page_content = fetch_website_contents(link["url"])

            result += f"\n\n### {link['type']}\n"

            result += f"Source: {link['url']}\n\n"

            result += page_content

        except RequestException as error:
            print(f"Skipping {link['url']}: {error}")

    print(f"Total collected characters: {len(result)}")

    return result
