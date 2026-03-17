# Import libraries
import pandas as pd
import openpyxl
import requests
from bs4 import BeautifulSoup

 #Scraping all pages
all_books = []
for page_num in range(1,51):
    try:

        url = f"https://books.toscrape.com/catalogue/page-{page_num}.html"
        print(f"Fetching page {page_num}...")

        # Download pages
        response = requests.get(url, timeout=10)
        response.encoding = 'utf-8'
        soup = BeautifulSoup(response.text, 'html.parser')

        # Scrap titles and prices
        titles = soup.find_all('h3')
        prices = soup.find_all('p', class_='price_color')

        for title, price in zip(titles, prices):
            all_books.append({
            "Title": title.find('a')['title'],
            "Price": price.text
        })

    except Exception as e:
        print("Error fetching page", page_num)
        print('Skipping page and continuing ', page_num)
        continue

df_all = pd.DataFrame(all_books)
df_all.to_excel("all_books.xlsx", index=False)
print(f"\n Done! Total book scraped: {len(all_books)}")





