from bs4 import BeautifulSoup
import requests
import csv
url = input("enter your url: ")
headers = {'User-Agent':'TechniforgeScraper/1.0(internpractice) '}
page = requests.get(url, headers=headers,timeout=15)
page.raise_for_status() 
soup = BeautifulSoup(page.text, 'html.parser')
print(page.request.headers["User-Agent"])
table = soup.find("table", class_='wikitable')
if table is None:
    print("no wikitable found.")
else:
    with open("companies.csv", "w", newline="", encoding="utf-8") as f:
        writer = csv.writer(f)
        for tr in table.find_all("tr"):
            row = [cell.get_text(" ", strip=True)for cell in tr.find_all(['th', 'td'])]
            if row:
                writer.writerow(row)
    print("extracted and saved data to companies.csv")


