# Фрагмент А
first = "2"
second = "3"
print("Фрагмент А")
print("Тип first до:", type(first))
print("Тип second до:", type(second))
first = int(first)
second = int(second)
print("Тип first после:", type(first))
print("Тип second после:", type(second))
print("Сумма:", first + second)

# Фрагмент Б
age = input("Введите возраст: ")
print("Фрагмент Б")
print("Тип age до:", type(age))
age = int(age)
print("Тип age после:", type(age))
print("Возраст через год:", age + 1)

# Фрагмент В
a = 4
b = 7
c = 10
average = (a + b + c) / 3
print("Фрагмент В")
print("Среднее:", average)