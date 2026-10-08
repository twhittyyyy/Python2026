n = int(input("Сколько чисел будет: "))
number = int(input("Введите число: "))
total = number
positive = 0
maximum = number
if number > 0:
    positive += 1
for i in range(1, n):
    number = int(input("Введите число: "))
    total += number
    if number > 0:
        positive += 1
    if number > maximum:
        maximum = number
print("Сумма:", total)
print("Положительных чисел:", positive)
print("Максимум:", maximum)