
import json
import os
from datetime import date, datetime

PRIORITIES = {"low": 1, "medium": 2, "high": 3}
DATE_FORMAT = "%Y-%m-%d"


def parse_date(value):
    if not isinstance(value, str):
        raise ValueError("Дата должна быть строкой")
    try:
        return datetime.strptime(value.strip(), DATE_FORMAT).date()
    except ValueError:
        raise ValueError("Введите дату в формате ГГГГ-ММ-ДД")


def create_task(tasks, title, due, priority="medium"):
    if not isinstance(title, str) or not title.strip():
        raise ValueError("Название задачи не может быть пустым")

    parsed_due = parse_date(due)

    if priority not in PRIORITIES:
        raise ValueError("Приоритет должен быть low, medium или high")

    new_id = max(tasks, default=0) + 1

    task = {
        "id": new_id,
        "title": title.strip(),
        "due": parsed_due.isoformat(),
        "priority": priority,
        "done": False
    }

    tasks[new_id] = task
    return task


def complete_task(tasks, task_id):
    if task_id not in tasks:
        raise ValueError("Задача не найдена")

    if tasks[task_id]["done"]:
        raise ValueError("Задача уже выполнена")

    tasks[task_id]["done"] = True
    return tasks[task_id]


def delete_task(tasks, task_id):
    if task_id not in tasks:
        raise ValueError("Задача не найдена")

    return tasks.pop(task_id)


def filter_tasks(tasks, priority=None, done=None, overdue_on=None):
    if priority is not None and priority not in PRIORITIES:
        raise ValueError("Неизвестный приоритет")

    if done is not None and not isinstance(done, bool):
        raise ValueError("Статус должен быть True или False")

    if overdue_on is not None and not isinstance(overdue_on, date):
        raise ValueError("Дата фильтрации должна иметь тип date")

    result = []

    for task in tasks.values():
        if priority is not None and task["priority"] != priority:
            continue

        if done is not None and task["done"] != done:
            continue

        if overdue_on is not None:
            if task["done"] or parse_date(task["due"]) >= overdue_on:
                continue

        result.append(task)

    return sorted(
        result,
        key=lambda task: (-PRIORITIES[task["priority"]], task["due"])
    )


def save_tasks(tasks, filename="tasks.json"):
    data = {str(key): value for key, value in tasks.items()}

    with open(filename, "w", encoding="utf-8") as file:
        json.dump(data, file, ensure_ascii=False, indent=4)


def load_tasks(filename="tasks.json"):
    if not os.path.exists(filename):
        return {}

    try:
        with open(filename, "r", encoding="utf-8") as file:
            data = json.load(file)

        if not isinstance(data, dict):
            raise ValueError("Неверный формат файла")

        tasks = {}

        for key, task in data.items():
            if not isinstance(task, dict):
                raise ValueError("Некорректная задача")

            task_id = int(key)

            if task_id <= 0 or task.get("id") != task_id:
                raise ValueError("Некорректный ID задачи")

            if not isinstance(task.get("title"), str) or not task["title"].strip():
                raise ValueError("Некорректное название задачи")

            parsed_due = parse_date(task.get("due"))

            if parsed_due.isoformat() != task["due"]:
                raise ValueError("Неверный формат даты")

            if task.get("priority") not in PRIORITIES:
                raise ValueError("Некорректный приоритет")

            if not isinstance(task.get("done"), bool):
                raise ValueError("Некорректный статус задачи")

            tasks[task_id] = task

        return tasks

    except (json.JSONDecodeError, TypeError, KeyError, OSError) as error:
        raise ValueError("Не удалось загрузить файл задач") from error


def today():
    return date.today()
