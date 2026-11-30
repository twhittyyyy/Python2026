def validate_todos(data):
    if type(data) is not list:
        raise ValueError("Корень JSON должен быть списком")

    used_ids = set()

    for i, todo in enumerate(data):
        if type(todo) is not dict:
            raise ValueError(f"Запись {i + 1} должна быть словарём")

        if "id" not in todo:
            raise ValueError(f"Запись {i + 1}: отсутствует id")

        if type(todo["id"]) is not int or todo["id"] <= 0:
            raise ValueError(f"Запись {i + 1}: id должен быть положительным целым числом")

        if todo["id"] in used_ids:
            raise ValueError(f"Запись {i + 1}: повторяется id")

        used_ids.add(todo["id"])

        if "userId" not in todo:
            raise ValueError(f"Запись {i + 1}: отсутствует userId")

        if type(todo["userId"]) is not int or todo["userId"] <= 0:
            raise ValueError(f"Запись {i + 1}: userId должен быть положительным целым числом")

        if "title" not in todo:
            raise ValueError(f"Запись {i + 1}: отсутствует title")

        if type(todo["title"]) is not str or not todo["title"].strip():
            raise ValueError(f"Запись {i + 1}: название должно быть непустой строкой")

        if "completed" not in todo:
            raise ValueError(f"Запись {i + 1}: отсутствует completed")

        if type(todo["completed"]) is not bool:
            raise ValueError(f"Запись {i + 1}: completed должен быть логическим значением")


def completion_counts(todos):
    counts = {}

    for todo in todos:
        user_id = todo["userId"]

        if user_id not in counts:
            counts[user_id] = 0

        if todo["completed"]:
            counts[user_id] += 1

    return counts


def top_users(counts):
    if not counts:
        return []

    maximum = max(counts.values())

    if maximum == 0:
        return []

    leaders = []

    for user_id, count in counts.items():
        if count == maximum:
            leaders.append(user_id)

    return sorted(leaders)


def select_tasks(todos, user_id, parameter=None):
    selected = []

    for todo in todos:
        if todo["userId"] == user_id and todo["id"] > parameter:
            selected.append(todo)

    return selected