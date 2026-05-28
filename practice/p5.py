"""Практика 5. Решение линейного диофантова уравнения."""


def extended_gcd(a, b):
    old_r, r = abs(a), abs(b)
    old_s, s = 1, 0
    old_t, t = 0, 1
    while r:
        q = old_r // r
        old_r, r = r, old_r - q * r
        old_s, s = s, old_s - q * s
        old_t, t = t, old_t - q * t
    x = old_s if a >= 0 else -old_s
    y = old_t if b >= 0 else -old_t
    return old_r, x, y


def solve_diophantine(a, b, c):
    divisor, x, y = extended_gcd(a, b)
    if c % divisor != 0:
        return None
    scale = c // divisor
    x0 = x * scale
    y0 = y * scale
    step_x = b // divisor
    step_y = a // divisor
    return x0, y0, step_x, step_y


def format_solution(a, b, c):
    solution = solve_diophantine(a, b, c)
    if solution is None:
        return f"{a}x + {b}y = {c}: решений нет"
    x0, y0, step_x, step_y = solution
    return f"{a}x + {b}y = {c}: x = {x0} + {step_x}k, y = {y0} - {step_y}k, k ∈ Z"


if __name__ == "__main__":
    equations = [(35, 22, 1), (48, 18, 6), (21, 14, 9)]
    for equation in equations:
        print(format_solution(*equation))
