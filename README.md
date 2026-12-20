# LLM Company Brochure Generator

An AI-powered Python application that generates company brochures
by extracting and analyzing information from publicly available
company websites.

The application uses OpenAI GPT-6 Luna to identify relevant
webpages, analyze their contents and generate a structured
Markdown brochure for prospective customers, investors and recruits.

## Features

- Website content extraction using BeautifulSoup
- Intelligent selection of relevant website links using an LLM
- Relative-to-absolute URL conversion
- Duplicate and invalid link filtering
- Structured JSON responses using Pydantic
- Multi-page website content aggregation
- Real-time streaming of generated brochures
- Markdown file generation
- Environment-based API configuration
- Automated unit testing

## How It Works

1. Accepts a company name and website URL.
2. Extracts website content and available hyperlinks.
3. Uses GPT-6 Luna to identify relevant webpages.
4. Validates the selected URLs.
5. Collects content from the selected webpages.
6. Generates a company brochure using the collected information.
7. Streams the generated response and saves it as a Markdown file.

## Application Architecture

```mermaid
flowchart TD
    A[Company Name and URL] --> B[Website Scraping]
    B --> C[Extract Website Links]
    C --> D[LLM Link Selection]
    D --> E[Structured JSON Response]
    E --> F[URL Validation]
    F --> G[Content Aggregation]
    G --> H[LLM Brochure Generation]
    H --> I[Streaming Response]
    I --> J[Markdown Brochure]
```

## Technology Stack

| Technology | Purpose |
|---|---|
| Python 3.12+ | Core application development |
| OpenAI GPT-6 Luna | Link selection and brochure generation |
| Requests | HTTP requests |
| BeautifulSoup | HTML parsing and content extraction |
| Pydantic | Structured response validation |
| Python-dotenv | Environment variable management |
| uv | Dependency and environment management |
| Pytest | Automated testing |
| Ruff | Code linting and formatting |

## Project Structure

```text
llm_company_brochure_generator/
├── brochure/
│   ├── __init__.py
│   ├── config.py
│   ├── scraper.py
│   ├── prompts.py
│   ├── models.py
│   ├── selector.py
│   ├── aggregator.py
│   └── generator.py
├── notebooks/
│   └── experiments.ipynb
├── output/
├── tests/
│   ├── test_scraper.py
│   └── test_selector.py
├── .env.example
├── .gitignore
├── .python-version
├── main.py
├── pyproject.toml
├── uv.lock
└── README.md
```

## Prerequisites

- Python 3.12 or higher
- uv package manager
- OpenAI API key with access to the configured model
- Internet connection

## Installation

### 1. Clone the repository

```powershell
git clone https://github.com/Shreyas285/llm-company-brochure-generator.git
```

### 2. Navigate to the project directory

```powershell
cd llm-company-brochure-generator
```

### 3. Install dependencies

```powershell
uv sync --locked
```

### 4. Configure environment variables

Create a `.env` file using the provided example.

```powershell
Copy-Item .env.example .env
```

Add your OpenAI API key.

```env
OPENAI_API_KEY=your_api_key_here
OPENAI_MODEL=gpt-6-luna
```

Never commit your API key to version control.

## Usage

Run the application.

```powershell
uv run python main.py
```

Example input:

```text
Enter company name: Infosys
Enter company website URL: https://www.infosys.com/
```

The application will extract information from the website
and stream the generated brochure to the terminal.

## Output

The generated brochure is saved to:

```text
output/brochure.md
```

The brochure may include the following sections, depending
on the information available on the website:

- Company Overview
- Mission and Vision
- Products and Services
- Customers and Success Stories
- Innovation and Technology
- Business and Financial Highlights
- Company Culture
- Careers and Opportunities

Each successful execution replaces the previous output file.

## Testing

Run automated tests:

```powershell
uv run python -m pytest -v
```

Run linting checks:

```powershell
uv run ruff check .
```

Verify code formatting:

```powershell
uv run ruff format --check .
```

## AI Engineering Concepts

This project demonstrates the following concepts:

- Prompt engineering
- One-shot prompting
- Structured LLM outputs
- Response validation
- Context management
- Sequential LLM orchestration
- Streaming responses
- Web scraping and data preprocessing

## Current Limitations

- Extracts a maximum of 2,000 characters per webpage.
- Selects up to 15 relevant links.
- Restricts selected links to the same website hostname.
- Does not execute JavaScript-rendered website content.
- Website accessibility and content quality affect the results.
- Generated information requires human verification.
- OpenAI API usage may incur charges.

## Future Enhancements

- Token usage and API cost tracking
- Concurrent webpage fetching
- Website content caching
- Configurable brochure tone
- PDF export
- Web-based user interface

## Disclaimer

This application processes publicly accessible website
information using the OpenAI API.

Users should respect website terms of use and verify generated
content before publishing or distributing it.

## Author

Shreyas Amin

GitHub: [Shreyas285](https://github.com/Shreyas285)