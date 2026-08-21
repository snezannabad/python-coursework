"""Demonstrates polymorphism (each subclass has its own __str__) and
validation (invalid values raise TypeError/ValueError)."""
from book import Book, PaperBook, AudioBook


if __name__ == "__main__":
    books = [
        Book(name="Мастер и Маргарита", author="М. Булгаков", price=650),
        PaperBook(name="Война и мир", author="Л. Толстой", price=890, pages=1225),
        AudioBook(name="Преступление и наказание", author="Ф. Достоевский", price=450, duration=980),
    ]

    for book in books:
        print(book)

    try:
        PaperBook(name="Тест", author="Автор", price=100, pages=-5)
    except ValueError as e:
        print(f"Ошибка: {e}")

    try:
        AudioBook(name="Тест", author="Автор", price=100, duration="долго")
    except TypeError as e:
        print(f"Ошибка: {e}")
