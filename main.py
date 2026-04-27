from fastapi import FastAPI
import threading

from scraper.scraper import get_price
from worker import price_worker

from database import engine, SessionLocal
from models import Base, Product

app = FastAPI()

# ---------------------------
# DB CREATE TABLE
# ---------------------------
Base.metadata.create_all(bind=engine)


# ---------------------------
# BACKGROUND WORKER
# ---------------------------
@app.on_event("startup")
def start_worker():
    thread = threading.Thread(target=price_worker)
    thread.daemon = True
    thread.start()


# ---------------------------
# HOME
# ---------------------------
@app.get("/")
def home():
    return {"message": "Price Tracker API running"}


# ---------------------------
# GET CURRENT PRICE (TEST)
# ---------------------------
@app.get("/price")
def price():
    data = get_price()

    db = SessionLocal()
    try:
        product = Product(
            title=data["title"],
            price=data["price"]
        )
        db.add(product)
        db.commit()
    finally:
        db.close()

    return data


# ---------------------------
# CHECK ALERT (TEST ENDPOINT)
# ---------------------------
@app.get("/check")
def check():
    data = get_price()

    return {
        "product": data
    }


# ---------------------------
# 💣 NEW: ADD PRODUCT API
# ---------------------------
from pydantic import BaseModel


class ProductCreate(BaseModel):
    title: str
    url: str
    last_price: float


@app.post("/add-product")
def add_product(product: ProductCreate):
    db = SessionLocal()

    try:
        new_product = Product(
            title=product.title,
            url=product.url,
            last_price=product.last_price
        )

        db.add(new_product)
        db.commit()

        return {
            "message": "Product added successfully",
            "product": product
        }

    finally:
        db.close()