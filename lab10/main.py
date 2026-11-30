from pathlib import Path
from files_lab import read_matrix, selected_sum, export_csv
from table import row_sums, column_sums


def read_positive_integer():
    while True:
        value = input("Введите положительное целое число: ")

        try:
            number = int(value)
        except ValueError:
            print("Не целое число")
            continue

        if number <= 0:
            print("Число должно быть больше нуля")
        else:
            return number


def main():
    folder = Path(__file__).resolve().parent

    print("Проверка надёжного ввода")
    number = read_positive_integer()
    print("Получено число:", number)

    source = folder / "matrix.txt"
    report = folder / "report.txt"
    csv_file = folder / "matrix.csv"

    try:
        matrix = read_matrix(source)

        sums_rows = row_sums(matrix)
        sums_columns = column_sums(matrix)
        result = selected_sum(matrix)

        report_text = (
            "Суммы строк: " + " ".join(map(str, sums_rows)) + "\n"
            "Суммы столбцов: " + " ".join(map(str, sums_columns)) + "\n"
            "Результат варианта: " + str(result) + "\n"
        )

        with open(report, "w", encoding="utf-8") as file:
            file.write(report_text)

        export_csv(matrix, csv_file)

        print("\nМатрица успешно прочитана")
        print("Отчёт сохранён в report.txt")
        print("Таблица экспортирована в matrix.csv")

    except FileNotFoundError:
        print("Ошибка: входной файл matrix.txt не найден")

    except UnicodeError:
        print("Ошибка: файл имеет неправильную кодировку")

    except ValueError as error:
        print("Ошибка формата:", error)

    except OSError as error:
        print("Ошибка при работе с файлом:", error)


if __name__ == "__main__":
    main()