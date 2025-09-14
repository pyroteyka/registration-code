# user_management.py

def initialize_users():
    """Возвращает заранее определенный словарь пользователей."""
    return {
        "user1": "password1",
        "user2": "password2",
        "user3": "password3",
        "user4": "password4",
        "user5": "password5",
    }

def initialize_users() -> dict:
    """
    Инициализация словаря пользователей.
    :return: словарь с начальными пользователями
    """
    return {
        "user1": "password1",
        "user2": "password2"
    }


def add_user(users: dict, username: str, password: str) -> str:
    """
    Добавление пользователя в словарь.

    :param users: словарь с существующими пользователями
    :param username: имя пользователя
    :param password: пароль
    :return: сообщение о результате
    """
    if username in users:
        return "Пользователь с таким логином уже существует."
    users[username] = password
    return f"Новый пользователь {username} успешно добавлен."

def add_user(users, username, password):
    """Добавляет нового пользователя, если его еще нет в словаре.
    Возвращает обновленный словарь пользователей."""
    # Задача: если пользователь уже существует, то вернуть сообщение - "Пользователь с таким логином уже существует."
    # Задача: если пользователя в словаре нет, то добавить в словарь новую запись, ключ - имя пользователя, значение - пароль.
    return f"Новый пользователь {username} успешно добавлен."

def display_users(users):
    """Выводит список всех пользователей и их пароли."""
    print("В системе уже зарегистрированы следующие пользователи с их паролями:")
    for username, password in users.items():
        print(f"Логин: {username}, Пароль: {password}")

def main():
    users = initialize_users()
    display_users(users)

    print("\nВы можете добавить нового пользователя.")
    username = input("Введите логин нового пользователя: ")
    password = input("Введите пароль нового пользователя: ")
    result = add_user(users, username, password)
    print(result)

    print("\nСписок всех пользователей после добавления нового:")
    display_users(users)

def register(users: dict, username: str, password: str):
    """
    Регистрирует пользователя.

    :param users: словарь с существующими пользователями
    :param username: имя пользователя
    :param password: пароль
    :return: сообщение об успехе или ошибке
    """
    if username in users:
        return "Пользователь с таким логином уже существует."
    users[username] = password
    return "Регистрация прошла успешно."

if __name__ == "__main__":
    main()
