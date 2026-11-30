from table import row_sums, column_sums, diagonal_pattern, transform


matrix = [[1, 2, 3], [4, 5, 6]]

assert row_sums(matrix) == [6, 15]
assert column_sums(matrix) == [5, 7, 9]

single = [[7]]
assert row_sums(single) == [7]
assert column_sums(single) == [7]
assert diagonal_pattern(1) == [[0]]

one_column = [[1], [-1], [0]]
assert row_sums(one_column) == [1, -1, 0]
assert column_sums(one_column) == [0]

assert row_sums([]) == []
assert column_sums([]) == []
assert transform([]) == []

assert diagonal_pattern(3) == [
    [0, 1, 1],
    [2, 0, 1],
    [2, 2, 0]
]

control = [[-2, 0, 3], [4, -5, 6]]
original = [row.copy() for row in control]

result = transform(control)

assert result == [[-2, 0, 0], [4, 0, 6]]
assert control == original

result[0][0] = 100
assert control == original

print("Все проверки пройдены")