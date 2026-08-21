"""Book class hierarchy demonstrating inheritance, encapsulation via
properties, and type/value validation."""
from typing import Union


class Book:
    """Базовый класс "Книга"."""

    def __init__(self, name: str, author: str, price: float):
        """
        Создание и подготовка к работе объекта "Книга".

        :param name: Название книги.
        :param author: Автор книги.
        :param price: Цена книги.
        """
        self._name = name
        self._author = author
        self.price = price

    @property
    def name(self) -> str:
        """Название книги (только для чтения)."""
        return self._name

    @property
    def author(self) -> str:
        """Автор книги (только для чтения)."""
        return self._author

    @property
    def price(self) -> float:
        """Цена книги."""
        return self._price

    @price.setter
    def price(self, new_price: Union[int, float]) -> None:
        if not isinstance(new_price, (int, float)):
            raise TypeError("Цена книги должна быть числом.")
        if new_price < 0:
            raise ValueError("Цена книги не может быть отрицательной.")
        self._price = new_price

    def __str__(self) -> str:
        return f"Книга {self.name}. Автор {self.author}"

    def __repr__(self) -> str:
        return f"{self.__class__.__name__}(name={self.name!r}, author={self.author!r}, price={self.price!r})"


class PaperBook(Book):
    """Бумажная книга — дополнительно хранит количество страниц."""

    def __init__(self, name: str, author: str, price: float, pages: int):
        """
        Создание и подготовка к работе объекта "Бумажная книга".

        :param name: Название книги.
        :param author: Автор книги.
        :param price: Цена книги.
        :param pages: Количество страниц.
        """
        super().__init__(name, author, price)
        self.pages = pages

    @property
    def pages(self) -> int:
        """Количество страниц."""
        return self._pages

    @pages.setter
    def pages(self, new_pages: int) -> None:
        if not isinstance(new_pages, int):
            raise TypeError("Количество страниц должно быть целым числом.")
        if new_pages <= 0:
            raise ValueError("Количество страниц должно быть положительным.")
        self._pages = new_pages

    def __str__(self) -> str:
        return f"Бумажная книга {self.name}. Автор {self.author}. {self.pages} страниц"


class AudioBook(Book):
    """Аудиокнига — дополнительно хранит длительность в минутах."""

    def __init__(self, name: str, author: str, price: float, duration: float):
        """
        Создание и подготовка к работе объекта "Аудиокнига".

        :param name: Название книги.
        :param author: Автор книги.
        :param price: Цена книги.
        :param duration: Длительность прослушивания в минутах.
        """
        super().__init__(name, author, price)
        self.duration = duration

    @property
    def duration(self) -> float:
        """Длительность прослушивания в минутах."""
        return self._duration

    @duration.setter
    def duration(self, new_duration: Union[int, float]) -> None:
        if not isinstance(new_duration, (int, float)):
            raise TypeError("Длительность должна быть числом.")
        if new_duration <= 0:
            raise ValueError("Длительность должна быть положительной.")
        self._duration = new_duration

    def __str__(self) -> str:
        return f"Аудиокнига {self.name}. Автор {self.author}. Длительность {self.duration} мин."
