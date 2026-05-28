"""Практика 9. Минимизация булевых функций."""

from itertools import product


def bits(number, width):
    return format(number, f"0{width}b")


def combine_terms(first, second):
    differences = 0
    result = []
    for a, b in zip(first, second):
        if a == b:
            result.append(a)
        else:
            differences += 1
            result.append("-")
    return "".join(result) if differences == 1 else None


def implicant_covers(implicant, minterm):
    binary = bits(minterm, len(implicant))
    return all(a == "-" or a == b for a, b in zip(implicant, binary))


def prime_implicants(minterms, variable_count):
    groups = {}
    for minterm in minterms:
        binary = bits(minterm, variable_count)
        groups.setdefault(binary.count("1"), set()).add(binary)

    primes = set()
    while groups:
        next_groups = {}
        used = set()
        keys = sorted(groups)
        for left_key, right_key in zip(keys, keys[1:]):
            if right_key - left_key != 1:
                continue
            for left in groups[left_key]:
                for right in groups[right_key]:
                    combined = combine_terms(left, right)
                    if combined:
                        used.add(left)
                        used.add(right)
                        next_groups.setdefault(combined.count("1"), set()).add(combined)
        for group in groups.values():
            primes.update(term for term in group if term not in used)
        groups = next_groups
    return sorted(primes)


def minimize(minterms, variable_count):
    minterms = sorted(set(minterms))
    primes = prime_implicants(minterms, variable_count)
    uncovered = set(minterms)
    selected = []

    while uncovered:
        best = max(primes, key=lambda item: sum(implicant_covers(item, m) for m in uncovered))
        selected.append(best)
        uncovered = {m for m in uncovered if not implicant_covers(best, m)}
        primes.remove(best)
    return selected


def implicant_to_expression(implicant, names):
    parts = []
    for bit, name in zip(implicant, names):
        if bit == "1":
            parts.append(name)
        elif bit == "0":
            parts.append(f"¬{name}")
    return "1" if not parts else "".join(parts)


def truth_table(minterms, variable_count):
    minterms = set(minterms)
    rows = []
    for values in product([0, 1], repeat=variable_count):
        number = int("".join(map(str, values)), 2)
        rows.append((values, int(number in minterms)))
    return rows


def print_karnaugh_map_3(minterms):
    minterms = set(minterms)
    columns = ["00", "01", "11", "10"]
    print("Карта Карно для трёх переменных:")
    print("x1 / x2x3 |", " ".join(columns))
    for row in ["0", "1"]:
        values = []
        for column in columns:
            number = int(row + column, 2)
            values.append(str(int(number in minterms)))
        print(f"    {row}     |", "  ".join(values))


if __name__ == "__main__":
    variable_names = ["x1", "x2", "x3"]
    minterms = [1, 3, 5, 7]
    print_karnaugh_map_3(minterms)
    selected = minimize(minterms, len(variable_names))
    expression = " ∨ ".join(implicant_to_expression(item, variable_names) for item in selected)
    print("Минимизированная ДНФ:", expression)
