# 2) Список объектов (тренировка)

from book import Book

library = []

library.append(Book("Мастер и Маргарита", "Булгаков"))
library.append(Book("Преступление и наказание", "Достоевский"))
library.append(Book("Евгений Онегин", "Пушкин"))

for book in library:
    print(f"{book.title} - {book.author}")

