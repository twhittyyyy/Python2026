def row_sums(matrix):
    sums = []

    for row in matrix:
        total = 0
        for number in row:
            total += number
        sums.append(total)

    return sums


def column_sums(matrix):
    if len(matrix) == 0:
        return []

    sums = []

    for column in range(len(matrix[0])):
        total = 0

        for row in range(len(matrix)):
            total += matrix[row][column]

        sums.append(total)

    return sums


def diagonal_pattern(size):
    matrix = []

    for row in range(size):
        line = []

        for column in range(size):
            if row == column:
                line.append(0)
            elif row < column:
                line.append(1)
            else:
                line.append(2)

        matrix.append(line)

    return matrix


def transform(matrix):
    new_matrix = []

    for row in matrix:
        new_row = []

        for number in row:
            if number % 2 != 0:
                new_row.append(0)
            else:
                new_row.append(number)

        new_matrix.append(new_row)

    return new_matrix