
import unittest
from mini_project.logic import add_book, search_book, get_all_books, delete_book, books


class TestBookCatalog(unittest.TestCase):

    def setUp(self):
        books.clear()

    def test_add_book(self):
        add_book("Гарри Поттер", "Джоан Роулинг")
        self.assertEqual(len(books), 1)

    def test_search_book(self):
        add_book("Гарри Поттер", "Джоан Роулинг")
        result = search_book("Гарри")
        self.assertEqual(len(result), 1)

    def test_search_not_found(self):
        result = search_book("Война и мир")
        self.assertEqual(result, [])

    def test_empty_title(self):
        with self.assertRaises(ValueError):
            add_book("", "Автор")

    def test_empty_author(self):
        with self.assertRaises(ValueError):
            add_book("Книга", "")

    def test_empty_search(self):
        with self.assertRaises(ValueError):
            search_book("")

    def test_delete_book(self):
        add_book("Маленький принц", "Антуан де Сент-Экзюпери")
        self.assertTrue(delete_book("Маленький принц"))
        self.assertEqual(len(books), 0)

    def test_empty_catalog(self):
        self.assertEqual(get_all_books(), [])


if __name__ == "__main__":
    unittest.main()
