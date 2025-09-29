import requests
from bs4 import BeautifulSoup
import pandas as pd

BASE_URL = "http://books.toscrape.com/catalogue/"

def scrape_books():
    url = BASE_URL + "page-1.html"
    products = []

    while url:
        response = requests.get(url.replace("catalogue/catalogue", "catalogue"))  # fix double path issue
        soup = BeautifulSoup(response.text, "html.parser")

        for book in soup.select(".product_pod"):
            title = book.h3.a["title"]
            price = book.select_one(".price_color").text
            rating = book.p["class"][1]
            rel_link = book.h3.a["href"]
            product_url = BASE_URL + rel_link

            # IMAGE
            img_src = book.img["src"].replace("../../", "")
            image_url = "http://books.toscrape.com/" + img_src

            products.append({
                "Title": title,
                "Price": price,
                "Rating": rating,
                "URL": product_url,
                "Image": image_url
            })

        next_btn = soup.select_one("li.next a")
        url = BASE_URL + next_btn["href"] if next_btn else None

    df = pd.DataFrame(products)
    df.to_csv("products.csv", index=False)
    print("Data saved to products.csv")

if __name__ == "__main__":
    scrape_books()
