# Web Scraper

import requests
from bs4 import BeautifulSoup
import csv

# Step 1: URL to scrape (public quotes website - scraping allowed)
url = "http://quotes.toscrape.com/"

print("Fetching webpage...")

# Step 2: Download the webpage
response = requests.get(url)

# Check if request was successful
if response.status_code != 200:
    print(f"Error: Failed to fetch webpage (Status {response.status_code})")
    exit()

print("Parsing HTML...")

# Step 3: Parse HTML
soup = BeautifulSoup(response.content, 'html.parser')

# Step 4: Find all quotes (in <span class="text">)
quotes = soup.find_all('span', class_='text')
authors = soup.find_all('small', class_='author')

# Step 5: Extract text from tags
extracted_quotes = []

for i, quote in enumerate(quotes):
    quote_text = quote.get_text()
    author_text = authors[i].get_text() if i < len(authors) else "Unknown"
    
    extracted_quotes.append({
        'quote': quote_text,
        'author': author_text
    })

# Step 6: Save to CSV file
csv_file = "quotes.csv"

with open(csv_file, 'w', newline='', encoding='utf-8') as file:
    writer = csv.DictWriter(file, fieldnames=['quote', 'author'])
    writer.writeheader()
    writer.writerows(extracted_quotes)

print(f"✅ Scraped {len(extracted_quotes)} quotes and saved to {csv_file}")
print(f"Open {csv_file} to view results!")