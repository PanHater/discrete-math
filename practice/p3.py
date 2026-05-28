"""Практика 3. НОД по алгоритму Евклида и НОК."""


def gcd(a, b):
    a, b = abs(a), abs(b)
    while b:
        a, b = b, a % b
    return a


def lcm(a, b):
    if a == 0 or b == 0:
        return 0
    return abs(a * b) // gcd(a, b)


if __name__ == "__main__":
    pairs = [(84, 30), (221, 65), (1001, 143), (2024, 376)]
    for a, b in pairs:
        print(f"НОД({a}, {b}) = {gcd(a, b)}")
        print(f"НОК({a}, {b}) = {lcm(a, b)}")
        print()
