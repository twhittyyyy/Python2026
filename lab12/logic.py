
def validate_records(records):
    """Проверяет правильность всех записей."""

    if not isinstance(records, list):
        raise ValueError("Корень JSON должен быть списком")

    required_keys = {"id", "title", "category", "amount", "completed"}
    used_ids = set()

    for number, record in enumerate(records, start=1):
        if not isinstance(record, dict):
            raise ValueError(f"Запись {number} должна быть словарём")

        if not required_keys.issubset(record):
            raise ValueError(f"В записи {number} отсутствуют обязательные поля")

        record_id = record["id"]

        if type(record_id) is not int or record_id <= 0:
            raise ValueError("ID должен быть положительным целым числом")

        if record_id in used_ids:
            raise ValueError(f"Повторяется ID {record_id}")

        used_ids.add(record_id)

        if not isinstance(record["title"], str) or not record["title"].strip():
            raise ValueError("Название должно быть непустой строкой")

        if not isinstance(record["category"], str) or not record["category"].strip():
            raise ValueError("Категория должна быть непустой строкой")

        amount = record["amount"]

        if type(amount) is not int or amount < 0:
            raise ValueError("Продолжительность должна быть целым числом не меньше нуля")

        if type(record["completed"]) is not bool:
            raise ValueError("Статус должен иметь значение true или false")


def add_record(records, title, category, amount):
    """Добавляет новую тренировку и возвращает созданную запись."""

    title = title.strip()
    category = category.strip()

    if not title:
        raise ValueError("Название не должно быть пустым")

    if not category:
        raise ValueError("Категория не должна быть пустой")

    if type(amount) is not int or amount < 0:
        raise ValueError("Продолжительность должна быть целым числом не меньше нуля")

    new_id = max([record["id"] for record in records], default=0) + 1

    record = {
        "id": new_id,
        "title": title,
        "category": category,
        "amount": amount,
        "completed": False
    }

    records.append(record)

    return record


def find_records(records, query):
    """Ищет тренировки по части названия без учёта регистра."""

    query = query.strip().lower()

    if not query:
        raise ValueError("Поисковый запрос не должен быть пустым")

    result = []

    for record in records:
        if query in record["title"].lower():
            result.append(record)

    return result


def set_completed(records, record_id, completed):
    """Изменяет статус тренировки. Возвращает False, если ID не найден."""

    if type(completed) is not bool:
        raise ValueError("Статус должен быть логическим значением")

    for record in records:
        if record["id"] == record_id:
            record["completed"] = completed
            return True

    return False


def delete_record(records, record_id):
    """Удаляет тренировку по ID. Возвращает False, если запись не найдена."""

    for index, record in enumerate(records):
        if record["id"] == record_id:
            del records[index]
            return True

    return False


def statistics(records):
    """Подсчитывает статистику, не изменяя исходный список."""

    completed_count = 0
    total_amount = 0
    category_totals = {}

    for record in records:
        if record["completed"]:
            completed_count += 1

        total_amount += record["amount"]

        category = record["category"].strip()
        category_totals[category] = category_totals.get(category, 0) + record["amount"]

    return {
        "total": len(records),
        "completed": completed_count,
        "not_completed": len(records) - completed_count,
        "amount": total_amount,
        "by_category": category_totals
    }