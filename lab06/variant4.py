text = input("Введите целые числа через пробел: ")
numbers = []
for part in text.split():
    numbers.append(int(part))
odd_numbers = []
for number in numbers:
    if number % 2 != 0:
        odd_numbers.append(number)
sorted_numbers = sorted(odd_numbers)
print("Нечётные числа:", odd_numbers)
print("Количество:", len(odd_numbers))
print("Сумма:", sum(odd_numbers))
print("Отсортированный список:", sorted_numbers)