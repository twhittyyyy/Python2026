order = input("Название заказа: ")
customer = input("Имя заказчика: ")
product1 = input("Первая позиция: ")
count1 = int(input("Количество: "))
price1 = float(input("Цена: "))
product2 = input("Вторая позиция: ")
count2 = int(input("Количество: "))
price2 = float(input("Цена: "))
delivery = float(input("Стоимость доставки: "))
paid = float(input("Внесённая сумма: "))
cost1 = count1 * price1
cost2 = count2 * price2
products = cost1 + cost2
total = products + delivery
count = count1 + count2
change = paid - total
print("Заказ:", order)
print("Заказчик:", customer)
print("Название | Количество | Цена | Стоимость")
print(f"{product1} | {count1} | {price1:.2f} | {cost1:.2f}")
print(f"{product2} | {count2} | {price2:.2f} | {cost2:.2f}")
print(f"Стоимость товаров: {products:.2f} руб.")
print(f"Доставка: {delivery:.2f} руб.")
print(f"Общая сумма: {total:.2f} руб.")
print("Общее количество:", count)
print(f"Сдача: {change:.2f} руб.")