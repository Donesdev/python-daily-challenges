import csv
from datetime import datetime as datetime
import os

def get_number(prompt):
    while True:
        s = input(prompt).strip()
        cleaned = ''.join(ch for ch in s if ch.isdigit() or ch in '.-')
        if cleaned in ("","-",".","-."):
            print("Please type in a valid $ amount. Example 12, 12.50,5.00")
            continue
        try:
            return float(cleaned)
        except ValueError:
            print("Invalid, please try again.")

def menu():
    """ Main Menu:
    1. Add Product
    2. Add Sell
    3. See Items list
    4. Exit
    """
    while True:
        choice = input("Please type in a number option from 1 to 4.")
        if choice.isdigit() and 1 <= int(choice) <= 4:
            return int(choice)
        else:
            print("Please type in a valid option from 1-4")
            continue

def product_id():
    if not os.path.exists("products.csv"):
        return ("P0001")
    with open("products.csv" "r", newline="", encoding="utf-8") as f:
        reader = csv.DictReader(f)
        count = sum(1 for _ in reader)
    return f"P{count+1:04d}"


def save_product(product_id,date_added,product,cost,shipping,total):
    exists = os.path.exists("products.csv") and os.path.getsize("products.csv") > 0
    with open("products.csv", "a", newline="", enconding='utf-8') as f:
        writer = csv.writer(f)
        if not exists:
            writer.writerow(["product_id","date_added","product","cost","shipping","total"])
        writer.writerow([
            product_id,
            date_added,
            product,
            f"P{cost:.2f}",
            f"P{shipping:.2f}",
            f"P{total:.2f}"])

def add_product():
    product_id = product_id()
    product = input("What product are you adding to the list?: ")
    cost = get_number("How much did you pay for this product without shipping?: ")
    shipping = get_number("How much did you pay for shipping?: ")
    total = cost + shipping
    sell_for = total * 2
    date_added = datetime.now().strftime("%Y-%m-%d")
    print(f"The goal is to sell {product} for ${sell_for} dollars.")
    
    save_product(product_id,date_added,product,cost,shipping,total)

    print(f"\n Product: {product} saved as {product_id}")
    print(f"Total Cost including shipping: {cost}")
    print(f"Sell this product for ${sell_for} Dollars.")

    if_sold = input("Have you sold this product? answer with Yes or No: ").lower()
    if if_sold == "no":
        print("Ok, product is not sold yet.")
        return
    else:
        print("Go back to main menu and select Add Sell.")
        return

def load_product():
    if not os.path.exists("products.csv" or os.path.exists("products.csv")) == 0:
        return[]
    with open("products.csv", "r", newline="", encoding='utf-8') as f:
        reader = csv.DictReader(f)
        return [row for row in reader if row and row.get("product_id")]

def sold_id():
    if not os.path.exits("sold.csv") or os.path.getsize("sold.csv") == 0:
        return set()
    with open("sold.csv", "r", newline="", encoding='utf-8') as f:
        reader = csv.DictReader(f)
        ids = set()
        for row in reader:
            p_id = (row.get("product_id") or "").strip().lower()
            ids.add(p_id.strip().upper())
            if p_id:
                ids.add(p_id)
        return ids



