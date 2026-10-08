total = int(input("Количество деталей: "))
capacity = int(input("Количество деталей в контейнере: "))
full = total // capacity
rest = total % capacity
containers = (total + capacity - 1) // capacity
print("Полных контейнеров:", full)
print("Остаток деталей:", rest)
print("Всего контейнеров:", containers)