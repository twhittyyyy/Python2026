from table import row_sums, column_sums, diagonal_pattern, transform


def print_matrix(matrix):
    for row in matrix:
        print(*row)


print("Ввод прямоугольной матрицы")

rows = int(input("Количество строк: "))
columns = int(input("Количество столбцов: "))

matrix = []

for i in range(rows):
    row = [int(part) for part in input("Введите строку: ").split()]

    while len(row) != columns:
        print(f"Нужно ввести ровно {columns} чисел")
        row = [int(part) for part in input("Повторите строку: ").split()]

    matrix.append(row)

print("\nИсходная матрица:")
print_matrix(matrix)

print("\nСуммы строк:", row_sums(matrix))
print("Суммы столбцов:", column_sums(matrix))

new_matrix = transform(matrix)

print("\nМатрица после преобразования:")
print_matrix(new_matrix)

print("\nДиагональный узор")

size = int(input("Введите положительный размер узора: "))

while size < 1:
    print("Размер должен быть положительным")
    size = int(input("Повторите ввод: "))

pattern = diagonal_pattern(size)
print_matrix(pattern)