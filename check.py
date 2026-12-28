import sqlite3, sys, os

errors = []

if not os.path.exists("shop.db"):
    print("❌ Дело 4 не сдано: нет файла shop.db")
    sys.exit(1)

conn = sqlite3.connect("shop.db")
cur = conn.cursor()

# 1. Скидки обновлены
cur.execute("SELECT id, name, category, price, discount FROM products")
products = cur.fetchall()

# Ожидаем: у 'Праздник' скидка 15 (если была 0), у price>1000 скидка 10 (если была NULL)
for _id, name, category, price, discount in products:
    if category == "Праздник" and discount != 15:
        errors.append(f"Товар '{name}' (id={_id}, категория Праздник) — скидка {discount}, ожидалось 15")
    if price > 1000 and discount not in (10, 15):
        errors.append(f"Товар '{name}' (id={_id}, цена {price}) — скидка {discount}, ожидалось 10 (или 15)")

# 2. Новый клиент добавлен
cur.execute("SELECT name, email, city FROM customers WHERE email = 'ivan@example.com'")
row = cur.fetchone()
if not row:
    errors.append("Клиент с email ivan@example.com не добавлен")
elif row[0] != "Иван Петров" or row[2] != "Москва":
    errors.append(f"Клиент ivan@example.com есть, но данные не совпадают: {row}")

# 3. report.md
if not os.path.exists("report.md"):
    errors.append("Нет файла report.md с отчётом команды")
else:
    with open("report.md", encoding="utf-8") as f:
        report = f.read()
    if "UPDATE" not in report.upper():
        errors.append("В report.md нет UPDATE-запроса")
    if "INSERT" not in report.upper():
        errors.append("В report.md нет INSERT-запроса")
    if "Иван Петров" not in report:
        errors.append("В report.md не упомянут новый клиент")

conn.close()

if errors:
    print("❌ Дело 4 не сдано:")
    for e in errors:
        print("  -", e)
    sys.exit(1)
else:
    print("✅ Дело 4 сдано! Молодцы.")
    sys.exit(0)