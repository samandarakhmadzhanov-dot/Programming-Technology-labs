
from logic import (
    create_task,
    complete_task,
    delete_task,
    filter_tasks,
    save_tasks,
    load_tasks,
    today
)

FILE_NAME = "tasks.json"


def show_tasks(tasks):
    if not tasks:
        print("Список задач пуст.")
        return

    for task in tasks:
        status = "Выполнена" if task["done"] else "Не выполнена"

        print(f"\nID: {task['id']}")
        print(f"Название: {task['title']}")
        print(f"Срок: {task['due']}")
        print(f"Приоритет: {task['priority']}")
        print(f"Статус: {status}")


def main():
    tasks = load_tasks(FILE_NAME)

    while True:
        print("\n========== ПЛАНИРОВЩИК ==========")
        print("1. Добавить задачу")
        print("2. Показать все задачи")
        print("3. Фильтр задач")
        print("4. Выполнить задачу")
        print("5. Удалить задачу")
        print("6. Показать просроченные задачи")
        print("0. Выход")

        choice = input("\nВыберите действие: ")

        try:
            if choice == "1":
                title = input("Название задачи: ")
                due = input("Срок выполнения (ГГГГ-ММ-ДД): ")

                print("Приоритет: low / medium / high")
                priority = input("Введите приоритет: ").lower().strip()

                task = create_task(tasks, title, due, priority)
                save_tasks(tasks, FILE_NAME)

                print("Задача добавлена. ID:", task["id"])

            elif choice == "2":
                show_tasks(filter_tasks(tasks))

            elif choice == "3":
                print("\n1. Высокий приоритет")
                print("2. Средний приоритет")
                print("3. Низкий приоритет")
                print("4. Выполненные")
                print("5. Невыполненные")

                filter_choice = input("Выберите фильтр: ")

                if filter_choice == "1":
                    result = filter_tasks(tasks, priority="high")
                elif filter_choice == "2":
                    result = filter_tasks(tasks, priority="medium")
                elif filter_choice == "3":
                    result = filter_tasks(tasks, priority="low")
                elif filter_choice == "4":
                    result = filter_tasks(tasks, done=True)
                elif filter_choice == "5":
                    result = filter_tasks(tasks, done=False)
                else:
                    print("Неверный выбор.")
                    continue

                show_tasks(result)

            elif choice == "4":
                task_id = int(input("Введите ID задачи: "))
                complete_task(tasks, task_id)
                save_tasks(tasks, FILE_NAME)
                print("Задача выполнена!")

            elif choice == "5":
                task_id = int(input("Введите ID задачи: "))
                delete_task(tasks, task_id)
                save_tasks(tasks, FILE_NAME)
                print("Задача удалена!")

            elif choice == "6":
                result = filter_tasks(tasks, overdue_on=today())
                show_tasks(result)

            elif choice == "0":
                save_tasks(tasks, FILE_NAME)
                print("Данные сохранены. Программа завершена.")
                break

            else:
                print("Выберите действие от 0 до 6.")

        except ValueError as error:
            print("Ошибка:", error)


if __name__ == "__main__":
    main()
