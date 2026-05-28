"""Практики 7 и 8. Слойный граф Кэли и граф Грюнберга-Кегеля для циклической группы."""

from itertools import combinations
from math import gcd


def element_order(group_order, element):
    if element == 0:
        return 1
    return group_order // gcd(group_order, element)


def layered_cayley_data(group_order):
    layers = {}
    for element in range(group_order):
        order = element_order(group_order, element)
        layers.setdefault(order, []).append(element)
    cycle_edges = [(element, (element + 1) % group_order) for element in range(group_order)]
    return dict(sorted(layers.items())), cycle_edges


def prime_factors(number):
    factors = set()
    divisor = 2
    while divisor * divisor <= number:
        while number % divisor == 0:
            factors.add(divisor)
            number //= divisor
        divisor += 1
    if number > 1:
        factors.add(number)
    return sorted(factors)


def gruenberg_kegel_edges(group_order):
    primes = prime_factors(group_order)
    edges = []
    element_orders = {element_order(group_order, element) for element in range(group_order)}
    for left, right in combinations(primes, 2):
        if left * right in element_orders:
            edges.append((left, right))
    return primes, edges


if __name__ == "__main__":
    n = 30
    layers, cayley_edges = layered_cayley_data(n)
    primes, prime_edges = gruenberg_kegel_edges(n)

    print(f"Слои группы C{n}:")
    for order, elements in layers.items():
        print(f"Порядок {order}: {elements}")
    print("Рёбра цикла Кэли:", cayley_edges)
    print("Вершины графа Грюнберга-Кегеля:", primes)
    print("Рёбра графа Грюнберга-Кегеля:", prime_edges)
