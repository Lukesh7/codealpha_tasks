import requests
from bs4 import BeautifulSoup
import pandas as pd


BASE_URL = "https://books.toscrape.com/catalogue/page-{}.html"


def scrape_books():

    books_data = []

    for page in range(1, 51):

        print(f"Scraping Page {page}")

        url = BASE_URL.format(page)

        response = requests.get(url)

        if response.status_code != 200:
            print("Failed:", url)
            continue

        soup = BeautifulSoup(response.text, "lxml")

        books = soup.find_all("article", class_="product_pod")

        for book in books:

            title = book.h3.a["title"]

            price = book.find(
                "p",
                class_="price_color"
            ).text

            rating = book.find("p")["class"][1]

            availability = book.find(
                "p",
                class_="instock availability"
            ).text.strip()

            books_data.append({

                "Title": title,

                "Price": price,

                "Rating": rating,

                "Availability": availability

            })

    df = pd.DataFrame(books_data)

    df.to_csv("data/raw_books.csv", index=False)

    print("Raw dataset saved.")