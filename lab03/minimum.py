a = int(input("Первое число: "))
b = int(input("Второе число: "))
c = int(input("Третье число: "))

if a <= b and a <= c:
    result = a
elif b <= a and b <= c:
    result = b
else:
    result = c

print("Минимальное число:", result)