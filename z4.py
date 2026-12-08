class Book:
    def __init__(self, title, author):
        self.title=title
        self.author=author

    def __str__(self):
        return f"{self.title} - {self.author}"

    def __repr__(self):
        return f"Book('{self.title}')"

def main():
    books=[
        Book("Мастер и Маргарита", "М. Булгаков"),
        Book("Преступление и наказание", "Ф. Достоевский"),
        Book("Война и мир", "Л. Толстой"),
    ]
    for book in books:
        print(book)
    print(books)

    # Список печатается через __repr__, поэтому видны Book('')

if __name__=="__main__":
    main()