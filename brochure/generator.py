from brochure.aggregator import fetch_page_and_all_relevant_links
from brochure.config import MODEL, get_client
from brochure.prompts import BROCHURE_SYSTEM_PROMPT, get_brochure_user_prompt


def stream_brochure(company_name: str, url: str) -> str:

    contents = fetch_page_and_all_relevant_links(url)

    user_prompt = get_brochure_user_prompt(company_name, contents)

    client = get_client()

    print(f"\nGenerating brochure using {MODEL}...\n")

    stream = client.responses.create(
        model=MODEL, instructions=BROCHURE_SYSTEM_PROMPT, input=user_prompt, stream=True
    )

    response = ""

    completed = False

    for event in stream:
        if event.type == "response.output_text.delta":
            content = event.delta

            print(content, end="", flush=True)

            response += content

        elif event.type == "response.completed":
            completed = True

        elif event.type in ("response.failed", "response.incomplete", "error"):
            raise RuntimeError(f"Brochure generation failed: {event.type}")

    if not completed or not response.strip():
        raise RuntimeError("Brochure generation did not complete.")

    print()

    return response
