"""Практика 2. Диаграмма Хассе для делителей числа и операции над отношениями."""


def divisors(number):
    return [candidate for candidate in range(1, number + 1) if number % candidate == 0]


def divisibility_relation(values):
    return {(a, b) for a in values for b in values if b % a == 0}


def hasse_edges(values):
    relation = divisibility_relation(values)
    edges = set()
    for a, b in relation:
        if a == b:
            continue
        has_middle = any(a != c != b and (a, c) in relation and (c, b) in relation for c in values)
        if not has_middle:
            edges.add((a, b))
    return sorted(edges)


def relation_union(first, second):
    return set(first) | set(second)


def relation_intersection(first, second):
    return set(first) & set(second)


def relation_composition(first, second):
    first = set(first)
    second = set(second)
    return {(a, d) for a, b in first for c, d in second if b == c}


def relation_matrix(values, relation):
    index = {value: position for position, value in enumerate(values)}
    matrix = [[0 for _ in values] for _ in values]
    for left, right in relation:
        matrix[index[left]][index[right]] = 1
    return matrix


def print_relation(name, relation):
    print(name, sorted(relation))


if __name__ == "__main__":
    number = 36
    values = divisors(number)
    print("Делители числа", number, ":", values)
    print("Рёбра диаграммы Хассе:", hasse_edges(values))

    first = {(1, 1), (1, 2), (2, 3), (3, 4)}
    second = {(1, 3), (2, 2), (3, 1), (4, 4)}
    print_relation("Объединение:", relation_union(first, second))
    print_relation("Пересечение:", relation_intersection(first, second))
    print_relation("Композиция first ∘ second:", relation_composition(first, second))
