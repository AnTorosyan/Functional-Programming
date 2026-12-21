
from typing import TypeVar, Generic
from dataclasses import dataclass
from user import User

T = TypeVar("T")
E = TypeVar("E")

@dataclass(frozen=True)
class Success(Generic[T]):
    value: T

@dataclass(frozen=True)
class Failure(Generic[E]):
    error: E

Result = Success[T] | Failure[E]

def load_users() -> Result[list[User], str]:
    users = [
        User("Анна", 19, "anna@mail.com"),
        User("Иван", 21, "ivan@mail.com"),
        User("Мария", 20, "maria@mail.com")
    ]

    if not users:
        return Failure("Список пользователей пуст")

    return Success(users)
