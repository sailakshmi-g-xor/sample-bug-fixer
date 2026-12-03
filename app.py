from calculator import divide, average
from database import get_user


def calculate():
    print(divide(10, 2))


def get_customer():
    return get_user(1)


if __name__ == "__main__":
    calculate()
