from collections_lab import (
    word_counts,
    common_topics,
    all_topics,
    totals_by_category,
    titles_in_category,
    sorted_category_totals
)


# Проверка частоты слов
assert word_counts("Python, python! SQL") == {
    "python": 2,
    "sql": 1
}

assert word_counts("!!!") == {}
assert word_counts("") == {}


# Проверка учебных интересов
first = ["python", "sql", "python"]
second = ["sql", "git"]

assert common_topics(first, second) == ["sql"]
assert all_topics(first, second) == ["git", "python", "sql"]

assert common_topics([], first) == []
assert all_topics([], first) == ["python", "sql"]


# Проверка спортивных тренировок
records = [
    {"title": "Бег", "category": "кардио", "amount": 30},
    {"title": "Плавание", "category": "кардио", "amount": 45},
    {"title": "Приседания", "category": "силовая", "amount": 20},
    {"title": "Отжимания", "category": "силовая", "amount": 15},
    {"title": "Йога", "category": "растяжка", "amount": 40},
    {"title": "Планка", "category": "силовая", "amount": 10}
]

old_records = [record.copy() for record in records]

assert totals_by_category(records) == {
    "кардио": 75,
    "силовая": 45,
    "растяжка": 40
}

assert titles_in_category(records, "кардио") == ["Бег", "Плавание"]
assert titles_in_category(records, "нет") == []

assert totals_by_category([]) == {}
assert titles_in_category([], "кардио") == []

assert records == old_records


# Проверка дополнительного задания
assert sorted_category_totals(records) == [
    ("кардио", 75),
    ("силовая", 45),
    ("растяжка", 40)
]

# Проверка одинаковых сумм
same_records = [
    {"title": "A", "category": "вторая", "amount": 10},
    {"title": "B", "category": "первая", "amount": 10}
]

assert sorted_category_totals(same_records) == [
    ("первая", 10),
    ("вторая", 10)
]


print("Все проверки пройдены")