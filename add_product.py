from database import cursor, conn

cursor.execute("""
INSERT INTO products (title, url, last_price)
VALUES (?, ?, ?)
""", (
    "A Light in the Attic",
    "http://books.toscrape.com/catalogue/a-light-in-the-attic_1000/index.html",
    100
))

conn.commit()

print("Ürün eklendi")