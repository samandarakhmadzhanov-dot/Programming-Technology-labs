
import unittest
import tempfile
import os
from datetime import date

from logic import (
    create_task,
    complete_task,
    delete_task,
    filter_tasks,
    save_tasks,
    load_tasks,
    parse_date
)


class TestPersonalPlanner(unittest.TestCase):

    def setUp(self):
        self.tasks = {}

    def test_create_task(self):
        task = create_task(self.tasks, "Учеба", "2026-12-15", "high")
        self.assertEqual(task["title"], "Учеба")

    def test_empty_title(self):
        with self.assertRaises(ValueError):
            create_task(self.tasks, "", "2026-12-15")

    def test_invalid_date(self):
        with self.assertRaises(ValueError):
            create_task(self.tasks, "Учеба", "15-12-2026")

    def test_invalid_priority(self):
        with self.assertRaises(ValueError):
            create_task(self.tasks, "Учеба", "2026-12-15", "urgent")

    def test_complete_task(self):
        create_task(self.tasks, "Учеба", "2026-12-15")
        result = complete_task(self.tasks, 1)
        self.assertTrue(result["done"])

    def test_complete_missing_task(self):
        with self.assertRaises(ValueError):
            complete_task(self.tasks, 10)

    def test_delete_task(self):
        create_task(self.tasks, "Учеба", "2026-12-15")
        delete_task(self.tasks, 1)
        self.assertEqual(len(self.tasks), 0)

    def test_filter_priority(self):
        create_task(self.tasks, "Задача 1", "2026-12-15", "high")
        create_task(self.tasks, "Задача 2", "2026-12-16", "low")
        result = filter_tasks(self.tasks, priority="high")
        self.assertEqual(len(result), 1)

    def test_filter_completed(self):
        create_task(self.tasks, "Учеба", "2026-12-15")
        complete_task(self.tasks, 1)
        result = filter_tasks(self.tasks, done=True)
        self.assertEqual(len(result), 1)

    def test_filter_overdue(self):
        create_task(self.tasks, "Старая задача", "2026-12-01")
        result = filter_tasks(self.tasks, overdue_on=date(2026, 12, 10))
        self.assertEqual(len(result), 1)

    def test_save_and_load(self):
        create_task(self.tasks, "Учеба", "2026-12-15")

        with tempfile.TemporaryDirectory() as folder:
            path = os.path.join(folder, "tasks.json")
            save_tasks(self.tasks, path)
            loaded = load_tasks(path)

        self.assertEqual(loaded, self.tasks)

    def test_parse_date(self):
        result = parse_date("2026-12-10")
        self.assertEqual(result, date(2026, 12, 10))


if __name__ == "__main__":
    unittest.main()
