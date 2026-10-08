surname = input("Фамилия: ")
name = input("Имя: ")
group = input("Группа: ")
city = input("Город: ")
age = int(input("Возраст: "))
subject = input("Любимый предмет: ")
hours = float(input("Часы подготовки в неделю: "))
if age < 1 or age > 120:
    print("Неправильный возраст")
elif hours < 0:
    print("Часы не могут быть отрицательными")
else:
    new_age = age + 4
    month = hours * 4
    day = hours / 7
print("Карточка студента")
print("Имя:", name, surname)
print("Группа:", group)
print("Город:", city)
print("Возраст через 4 года:", new_age)
print("Любимый предмет:", subject)
print(f"Подготовка за 4 недели: {month:.2f} ч.")
print(f"Подготовка в день: {day:.2f} ч.")