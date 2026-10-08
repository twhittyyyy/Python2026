first_room = input("Первая аудитория: ")
second_room = input("Вторая аудитория: ")

print("До обмена:")
print("Первая аудитория:", first_room)
print("Вторая аудитория:", second_room)

temp = first_room
first_room = second_room
second_room = temp

print("После обмена:")
print("Первая аудитория:", first_room)
print("Вторая аудитория:", second_room)