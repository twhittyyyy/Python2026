text = input("Введите текст: ")
text = text.lower().replace(" ", "")
if text == "":
    print("Нет текста")
else:
    palindrome = True
    for i in range(len(text) // 2):
        if text[i] != text[len(text) - 1 - i]:
            palindrome = False
            break
    if palindrome:
        print("Палиндром")
    else:
        print("Не палиндром")