def word_counts(text):
    words = text.lower().split()
    counts = {}

    for word in words:
        word = word.strip(".,!?;:")

        if word:
            counts[word] = counts.get(word, 0) + 1

    return counts

def print_word_counts(counts):
    for word in sorted(counts):
        print(f"{word}: {counts[word]}")


def common_topics(first, second):
    first_set = set(first)
    second_set = set(second)

    return sorted(first_set & second_set)

def all_topics(first, second):
    first_set = set(first)
    second_set = set(second)

    return sorted(first_set | second_set)

def totals_by_category(records):
    totals = {}

    for record in records:
        category = record["category"]
        amount = record["amount"]

        totals[category] = totals.get(category, 0) + amount

    return totals

def titles_in_category(records, category):
    titles = []

    for record in records:
        if record["category"] == category:
            titles.append(record["title"])

    return titles

def sorted_category_totals(records):
    totals = totals_by_category(records)
    result = []

    for category, total in totals.items():
        result.append((category, total))

    return sorted(result, key=lambda item: (-item[1], item[0]))

def main():
    print("Задание 1. Частоты слов")
    text = input("Введите текст: ")
    counts = word_counts(text)
    print_word_counts(counts)

    print("\nЗадание 2. Учебные интересы")
    first = input("Введите первые темы через пробел: ").lower().split()
    second = input("Введите вторые темы через пробел: ").lower().split()
    print("Общие темы:", common_topics(first, second))
    print("Все темы:", all_topics(first, second))
    print("\nЗадание 3. Словарь и кортеж")
    record = {
        "title": "Python",
        "hours": 4
    }

    record["hours"] = 6
    record["completed"] = False

    pair = (record["title"], record["hours"])
    title, hours = pair

    print("Запись:", record)
    print("Название:", title)
    print("Часы:", hours)
    print("\nЗадание 4. Спортивные тренировки")

    records = [
        {"title": "Бег", "category": "кардио", "amount": 30},
        {"title": "Плавание", "category": "кардио", "amount": 45},
        {"title": "Приседания", "category": "силовая", "amount": 20},
        {"title": "Отжимания", "category": "силовая", "amount": 15},
        {"title": "Йога", "category": "растяжка", "amount": 40},
        {"title": "Планка", "category": "силовая", "amount": 10}
    ]

    totals = totals_by_category(records)

    print("Суммы по категориям:")
    for category in sorted(totals):
        print(category, ":", totals[category])

    category = input("Введите категорию для поиска: ")
    print("Тренировки:", titles_in_category(records, category))
    print("Сортировка по сумме:", sorted_category_totals(records))


if __name__ == "__main__":
    main()