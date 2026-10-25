from functions import sum_digits, average, normalize_text, select_numbers


def main():
    number = int(input("Введите целое число: "))
    print("Сумма цифр:", sum_digits(number))

    text = input("Введите целые числа через пробел: ")
    numbers = []

    for part in text.split():
        numbers.append(int(part))

    result = average(numbers)

    if result is None:
        print("Среднее: Нет данных")
    else:
        print(f"Среднее: {result:.2f}")

    text = input("Введите текст: ")
    print("Нормализованный текст:", normalize_text(text))

    threshold = int(input("Введите порог: "))
    selected = select_numbers(numbers, threshold)
    print("Выбранные числа:", selected)

    print("Проверка палиндрома:", is_palindrome(text))


if __name__ == "__main__":
    from functions import is_palindrome
    main()