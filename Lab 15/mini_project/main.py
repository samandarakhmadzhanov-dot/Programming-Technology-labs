
from mini_project.logic import add_book, search_book, get_all_books, delete_book


def main():
    while True:
        print("\n===== КАТАЛОГ КНИГ =====")
        print("1. Добавить книгу")
        print("2. Найти книгу")
        print("3. Показать все книги")
        print("4. Удалить книгу")
        print("0. Выход")

        choice = input("Выберите действие: ")

        try:
            if choice == "1":
                title = input("Название книги: ")
                author = input("Автор книги: ")

                add_book(title, author)
                print("Книга успешно добавлена!")

            elif choice == "2":
                title = input("Введите название для поиска: ")
                result = search_book(title)

                if result:
                    for book in result:
                        print(f"Название: {book['title']} | Автор: {book['author']}")
                else:
                    print("Книга не найдена.")

            elif choice == "3":
                books = get_all_books()

                if books:
                    for book in books:
                        print(f"Название: {book['title']} | Автор: {book['author']}")
                else:
                    print("Каталог пока пуст.")

            elif choice == "4":
                title = input("Введите название книги: ")

                if delete_book(title):
                    print("Книга удалена.")
                else:
                    print("Книга не найдена.")

            elif choice == "0":
                print("Программа завершена.")
                break

            else:
                print("Ошибка! Выберите пункт от 0 до 4.")

        except ValueError as error:
            print("Ошибка:", error)


if __name__ == "__main__":
    main()
