import sqlite3

conn = sqlite3.connect("shop.db")
cur = conn.cursor()

cur.execute("""
CREATE TABLE IF NOT EXISTS products (
    id INTEGER PRIMARY KEY,
    name TEXT NOT NULL,
    category TEXT NOT NULL,
    price INTEGER NOT NULL,
    discount INTEGER
)
""")

cur.execute("""
CREATE TABLE IF NOT EXISTS customers (
    id INTEGER PRIMARY KEY,
    name TEXT NOT NULL,
    email TEXT NOT NULL UNIQUE,
    city TEXT NOT NULL
)
""")

products = [
    (1, "Ёлка искусственная", "Праздник", 1500, 0),
    (2, "Гирлянда светодиодная", "Праздник", 800, None),
    (3, "Шампанское безалкогольное", "Напитки", 450, 0),
    (4, "Оливье готовый", "Еда", 600, None),
    (5, "Мандарины 1 кг", "Еда", 250, 0),
    (6, "Подарочный набор", "Праздник", 1200, 0),
]

customers = [
    (1, "Анна Смирнова", "anna@example.com", "Санкт-Петербург"),
    (2, "Пётр Иванов", "petr@example.com", "Казань"),
]

cur.executemany("INSERT OR REPLACE INTO products VALUES (?, ?, ?, ?, ?)", products)
cur.executemany("INSERT OR REPLACE INTO customers VALUES (?, ?, ?, ?)", customers)

conn.commit()
conn.close()
print("shop.db создана (products + customers)")