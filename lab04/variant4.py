n = int(input("Сколько чисел будет: "))
count = 0
total = 0
for i in range(n):
    number = int(input("Введите число: "))
    if number % 2 != 0:
        count += 1
        total += number
print("Количество нечётных чисел:", count)
print("Сумма нечётных чисел:", total)