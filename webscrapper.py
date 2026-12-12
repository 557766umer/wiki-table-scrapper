import csv
from pathlib import Path
from bs4 import BeautifulSoup
import requests


def scrape_wikitable(url: str, output_csv: str = "output.csv") -> None:
    cleaned_url = url.strip()
    if not cleaned_url:
        raise ValueError("URL cannot be empty.")
    if not cleaned_url.startswith(("http://", "https://")):
        cleaned_url = "https://" + cleaned_url

    headers = {"User-Agent": "PersonalScraper/1.0 (contact@example.com)"}
    response = requests.get(cleaned_url, headers=headers, timeout=15)
    response.raise_for_status()

    soup = BeautifulSoup(response.text, "html.parser")
    table = soup.find("table", class_="wikitable")
    if table is None:
        print("No wikitable found on that page.")
        return

    with open(output_csv, "w", newline="", encoding="utf-8") as f:
        writer = csv.writer(f)
        for tr in table.find_all("tr"):
            row = [cell.get_text(" ", strip=True) for cell in tr.find_all(["th", "td"])]
            if row:
                writer.writerow(row)

    print(f"Saved table data to {output_csv}")


if __name__ == "__main__":
    target_url = input("Enter URL: ")
    out_name = input("Output CSV filename (default: output.csv): ").strip() or "output.csv"
    try:
        scrape_wikitable(target_url, out_name)
    except (ValueError, requests.RequestException, OSError) as exc:
        print(f"Error: {exc}")