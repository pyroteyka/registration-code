import pytest
from registration.registration import add_user, initialize_users, register


def test_add_new_user():
    users = initialize_users()
    result = add_user(users, "new_user", "new_password")
    assert result == "Новый пользователь new_user успешно добавлен."
    assert "new_user" in users
    assert users["new_user"] == "new_password"


def test_add_existing_user():
    users = initialize_users()
    result = add_user(users, "user1", "password1")
    assert result == "Пользователь с таким логином уже существует."
    assert users["user1"] == "password1"


def test_register_new_user():
    users = {}
    result = register(users, "alex", "1234")
    assert result == "Регистрация прошла успешно."
    assert "alex" in users
    assert users["alex"] == "1234"

def test_register_existing_user():
    users = {"alex": "1234"}
    result = register(users, "alex", "abcd")
    assert result == "Пользователь с таким логином уже существует."
    assert users["alex"] == "1234"  # пароль не изменился