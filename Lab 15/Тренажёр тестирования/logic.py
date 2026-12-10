
QUESTIONS = [
    {
        "question": "Что такое Python?",
        "options": ["Язык программирования", "База данных", "Операционная система", "Браузер"],
        "answer": 1
    },
    {
        "question": "Какой тип данных используется для целых чисел?",
        "options": ["str", "int", "float", "bool"],
        "answer": 2
    },
    {
        "question": "Как вывести текст на экран?",
        "options": ["input()", "print()", "write()", "show()"],
        "answer": 2
    },
    {
        "question": "Как обозначается список в Python?",
        "options": ["{}", "()", "[]", "<>"],
        "answer": 3
    },
    {
        "question": "Как создать функцию в Python?",
        "options": ["function", "def", "func", "create"],
        "answer": 2
    },
    {
        "question": "Какой оператор используется для проверки равенства?",
        "options": ["=", "==", "!=", ">"],
        "answer": 2
    },
    {
        "question": "Какой цикл используется для перебора элементов?",
        "options": ["if", "for", "def", "try"],
        "answer": 2
    },
    {
        "question": "Какой тип данных хранит True или False?",
        "options": ["int", "str", "bool", "list"],
        "answer": 3
    },
    {
        "question": "Для чего используется input()?",
        "options": ["Для вывода текста", "Для ввода данных", "Для удаления", "Для сортировки"],
        "answer": 2
    },
    {
        "question": "Как обработать ошибку в Python?",
        "options": ["if/else", "for", "try/except", "print"],
        "answer": 3
    }
]


def check_answer(user_answer, correct_answer):
    if not isinstance(user_answer, int) or isinstance(user_answer, bool):
        raise ValueError("Ответ должен быть числом")
    if user_answer < 1 or user_answer > 4:
        raise ValueError("Выберите вариант от 1 до 4")
    return user_answer == correct_answer


def calculate_result(answers, questions):
    if len(answers) != len(questions):
        raise ValueError("Количество ответов не совпадает с количеством вопросов")

    correct = 0

    for answer, question in zip(answers, questions):
        if check_answer(answer, question["answer"]):
            correct += 1

    total = len(questions)
    percentage = correct / total * 100 if total else 0

    return {
        "correct": correct,
        "total": total,
        "percentage": percentage,
        "incorrect": total - correct
    }


def create_report(answers, questions):
    result = calculate_result(answers, questions)

    report = []
    for i, (answer, question) in enumerate(zip(answers, questions), 1):
        status = "Правильно" if answer == question["answer"] else "Неправильно"
        report.append({
            "number": i,
            "question": question["question"],
            "user_answer": question["options"][answer - 1],
            "correct_answer": question["options"][question["answer"] - 1],
            "status": status
        })

    result["report"] = report
    return result


def get_grade(percentage):
    if percentage >= 90:
        return "Отлично"
    elif percentage >= 70:
        return "Хорошо"
    elif percentage >= 50:
        return "Удовлетворительно"
    return "Неудовлетворительно"
