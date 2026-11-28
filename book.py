from dataclasses import dataclass


class Book:
    def __init__(self, title: str, author: str, year: int, status: str = "доступна"):
        self.title = title
        self.author = author
        self.year = year
        self.status = status

    def __str__(self):
        return f"«{self.title}» — {self.author} ({self.year}) [{self.status}]"
