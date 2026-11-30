import json
from pathlib import Path
from tempfile import TemporaryDirectory

from analysis import (
    validate_todos,
    completion_counts,
    top_users,
    select_tasks
)


todos = [
    {"id": 1, "userId": 5, "title": "Ввод", "completed": True},
    {"id": 2, "userId": 5, "title": "Циклы", "completed": False},
    {"id": 3, "userId": 10, "title": "Строки", "completed": True},
    {"id": 4, "userId": 10, "title": "Файлы", "completed": True},
    {"id": 5, "userId": 5, "title": "Списки", "completed": True}
]

# Проверка структуры
validate_todos(todos)

# Подсчёт завершённых задач
counts = completion_counts(todos)
assert counts == {5: 2, 10: 2}

# Поиск лидеров
assert top_users(counts) == [5, 10]

# Завершённые задачи лидеров
leaders = []

for todo in todos:
    if todo["userId"] in top_users(counts) and todo["completed"]:
        leaders.append(todo)

assert [todo["id"] for todo in leaders] == [1, 3, 4, 5]

# Проверка индивидуального варианта 4
selected = select_tasks(todos, 5, 2)
assert [todo["id"] for todo in selected] == [5]

# Равенство порогу не подходит: нужно строго больше
assert select_tasks(todos, 5, 5) == []

# Неизвестный пользователь
assert select_tasks(todos, 100, 2) == []

# Пользователь существует, но совпадений нет
assert select_tasks(todos, 5, 100) == []

# Пустой набор
assert completion_counts([]) == {}
assert top_users({}) == []
assert select_tasks([], 5, 2) == []

# Все задачи незавершённые
unfinished = [
    {"id": 1, "userId": 7, "title": "Задача", "completed": False},
    {"id": 2, "userId": 8, "title": "Другая задача", "completed": False}
]

assert completion_counts(unfinished) == {7: 0, 8: 0}
assert top_users(completion_counts(unfinished)) == []

# Один лидер
assert top_users({5: 3, 10: 1}) == [5]

# Несколько лидеров
assert top_users({5: 2, 10: 2, 15: 1}) == [5, 10]

# Пользователь без завершённых задач учитывается
mixed = [
    {"id": 1, "userId": 5, "title": "Ввод", "completed": True},
    {"id": 2, "userId": 10, "title": "Циклы", "completed": False}
]

assert completion_counts(mixed) == {5: 1, 10: 0}

# Дополнительные ключи разрешены
extra_key = [
    {
        "id": 1,
        "userId": 5,
        "title": "Ввод",
        "completed": True,
        "extra": "пример"
    }
]
validate_todos(extra_key)


def check_error(data):
    try:
        validate_todos(data)
    except ValueError:
        pass
    else:
        assert False, "Ошибка не обнаружена"


# Вместо списка передан словарь
check_error({"id": 1})

# Повторяющийся ID
check_error([
    {"id": 1, "userId": 5, "title": "А", "completed": True},
    {"id": 1, "userId": 10, "title": "Б", "completed": False}
])

# Отсутствует userId
check_error([
    {"id": 1, "title": "А", "completed": True}
])

# completed имеет неправильный тип
check_error([
    {"id": 1, "userId": 5, "title": "А", "completed": "false"}
])

# bool не считается подходящим целым ID
check_error([
    {"id": True, "userId": 5, "title": "А", "completed": True}
])


# Проверка записи и повторного чтения JSON
with TemporaryDirectory() as directory:
    path = Path(directory) / "selected.json"

    with open(path, "w", encoding="utf-8") as file:
        json.dump(selected, file, ensure_ascii=False, indent=2)

    with open(path, "r", encoding="utf-8") as file:
        restored = json.load(file)

    assert restored == selected

print("Все проверки пройдены")