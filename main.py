from urllib.parse import urlsplit

from brochure.config import OUTPUT_DIR
from brochure.generator import stream_brochure


def main() -> None:

    print("=" * 55)
    print("       LLM COMPANY BROCHURE GENERATOR")
    print("=" * 55)

    company_name = input("\nEnter company name: ").strip()

    url = input("Enter company website URL: ").strip()

    if not company_name:
        print("Company name cannot be empty.")
        return

    parsed_url = urlsplit(url)

    if parsed_url.scheme not in ("http", "https") or not parsed_url.hostname:
        print("Please enter a valid website URL.")
        return

    brochure = stream_brochure(company_name, url)

    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

    output_file = OUTPUT_DIR / "brochure.md"

    output_file.write_text(brochure, encoding="utf-8")

    print("\n" + "=" * 55)

    print("Brochure generated successfully!")

    print(f"Saved to: {output_file}")

    print("=" * 55)


if __name__ == "__main__":
    main()
