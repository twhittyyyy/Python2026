def sum_digits(number):
    number = abs(number)
    total = 0

    while number > 0:
        total += number % 10
        number //= 10

    return total


def average(numbers):
    if len(numbers) == 0:
        return None

    return sum(numbers) / len(numbers)


def normalize_text(text):
    return " ".join(text.lower().split())


def select_numbers(numbers, threshold):
    selected = []

    for number in numbers:
        if number >= threshold:
            selected.append(number)

    return selected


def is_palindrome(text):
    text = normalize_text(text).replace(" ", "")

    if text == "":
        return False

    return text == text[::-1]