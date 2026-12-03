def divide(a, b):
    return a / b


def average(numbers):
    if not numbers:
        raise ValueError("average() requires at least one number")
    return sum(numbers) / len(numbers)


def is_even(num):
    return num % 2 == 0
