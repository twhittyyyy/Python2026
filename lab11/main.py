import json
from pathlib import Path

from analysis import validate_todos, completion_counts, top_users, select_tasks


def read_positive_integer():
    while True:
        value = input("Введите положительный ID пользователя: ")

        try:
            number = int(value)
        except ValueError:
            print("Нужно ввести целое число")
            continue

        if number <= 0:
            print("Число должно быть больше нуля")
        else:
            return number


def read_nonnegative_integer():
    while True:
        value = input("Введите порог ID: ")

        try:
            number = int(value)
        except ValueError:
            print("Нужно ввести целое число")
            continue

        if number < 0:
            print("Число не должно быть отрицательным")
        else:
            return number


def save_json(data, path):
    with open(path, "w", encoding="utf-8") as file:
        json.dump(data, file, ensure_ascii=False, indent=2)


def main():
    folder = Path(__file__).resolve().parent
    source = folder / "todos.json"
    leaders_file = folder / "leaders.json"
    selected_file = folder / "selected.json"

    try:
        with open(source, "r", encoding="utf-8") as file:
            todos = json.load(file)

        validate_todos(todos)

        counts = completion_counts(todos)
        leaders = top_users(counts)

        leader_tasks = []

        for todo in todos:
            if todo["userId"] in leaders and todo["completed"]:
                leader_tasks.append(todo)

        print("Количество выполненных задач:")
        for user_id in sorted(counts):
            print(f"Пользователь {user_id}: {counts[user_id]}")

        print("Лидеры:", leaders)

        user_id = read_positive_integer()
        parameter = read_nonnegative_integer()

        selected = select_tasks(todos, user_id, parameter)

        # Запись начинается только после чтения и проверки входных данных.
        save_json(leader_tasks, leaders_file)
        save_json(selected, selected_file)

        print("\nЗадачи лидеров сохранены в leaders.json")
        print("Выбранные задачи сохранены в selected.json")
        print("Количество выбранных задач:", len(selected))

    except FileNotFoundError:
        print("Ошибка: файл todos.json не найден")

    except UnicodeError:
        print("Ошибка: неправильная кодировка файла")

    except json.JSONDecodeError as error:
        print("Ошибка JSON:", error)

    except ValueError as error:
        print("Ошибка структуры данных:", error)

    except OSError as error:
        print("Ошибка доступа к файлу:", error)


if __name__ == "__main__":
    main()