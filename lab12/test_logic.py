
import unittest

from logic import (
    add_record,
    delete_record,
    find_records,
    set_completed,
    statistics,
    validate_records
)


def sample_records():
    return [
        {
            "id": 1,
            "title": "Пробежка",
            "category": "кардио",
            "amount": 30,
            "completed": True
        },
        {
            "id": 2,
            "title": "Силовая",
            "category": "силовые",
            "amount": 45,
            "completed": False
        },
        {
            "id": 3,
            "title": "Растяжка",
            "category": "гибкость",
            "amount": 20,
            "completed": True
        },
        {
            "id": 4,
            "title": "Велотренировка",
            "category": "кардио",
            "amount": 40,
            "completed": False
        },
        {
            "id": 5,
            "title": "Зарядка",
            "category": "общая",
            "amount": 15,
            "completed": True
        }
    ]


class TestLogic(unittest.TestCase):

    def test_statistics(self):
        records = sample_records()
        result = statistics(records)

        self.assertEqual(result["total"], 5)
        self.assertEqual(result["completed"], 3)
        self.assertEqual(result["not_completed"], 2)
        self.assertEqual(result["amount"], 150)
        self.assertEqual(result["by_category"]["кардио"], 70)
        self.assertEqual(result["by_category"]["силовые"], 45)

    def test_empty_statistics(self):
        self.assertEqual(statistics([]), {
            "total": 0,
            "completed": 0,
            "not_completed": 0,
            "amount": 0,
            "by_category": {}
        })

    def test_add_and_next_id(self):
        records = sample_records()

        record = add_record(records, "  Пробежка  ", "  кардио  ", 25)

        self.assertEqual(record["id"], 6)
        self.assertEqual(record["title"], "Пробежка")
        self.assertEqual(record["category"], "кардио")
        self.assertFalse(record["completed"])

        del records[0]

        next_record = add_record(records, "Новая тренировка", "общая", 10)

        self.assertEqual(next_record["id"], 7)

    def test_add_to_empty_list(self):
        records = []

        record = add_record(records, "Тест", "общая", 0)

        self.assertEqual(record["id"], 1)

    def test_same_titles_are_allowed(self):
        records = []

        add_record(records, "Тренировка", "кардио", 10)
        add_record(records, "Тренировка", "силовые", 20)

        self.assertEqual(records[0]["id"], 1)
        self.assertEqual(records[1]["id"], 2)

    def test_find_without_case(self):
        records = sample_records()

        result = find_records(records, "ПРО")

        self.assertEqual([item["id"] for item in result], [1])

    def test_empty_search_is_error(self):
        with self.assertRaises(ValueError):
            find_records(sample_records(), "   ")

    def test_set_status(self):
        records = sample_records()

        self.assertTrue(set_completed(records, 2, True))
        self.assertTrue(records[1]["completed"])

        self.assertFalse(set_completed(records, 100, True))

    def test_delete(self):
        records = sample_records()

        self.assertTrue(delete_record(records, 1))

        self.assertEqual(
            [item["id"] for item in records],
            [2, 3, 4, 5]
        )

        self.assertFalse(delete_record(records, 100))

    def test_category_whitespace(self):
        records = [
            {
                "id": 1,
                "title": "А",
                "category": " кардио ",
                "amount": 10,
                "completed": False
            },
            {
                "id": 2,
                "title": "Б",
                "category": "кардио",
                "amount": 5,
                "completed": True
            }
        ]

        self.assertEqual(
            statistics(records)["by_category"],
            {"кардио": 15}
        )

    def test_validation(self):
        validate_records(sample_records())

    def test_invalid_records(self):
        invalid_values = [
            "not a list",

            [
                {"id": 1, "title": "А", "category": "Б", "amount": 1, "completed": False},
                {"id": 1, "title": "В", "category": "Б", "amount": 2, "completed": True}
            ],

            [
                {"id": True, "title": "А", "category": "Б", "amount": 1, "completed": False}
            ],

            [
                {"id": 1, "title": "А", "category": "Б", "amount": True, "completed": False}
            ],

            [
                {"id": 1, "title": "А", "category": "Б", "amount": 1, "completed": 1}
            ],

            [
                {"id": 1, "title": "  ", "category": "Б", "amount": 1, "completed": False}
            ],

            [
                {"id": 1, "title": "А", "category": " ", "amount": 1, "completed": False}
            ],

            [
                {"id": 1, "title": "А", "category": "Б", "amount": -1, "completed": False}
            ],

            [
                {"id": 1, "title": "А", "category": "Б", "amount": 1}
            ]
        ]

        for value in invalid_values:
            with self.subTest(value=value):
                with self.assertRaises(ValueError):
                    validate_records(value)


if __name__ == "__main__":
    unittest.main()