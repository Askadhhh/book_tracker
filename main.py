import tkinter as tk
from tkinter import messagebox
import json

# -------------------- DATA --------------------
books = []

# -------------------- FUNCTIONS --------------------
def add_book():
    title = entry_title.get().strip()
    author = entry_author.get().strip()
    genre = entry_genre.get().strip()
    pages = entry_pages.get().strip()

    # проверка ввода
    if not title or not author or not genre or not pages:
        messagebox.showerror("Ошибка", "Все поля должны быть заполнены!")
        return

    if not pages.isdigit():
        messagebox.showerror("Ошибка", "Количество страниц должно быть числом!")
        return

    book = {
        "title": title,
        "author": author,
        "genre": genre,
        "pages": int(pages)
    }

    books.append(book)
    update_list()

    entry_title.delete(0, tk.END)
    entry_author.delete(0, tk.END)
    entry_genre.delete(0, tk.END)
    entry_pages.delete(0, tk.END)


def update_list(filtered=None):
    listbox.delete(0, tk.END)
    data = filtered if filtered is not None else books

    for b in data:
        listbox.insert(
            tk.END,
            f"{b['title']} — {b['author']} | {b['genre']} | {b['pages']} стр."
        )


def filter_books():
    genre = entry_filter_genre.get().strip().lower()
    pages_filter = entry_filter_pages.get().strip()

    result = books

    if genre:
        result = [b for b in result if b["genre"].lower() == genre]

    if pages_filter:
        if pages_filter.isdigit():
            result = [b for b in result if b["pages"] > int(pages_filter)]

    update_list(result)


def save_data():
    with open("books.json", "w", encoding="utf-8") as f:
        json.dump(books, f, ensure_ascii=False, indent=4)


def load_data():
    global books
    try:
        with open("books.json", "r", encoding="utf-8") as f:
            books = json.load(f)
    except FileNotFoundError:
        books = []

    update_list()


# -------------------- GUI --------------------
window = tk.Tk()
window.title("Book Tracker")
window.geometry("600x500")

# --- INPUT ---
tk.Label(window, text="Название").pack()
entry_title = tk.Entry(window, width=40)
entry_title.pack()

tk.Label(window, text="Автор").pack()
entry_author = tk.Entry(window, width=40)
entry_author.pack()

tk.Label(window, text="Жанр").pack()
entry_genre = tk.Entry(window, width=40)
entry_genre.pack()

tk.Label(window, text="Страницы").pack()
entry_pages = tk.Entry(window, width=40)
entry_pages.pack()

tk.Button(window, text="Добавить книгу", command=add_book).pack(pady=5)

# --- FILTER ---
tk.Label(window, text="Фильтр по жанру").pack()
entry_filter_genre = tk.Entry(window, width=40)
entry_filter_genre.pack()

tk.Label(window, text="Страниц больше чем").pack()
entry_filter_pages = tk.Entry(window, width=40)
entry_filter_pages.pack()

tk.Button(window, text="Применить фильтр", command=filter_books).pack(pady=5)

# --- LIST ---
listbox = tk.Listbox(window, width=80)
listbox.pack(pady=10)

# --- SAVE / LOAD ---
tk.Button(window, text="Сохранить", command=save_data).pack()
tk.Button(window, text="Загрузить", command=load_data).pack()

# стартовая загрузка
load_data()

window.mainloop()
