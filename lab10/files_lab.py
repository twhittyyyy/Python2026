import csv


def read_matrix(path):
    with open(path, "r", encoding="utf-8") as file:
        lines = file.read().splitlines()

    if len(lines) == 0:
        raise ValueError("Файл пустой")

    header = lines[0].split()

    if len(header) != 2:
        raise ValueError("Строка 1: нужно указать количество строк и столбцов")

    try:
        rows = int(header[0])
        columns = int(header[1])
    except ValueError:
        raise ValueError("Строка 1: размеры таблицы должны быть целыми числами")

    if rows <= 0 or columns <= 0:
        raise ValueError("Строка 1: размеры таблицы должны быть больше нуля")

    if len(lines) < rows + 1:
        raise ValueError("В файле недостаточно строк с данными")

    if len(lines) > rows + 1:
        raise ValueError(f"Строка {rows + 2}: лишняя строка")

    matrix = []

    for i in range(rows):
        line_number = i + 2
        parts = lines[i + 1].split()

        if len(parts) != columns:
            raise ValueError(
                f"Строка {line_number}: ожидалось {columns} чисел"
            )

        row = []

        for part in parts:
            try:
                row.append(int(part))
            except ValueError:
                raise ValueError(
                    f"Строка {line_number}: найдено нецелое значение"
                )

        matrix.append(row)

    return matrix


def selected_sum(matrix):
    total = 0

    for row in matrix:
        for number in row:
            if number % 2 != 0:
                total += number

    return total


def export_csv(matrix, path):
    with open(path, "w", encoding="utf-8", newline="") as file:
        writer = csv.writer(file)

        for row in matrix:
            writer.writerow(row)