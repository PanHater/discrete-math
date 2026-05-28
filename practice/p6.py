"""Практика 6. Нахождение последних цифр степени."""


def last_digits(base, exponent, digits):
    if digits <= 0:
        raise ValueError("Количество цифр должно быть положительным")
    modulus = 10 ** digits
    value = pow(base, exponent, modulus)
    return str(value).zfill(digits)


def fast_power_mod(base, exponent, modulus):
    result = 1 % modulus
    current = base % modulus
    while exponent:
        if exponent & 1:
            result = (result * current) % modulus
        current = (current * current) % modulus
        exponent >>= 1
    return result


if __name__ == "__main__":
    cases = [(7, 128, 5), (123, 456, 6), (2, 10_000, 12), (891, 200_000, 5)]
    for base, exponent, digits in cases:
        print(f"Последние {digits} цифр числа {base}^{exponent}: {last_digits(base, exponent, digits)}")
