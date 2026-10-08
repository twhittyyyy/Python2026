subject1 = input("Первый предмет: ")
count1 = int(input("Количество занятий: "))
time1 = int(input("Продолжительность занятия (мин): "))
subject2 = input("Второй предмет: ")
count2 = int(input("Количество занятий: "))
time2 = int(input("Продолжительность занятия (мин): "))
available = float(input("Доступное время на неделю (ч): "))
if count1 < 0 or count2 < 0:
    print("Количество занятий не может быть отрицательным")
elif time1 <= 0 or time2 <= 0:
    print("Продолжительность должна быть положительной")
else:
    result1 = count1 * time1
    result2 = count2 * time2
    total = result1 + result2
    hours = total / 60
    free = available - hours
    month = hours * 4

print("Учебная нагрузка")
print(f"{subject1}: {result1} мин.")
print(f"{subject2}: {result2} мин.")
print("Общая нагрузка:", total, "мин.")
print(f"Общая нагрузка: {hours:.2f} ч.")
print(f"Свободное время: {free:.2f} ч.")
print(f"Нагрузка за 4 недели: {month:.2f} ч.")
