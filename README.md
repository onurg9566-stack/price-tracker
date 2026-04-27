# 💰 Price Tracker Bot (FastAPI + Scraper + Telegram Alert System)

A real-time product price tracking system that monitors product prices and sends **Telegram alerts when prices drop**.

---

## 🚀 Features

* 🔎 Web scraping (BeautifulSoup)
* 🤖 Telegram bot notifications
* 🗄️ SQLite database integration
* 🔁 Background worker for continuous monitoring
* ⚡ FastAPI REST API
* 📦 Product management via API

---

## 🏗️ Architecture

```
FastAPI → Database → Worker → Scraper → Telegram Bot
```

---

## ⚙️ Installation

```bash
git clone https://github.com/your-username/price-tracker.git
cd price-tracker

python -m venv venv
venv\Scripts\activate

pip install -r requirements.txt
```

---

## ▶️ Run Project

### Start API:

```bash
uvicorn main:app --reload
```

### Start worker:

```bash
python worker.py
```

---

## 📡 API Endpoints

### Add Product

```http
POST /add-product
```

Example:

```json
{
  "title": "Book",
  "url": "http://books.toscrape.com/...",
  "last_price": 100
}
```

---

### Get Price

```http
GET /price
```

---

## 🤖 Telegram Alert System

When a price drops:

```
🔥 Price dropped!
Product: Book
New Price: 45.99
```

---

## 🧠 Future Improvements

* JWT Authentication
* PostgreSQL migration
* Docker support
* Cloud deployment (Render / Railway)
* Web dashboard (React)

---

## 👨‍💻 Author

Onur Günbek
Computer Engineering Graduate
Focus: Backend Development | Python | AI | Cybersecurity
