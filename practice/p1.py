"""Практика 1. Проверка свойств бинарных отношений."""


def vertices_from_relation(relation):
    return sorted({value for pair in relation for value in pair})


def relation_matrix(vertices, relation):
    index = {value: position for position, value in enumerate(vertices)}
    matrix = [[0 for _ in vertices] for _ in vertices]
    for left, right in relation:
        matrix[index[left]][index[right]] = 1
    return matrix


def is_reflexive(vertices, relation):
    relation = set(relation)
    return all((value, value) in relation for value in vertices)


def is_antireflexive(vertices, relation):
    relation = set(relation)
    return all((value, value) not in relation for value in vertices)


def is_symmetric(relation):
    relation = set(relation)
    return all((right, left) in relation for left, right in relation)


def is_antisymmetric(relation):
    relation = set(relation)
    return all(left == right or (right, left) not in relation for left, right in relation)


def is_transitive(relation):
    relation = set(relation)
    return all((left, fourth) in relation for left, right in relation for third, fourth in relation if right == third)


def is_linear(vertices, relation):
    relation = set(relation)
    for i, left in enumerate(vertices):
        for right in vertices[i + 1:]:
            if (left, right) not in relation and (right, left) not in relation:
                return False
    return True


def print_matrix(vertices, matrix):
    print("   ", *[f"{v:>3}" for v in vertices])
    for vertex, row in zip(vertices, matrix):
        print(f"{vertex:>3}", *[f"{value:>3}" for value in row])


if __name__ == "__main__":
    relation = {(1, 1), (2, 2), (3, 3), (4, 4), (1, 2), (2, 3), (1, 3), (3, 4)}
    vertices = [1, 2, 3, 4]
    matrix = relation_matrix(vertices, relation)

    print("Матрица отношения:")
    print_matrix(vertices, matrix)
    print("Рефлексивность:", is_reflexive(vertices, relation))
    print("Антирефлексивность:", is_antireflexive(vertices, relation))
    print("Симметричность:", is_symmetric(relation))
    print("Антисимметричность:", is_antisymmetric(relation))
    print("Транзитивность:", is_transitive(relation))
    print("Линейность:", is_linear(vertices, relation))
