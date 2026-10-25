text = input("Введите целые числа через пробел: ")
numbers = []
for part in text.split():
    numbers.append(int(part))
new_numbers = []
for number in numbers:
    if number not in new_numbers:
        new_numbers.append(number)
print("Исходный список:", numbers)
print("Без повторов:", new_numbers)