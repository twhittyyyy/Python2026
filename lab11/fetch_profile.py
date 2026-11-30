import json
import socket
from pathlib import Path
from urllib.error import HTTPError, URLError
from urllib.parse import quote
from urllib.request import Request, urlopen


def fetch_profile(login):
    if not login.strip():
        raise ValueError("Логин не должен быть пустым")

    url = "https://api.github.com/users/" + quote(login.strip(), safe="")

    request = Request(url, headers={
        "Accept": "application/vnd.github+json",
        "User-Agent": "python-course-lab11",
    })

    with urlopen(request, timeout=10) as response:
        data = json.loads(response.read().decode("utf-8"))

    if not isinstance(data, dict) or not isinstance(data.get("login"), str):
        raise ValueError("Ответ не похож на профиль пользователя")

    return data


def load_local_profile(path):
    with open(path, "r", encoding="utf-8") as file:
        data = json.load(file)

    if not isinstance(data, dict) or not isinstance(data.get("login"), str):
        raise ValueError("Неправильный формат локального профиля")

    return data


def show_profile(data):
    print("\nИнформация о профиле")
    print("Логин:", data["login"])
    print("ID:", data.get("id"))
    print("Имя:", data.get("name") or "Не указано")
    print("Ссылка:", data.get("html_url", "Не указана"))


def main():
    folder = Path(__file__).resolve().parent
    local_file = folder / "profile_sample.json"
    output = folder / "profile.json"

    print("Выберите источник профиля:")
    print("1. Получить из GitHub")
    print("2. Прочитать локальный пример")

    choice = input("Ваш выбор: ")

    try:
        if choice == "1":
            login = input("Введите логин GitHub: ")
            data = fetch_profile(login)

        elif choice == "2":
            data = load_local_profile(local_file)

        else:
            print("Неизвестный пункт меню")
            return

        show_profile(data)

        with open(output, "w", encoding="utf-8") as file:
            json.dump(data, file, ensure_ascii=False, indent=2)

        print("\nПрофиль сохранён в profile.json")

    except HTTPError as error:
        print(f"Сервер вернул HTTP {error.code}")

    except (URLError, TimeoutError, socket.timeout):
        print("Не удалось получить ответ по сети")

    except (json.JSONDecodeError, ValueError, UnicodeError) as error:
        print("Ошибка данных:", error)

    except OSError as error:
        print("Ошибка доступа:", error)


if __name__ == "__main__":
    main()