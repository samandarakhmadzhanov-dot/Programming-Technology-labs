
from logic import QUESTIONS, check_answer, create_report, get_grade


def main():
    answers = []

    print("\n================================")
    print("       ТРЕНАЖЁР ТЕСТИРОВАНИЯ")
    print("================================")
    print("Количество вопросов:", len(QUESTIONS))
    print("За каждый правильный ответ: 1 балл")

    input("\nНажмите Enter, чтобы начать тест...")

    for i, question in enumerate(QUESTIONS, 1):
        print(f"\nВопрос {i}: {question['question']}")

        for number, option in enumerate(question["options"], 1):
            print(f"{number}. {option}")

        while True:
            try:
                answer = int(input("Ваш ответ (1-4): "))
                check_answer(answer, question["answer"])
                answers.append(answer)
                break
            except ValueError as error:
                print("Ошибка:", error)

    result = create_report(answers, QUESTIONS)

    print("\n================================")
    print("          ИТОГОВЫЙ ОТЧЁТ")
    print("================================")

    print("Всего вопросов:", result["total"])
    print("Правильных ответов:", result["correct"])
    print("Неправильных ответов:", result["incorrect"])
    print(f"Результат: {result['percentage']:.1f}%")
    print("Оценка:", get_grade(result["percentage"]))

    print("\nПОДРОБНЫЙ ОТЧЁТ")

    for item in result["report"]:
        print(f"\nВопрос {item['number']}: {item['question']}")
        print("Ваш ответ:", item["user_answer"])
        print("Правильный ответ:", item["correct_answer"])
        print("Результат:", item["status"])

    print("\nТестирование завершено!")


if __name__ == "__main__":
    main()
