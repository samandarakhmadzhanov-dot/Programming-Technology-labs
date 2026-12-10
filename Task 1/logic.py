
books = []


def add_book(title, author):
    title = title.strip()
    author = author.strip()

    if not title or not author:
        raise ValueError("Название и автор не должны быть пустыми")

    book = {
        "title": title,
        "author": author
    }

    books.append(book)
    return book


def search_book(title):
    title = title.strip()

    if not title:
        raise ValueError("Введите название книги для поиска")

    result = []

    for book in books:
        if title.lower() in book["title"].lower():
            result.append(book)

    return result


def get_all_books():
    return books.copy()


def delete_book(title):
    title = title.strip()

    if not title:
        raise ValueError("Введите название книги")

    for book in books:
        if book["title"].lower() == title.lower():
            books.remove(book)
            return True

    return False
