# logic.py
from database import books

def borrow_book(book_id):
    if book_id not in books:
        return "Error: Book not found."
        
    if books[book_id]["available"]:
        books[book_id]["available"] = False
        return f"Success: You borrowed '{books[book_id]['title']}'"
    else:
        return "Error: Book is already borrowed."