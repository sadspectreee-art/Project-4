class Book:
    def __init__(self, title, author, year, status: str = "доступна"):
        self.title = title
        self.author = author
        self.year = year
        self.status = status

    def __str__(self): #магический метод!
        return f"«{self.title}» — {self.author} ({self.year}) [{self.status}]"
