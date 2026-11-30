
import json
import tempfile
import unittest

from pathlib import Path

from storage import load_records, save_records


class TestStorage(unittest.TestCase):

    def test_save_and_load(self):
        records = [
            {
                "id": 1,
                "title": "Бег",
                "category": "кардио",
                "amount": 30,
                "completed": True
            },
            {
                "id": 2,
                "title": "Йога",
                "category": "гибкость",
                "amount": 20,
                "completed": False
            }
        ]

        with tempfile.TemporaryDirectory() as folder:
            path = Path(folder) / "data.json"

            save_records(path, records)

            loaded = load_records(path)

            self.assertEqual(loaded, records)

    def test_empty_list(self):
        with tempfile.TemporaryDirectory() as folder:
            path = Path(folder) / "data.json"

            path.write_text("[]", encoding="utf-8")

            self.assertEqual(load_records(path), [])

    def test_invalid_json(self):
        with tempfile.TemporaryDirectory() as folder:
            path = Path(folder) / "data.json"

            path.write_text("[broken", encoding="utf-8")

            with self.assertRaises(json.JSONDecodeError):
                load_records(path)

    def test_invalid_structure(self):
        with tempfile.TemporaryDirectory() as folder:
            path = Path(folder) / "data.json"

            path.write_text('[{"id": 1}]', encoding="utf-8")

            with self.assertRaises(ValueError):
                load_records(path)

    def test_missing_file(self):
        with tempfile.TemporaryDirectory() as folder:
            path = Path(folder) / "missing.json"

            with self.assertRaises(FileNotFoundError):
                load_records(path)


if __name__ == "__main__":
    unittest.main()