text = input("Введите текст: ")
text = text.lower().replace(" ", "")
if text == "":
    print("Нет текста")
elif text == text[::-1]:
    print("Палиндром")
else:
    print("Не палиндром")