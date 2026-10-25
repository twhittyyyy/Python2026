text = input("Введите текст: ")
count = 0
for word in text.split():
    word = word.strip(".,!?;:").lower()

    if word and word.startswith("к"):
        print(word)
        count += 1
if count == 0:
    print("Нет совпадений")
print("Количество:", count)