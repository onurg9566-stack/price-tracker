import requests
from bs4 import BeautifulSoup


def get_price():
    url = "http://books.toscrape.com/catalogue/a-light-in-the-attic_1000/index.html"

    headers = {
        "User-Agent": "Mozilla/5.0"
    }

    response = requests.get(url, headers=headers)
    soup = BeautifulSoup(response.text, "html.parser")

    price = soup.find("p", class_="price_color").text.strip()
    title = soup.find("h1").text.strip()

    return {
        "title": title,
        "price": price
    }


def check_price_alert(current_price, threshold=20):
    try:
        # £ işaretini kaldır ve float'a çevir
        price_number = float(current_price.replace("£", "").strip())

        if price_number < threshold:
            return "🔥 Price dropped!"
        else:
            return "No alert"

    except Exception as e:
        return f"Error parsing price: {e}"