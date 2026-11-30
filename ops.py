import json
import os

if os.path.exists("books.json"):
    with open("books.json", "r") as f:
        books = json.load(f)
        books = {int(k): v for k, v in books.items()}
else:
    books = {}

def save_books():
    with open("books.json", "w") as f:
        json.dump(books, f, indent=4)