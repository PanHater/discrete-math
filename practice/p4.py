"""Практика 4. Разложение чисел в цепные дроби."""

from math import isqrt


def continued_fraction_rational(numerator, denominator):
    if denominator == 0:
        raise ZeroDivisionError("Знаменатель не должен быть равен нулю")
    result = []
    a, b = numerator, denominator
    while b:
        q = a // b
        result.append(q)
        a, b = b, a - q * b
    return result


def continued_fraction_sqrt(number):
    root = isqrt(number)
    if root * root == number:
        return [root], []

    m = 0
    d = 1
    a = root
    period = []

    while True:
        m = d * a - m
        d = (number - m * m) // d
        a = (root + m) // d
        period.append(a)
        if a == 2 * root:
            break

    return [root], period


def format_continued_fraction(head, period=None):
    if period:
        return f"[{head[0]}; ({', '.join(map(str, period))})]"
    return "[" + "; ".join(map(str, head)) + "]"


if __name__ == "__main__":
    for numerator, denominator in [(415, 93), (355, 113), (144, 89)]:
        print(f"{numerator}/{denominator} = {continued_fraction_rational(numerator, denominator)}")

    for number in [2, 19, 61]:
        head, period = continued_fraction_sqrt(number)
        print(f"sqrt({number}) = {format_continued_fraction(head, period)}")
