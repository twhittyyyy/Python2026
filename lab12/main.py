
import json
from pathlib import Path

from logic import (
    add_record,
    delete_record,
    find_records,
    set_completed,
    statistics
)

from storage import load_records, save_records


DATA_FILE = Path(__file__).with_name("data.json")


def read_amount():
    """Запрашивает продолжительность тренировки."""

    while True:
        value = input("Продолжительность тренировки в минутах: ")

        try:
            amount = int(value)
        except ValueError:
            print("Введите целое число.")
            continue

        if amount < 0:
            print("Количество минут не может быть отрицательным.")
            continue

        return amount


def read_id():
    """Запрашивает ID записи."""

    while True:
        value = input("Введите ID записи: ")

        try:
            record_id = int(value)
        except ValueError:
            print("ID должен быть целым числом.")
            continue

        if record_id <= 0:
            print("ID должен быть положительным.")
            continue

        return record_id


def print_records(records):
    """Выводит список тренировок."""

    if not records:
        print("Нет записей")
        return

    print("\nСписок тренировок:")

    for record in sorted(records, key=lambda item: item["id"]):
        if record["completed"]:
            status = "Выполнена"
        else:
            status = "Не выполнена"

        print(
            f'ID: {record["id"]} | '
            f'Название: {record["title"]} | '
            f'Категория: {record["category"]} | '
            f'Продолжительность: {record["amount"]} мин | '
            f'Статус: {status}'
        )


def add_training(records):
    """Добавляет новую тренировку."""

    title = input("Название тренировки: ").strip()

    while not title:
        print("Название не должно быть пустым.")
        title = input("Название тренировки: ").strip()

    category = input("Категория тренировки: ").strip()

    while not category:
        print("Категория не должна быть пустой.")
        category = input("Категория тренировки: ").strip()

    amount = read_amount()

    record = add_record(records, title, category, amount)

    print(f'Запись добавлена. Её ID: {record["id"]}')


def search_trainings(records):
    """Ищет тренировки по названию."""

    query = input("Введите часть названия для поиска: ")

    while not query.strip():
        print("Поисковый запрос не должен быть пустым.")
        query = input("Введите часть названия для поиска: ")

    result = find_records(records, query)

    if result:
        print_records(result)
    else:
        print("По этому запросу ничего не найдено.")


def change_status(records):
    """Изменяет статус тренировки."""

    record_id = read_id()

    found = False

    for record in records:
        if record["id"] == record_id:
            found = True
            break

    if not found:
        print("Запись с таким ID не найдена.")
        return

    print("1 — выполнена")
    print("2 — не выполнена")

    choice = input("Выберите новый статус: ").strip()

    while choice not in ("1", "2"):
        print("Введите 1 или 2.")
        choice = input("Выберите новый статус: ").strip()

    completed = choice == "1"

    set_completed(records, record_id, completed)

    print("Статус изменён.")


def remove_training(records):
    """Удаляет тренировку после подтверждения."""

    record_id = read_id()

    exists = any(record["id"] == record_id for record in records)

    if not exists:
        print("Запись с таким ID не найдена.")
        return

    answer = input("Удалить запись? Введите «да» для подтверждения: ")

    if answer.strip().lower() == "да":
        delete_record(records, record_id)
        print("Запись удалена.")
    else:
        print("Удаление отменено.")


def show_statistics(records):
    """Выводит статистику тренировок."""

    result = statistics(records)

    print("\nСтатистика тренировок:")
    print("Всего записей:", result["total"])
    print("Выполнено:", result["completed"])
    print("Не выполнено:", result["not_completed"])
    print("Общая продолжительность:", result["amount"], "мин")

    print("Продолжительность по категориям:")

    if not result["by_category"]:
        print("Нет данных")
    else:
        for category in sorted(result["by_category"]):
            print(f'{category}: {result["by_category"][category]} мин')


def save_data(records):
    """Сохраняет текущий список тренировок."""

    try:
        save_records(DATA_FILE, records)
    except (OSError, ValueError) as error:
        print("Не удалось сохранить данные:", error)
        return False

    print("Данные успешно сохранены.")
    return True


def show_menu():
    """Выводит главное меню."""

    print("\nПЛАН ТРЕНИРОВОК")
    print("1. Показать записи")
    print("2. Добавить запись")
    print("3. Найти записи")
    print("4. Изменить статус")
    print("5. Удалить запись")
    print("6. Показать статистику")
    print("7. Сохранить данные")
    print("8. Выйти")


def main():
    """Запускает программу и обрабатывает команды меню."""

    try:
        records = load_records(DATA_FILE)
        print("Данные загружены.")

    except FileNotFoundError:
        records = []
        print("Файл data.json не найден. Начинаем с пустого списка.")

    except UnicodeDecodeError as error:
        print("Не удалось прочитать файл: неправильная кодировка.")
        print("Причина:", error)
        return

    except json.JSONDecodeError as error:
        print("Файл data.json содержит некорректный JSON.")
        print("Причина:", error)
        return

    except ValueError as error:
        print("Структура data.json не прошла проверку.")
        print("Причина:", error)
        return

    except OSError as error:
        print("Не удалось открыть файл data.json.")
        print("Причина:", error)
        return

    while True:
        show_menu()

        choice = input("Выберите пункт меню: ").strip()

        if choice == "1":
            print_records(records)

        elif choice == "2":
            add_training(records)

        elif choice == "3":
            search_trainings(records)

        elif choice == "4":
            change_status(records)

        elif choice == "5":
            remove_training(records)

        elif choice == "6":
            show_statistics(records)

        elif choice == "7":
            save_data(records)

        elif choice == "8":
            while True:
                answer = input(
                    "Сохранить текущие данные перед выходом? (да/нет): "
                )

                answer = answer.strip().lower()

                if answer == "да":
                    if save_data(records):
                        print("Работа программы завершена.")
                        return
                    break

                elif answer == "нет":
                    print("Работа программы завершена без сохранения.")
                    return

                else:
                    print("Введите «да» или «нет».")

        else:
            print("Такого пункта нет. Выберите число от 1 до 8.")


if __name__ == "__main__":
    main()
