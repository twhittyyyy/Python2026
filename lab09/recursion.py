def factorial_recursive(number):
    if number == 0:
        return 1

    return number * factorial_recursive(number - 1)


def factorial_iterative(number):
    result = 1

    for i in range(1, number + 1):
        result *= i

    return result


def trace_factorial(number):
    print("Вызовы:")

    for i in range(number, -1, -1):
        print(f"factorial({i})")

    print("Возвраты:")

    result = 1
    print("factorial(0) =", result)

    for i in range(1, number + 1):
        result *= i
        print(f"factorial({i}) =", result)


for number in range(21):
    assert factorial_recursive(number) == factorial_iterative(number)

assert factorial_recursive(0) == 1
assert factorial_recursive(5) == 120

print("Сравнение рекурсивного и итеративного способов:")
for number in range(21):
    print(
        number,
        factorial_recursive(number),
        factorial_iterative(number)
    )

print("\nТрассировка factorial(3):")
trace_factorial(3)

print("\nВсе проверки пройдены")