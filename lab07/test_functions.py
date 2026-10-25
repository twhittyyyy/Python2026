from functions import (
    sum_digits,
    average,
    normalize_text,
    select_numbers,
    is_palindrome
)

assert sum_digits(0) == 0
assert sum_digits(507) == 12
assert sum_digits(-507) == 12

assert average([]) is None
assert average([2, 4, 6]) == 4
assert abs(average([1, 2]) - 1.5) < 1e-9

assert normalize_text("  ПРИВЕТ   Мир  ") == "привет мир"
assert normalize_text("   ") == ""

numbers = [-5, 0, 2, 5]
old_numbers = numbers.copy()

assert select_numbers(numbers, 2) == [2, 5]
assert select_numbers([], 2) == []
assert select_numbers([1, 2, 3], 2) == [2, 3]
assert select_numbers([2, 2, 3], 2) == [2, 2, 3]
assert select_numbers(numbers, 6) == []
assert numbers == old_numbers

assert is_palindrome("А роза упала на лапу Азора") is True
assert is_palindrome("топот") is True
assert is_palindrome("Python") is False
assert is_palindrome("   ") is False
assert is_palindrome("А!") is False

print("Все проверки пройдены")