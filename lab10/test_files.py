from pathlib import Path
from tempfile import TemporaryDirectory
import csv

from files_lab import read_matrix, selected_sum, export_csv


with TemporaryDirectory() as directory:
    folder = Path(directory)
    path = folder / "matrix.txt"

    # Обычная матрица
    path.write_text("2 3\n1 -2 3\n4 0 -6\n", encoding="utf-8")

    matrix = read_matrix(path)

    assert matrix == [[1, -2, 3], [4, 0, -6]]
    assert selected_sum(matrix) == 4

    # Матрица из одного элемента
    path.write_text("1 1\n0\n", encoding="utf-8")
    assert read_matrix(path) == [[0]]

    # Пустой файл
    path.write_text("", encoding="utf-8")

    try:
        read_matrix(path)
    except ValueError:
        pass
    else:
        assert False, "Ошибка не обнаружена"

    # Неправильный заголовок
    path.write_text("0 3\n", encoding="utf-8")

    try:
        read_matrix(path)
    except ValueError:
        pass
    else:
        assert False, "Ошибка не обнаружена"

    # Неправильное количество чисел
    path.write_text("1 2\n1\n", encoding="utf-8")

    try:
        read_matrix(path)
    except ValueError as error:
        assert "Строка 2" in str(error)
    else:
        assert False, "Ошибка не обнаружена"

    # Нечисловое значение
    path.write_text("1 2\n1 x\n", encoding="utf-8")

    try:
        read_matrix(path)
    except ValueError as error:
        assert "Строка 2" in str(error)
    else:
        assert False, "Ошибка не обнаружена"

    # Лишняя строка
    path.write_text("1 1\n5\n6\n", encoding="utf-8")

    try:
        read_matrix(path)
    except ValueError:
        pass
    else:
        assert False, "Ошибка не обнаружена"

    # Отсутствующий файл
    missing_path = folder / "missing.txt"

    try:
        read_matrix(missing_path)
    except FileNotFoundError:
        pass
    else:
        assert False, "Ошибка не обнаружена"

    # Проверка экспорта в CSV
    matrix = [[1, -2, 3], [4, 0, -6]]
    csv_path = folder / "matrix.csv"

    export_csv(matrix, csv_path)

    with open(csv_path, "r", encoding="utf-8", newline="") as file:
        reader = list(csv.reader(file))

    assert reader == [["1", "-2", "3"], ["4", "0", "-6"]]

print("Все проверки пройдены")