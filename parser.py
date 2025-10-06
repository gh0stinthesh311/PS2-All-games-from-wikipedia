from bs4 import BeautifulSoup
import csv
import re

def clean_text(text: str) -> str:
    # Collapse whitespace/newlines into single space
    text = re.sub(r"\s+", " ", text)
    # Remove duplicated quotes like ""Name""
    text = text.replace('""', '"')
    # Strip surrounding spaces and quotes
    return text.strip(' "')

def html_table_to_csv(html_file, csv_file):
    # Read the HTML
    with open(html_file, "r", encoding="utf-8") as f:
        soup = BeautifulSoup(f, "html.parser")

    # Find the table by id (wikitable on Wikipedia pages)
    table = soup.find("table", {"id": "applist"})
    if not table:
        raise ValueError("No table found with id 'applist'")

    # Extract header row
    headers = [clean_text(th.get_text()) for th in table.find_all("th")]

    # Extract data rows
    rows = []
    for tr in table.find_all("tr")[1:]:  # skip header
        cols = [clean_text(td.get_text(" ", strip=True)) for td in tr.find_all("td")]
        if cols:
            rows.append(cols)

    # Write to CSV
    with open(csv_file, "w", newline="", encoding="utf-8") as f:
        writer = csv.writer(f)
        writer.writerow(headers)  # write header
        writer.writerows(rows)    # write rows

    print(f"✅ Exported {len(rows)} rows to {csv_file}")


# Run it
if __name__ == "__main__":
    html_table_to_csv("wiki L Z.html", "applist l .csv")
