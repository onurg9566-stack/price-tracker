import time
from scraper.scraper import get_price
from bot import send_price_alert

last_price = None

def clean_price(price_str):
    # "Â£51.77" → 51.77
    return float(price_str.replace("Â£", "").replace("£", "").strip())

def price_worker():
    global last_price

    while True:
        data = get_price()

        title = data["title"]
        price_str = data["price"]
        price = clean_price(price_str)

        print(f"Checked: {title} - {price}")

        if last_price is None:
            last_price = 100

        elif price < last_price:
            print("🔥 Fiyat düştü!")
            send_price_alert(title, price)

            last_price = 100

        else:
            last_price = price

        time.sleep(10)


if __name__ == "__main__":
    price_worker()