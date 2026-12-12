# Wikipedia Table Scraper (`wiki-table-scrapper`)

A Python command-line script that fetches a web page, locates a Wikipedia-style `wikitable` HTML table, and exports its rows into a CSV file.

## Features
- **URL Validation**: Normalizes and checks the target URL before making a request.
- **HTTP Requests & Parsing**: Uses `requests` with a custom `User-Agent` header and `BeautifulSoup` (`html.parser`) to extract table rows (`tr`, `th`, `td`).
- **CSV Export**: Writes extracted rows cleanly to a CSV file (defaults to `output.csv`) using Python's built-in `csv` module.
- **Error Handling**: Catches invalid URLs, network/HTTP issues, missing tables, and file write errors.

## Requirements
- Python 3
- `requests`
- `beautifulsoup4`

Install dependencies:
```bash
pip install requests beautifulsoup4
