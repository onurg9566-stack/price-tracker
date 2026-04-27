from telegram import Bot

TOKEN = "YOUR_BOT_TOKEN"
CHAT_ID = "YOUR_CHAT_ID"

bot = Bot(token=TOKEN)

def send_price_alert(product_name, price):
    message = f"🔥 Fiyat düştü!\n{product_name}: {price} TL"
    bot.send_message(chat_id=CHAT_ID, text=message)