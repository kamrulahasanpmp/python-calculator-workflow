"""A small command-line calculator."""

import sys


def add(a: float, b: float) -> float:
    return a + b


def subtract(a: float, b: float) -> float:
    return a - b


def multiply(a: float, b: float) -> float:
    return a * b


def divide(a: float, b: float) -> float:
    if b == 0:
        raise ValueError("Cannot divide by zero")
    return a / b


def power(a: float, b: float) -> float:
    try:
        result = a ** b
    except ZeroDivisionError:
        raise ValueError("Cannot raise zero to a negative power") from None
    except OverflowError:
        raise ValueError("Result is too large") from None
    if isinstance(result, complex):
        raise ValueError("Result is not a real number")
    return result


def modulo(a: float, b: float) -> float:
    if b == 0:
        raise ValueError("Cannot divide by zero")
    return a % b


OPERATIONS = {
    "add": add,
    "subtract": subtract,
    "multiply": multiply,
    "divide": divide,
    "power": power,
    "modulo": modulo,
}


def main(argv: list[str]) -> int:
    if len(argv) != 3 or argv[0] not in OPERATIONS:
        print(f"Usage: python calculator.py [{'|'.join(OPERATIONS)}] A B")
        return 1
    try:
        result = OPERATIONS[argv[0]](float(argv[1]), float(argv[2]))
    except ValueError as error:
        print(f"Error: {error}")
        return 1
    print(result)
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
