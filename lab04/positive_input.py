number = int(input("Введите положительное число: "))
count = 0
while number <= 0:
    count += 1
    number = int(input("Введите положительное число: "))
print("Квадрат:", number ** 2)
print("Отклонённых попыток:", count)