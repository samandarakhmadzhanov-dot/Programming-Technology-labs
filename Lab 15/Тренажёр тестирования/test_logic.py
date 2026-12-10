
import unittest
from logic import (
    QUESTIONS,
    check_answer,
    calculate_result,
    create_report,
    get_grade
)


class TestTestingTrainer(unittest.TestCase):

    def test_correct_answer(self):
        self.assertTrue(check_answer(1, 1))

    def test_wrong_answer(self):
        self.assertFalse(check_answer(2, 1))

    def test_invalid_answer(self):
        with self.assertRaises(ValueError):
            check_answer(5, 1)

    def test_zero_answer(self):
        with self.assertRaises(ValueError):
            check_answer(0, 1)

    def test_string_answer(self):
        with self.assertRaises(ValueError):
            check_answer("1", 1)

    def test_calculate_result(self):
        answers = [1] * len(QUESTIONS)
        result = calculate_result(answers, QUESTIONS)
        self.assertEqual(result["correct"], 1)

    def test_all_correct_answers(self):
        answers = [q["answer"] for q in QUESTIONS]
        result = calculate_result(answers, QUESTIONS)
        self.assertEqual(result["correct"], 10)
        self.assertEqual(result["percentage"], 100)

    def test_all_wrong_answers(self):
        answers = [1 if q["answer"] != 1 else 2 for q in QUESTIONS]
        result = calculate_result(answers, QUESTIONS)
        self.assertEqual(result["correct"], 0)

    def test_incorrect_number_of_answers(self):
        with self.assertRaises(ValueError):
            calculate_result([1, 2], QUESTIONS)

    def test_create_report(self):
        answers = [q["answer"] for q in QUESTIONS]
        report = create_report(answers, QUESTIONS)
        self.assertEqual(len(report["report"]), 10)

    def test_grade(self):
        self.assertEqual(get_grade(95), "Отлично")
        self.assertEqual(get_grade(75), "Хорошо")
        self.assertEqual(get_grade(55), "Удовлетворительно")
        self.assertEqual(get_grade(30), "Неудовлетворительно")


if __name__ == "__main__":
    unittest.main()
