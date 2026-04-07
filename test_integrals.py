import math
import numpy as np


def double_factorial(n):
    if n <= 0:
        return 1
    result = 1
    while n > 1:
        result *= n
        n -= 2
    return result


def hermite_coeff(i, j, t, PA, PB, q, memo=None):
    if memo is None:
        memo = {}
    if t < 0 or t > i + j:
        return 0.0
    key = (i, j, t)
    if key in memo:
        return memo[key]
    if i == 0 and j == 0:
        result = 1.0 if t == 0 else 0.0
    elif i > 0:
        result = (
            PA * hermite_coeff(i - 1, j, t, PA, PB, q, memo)
            + (t + 1) * hermite_coeff(i - 1, j, t + 1, PA, PB, q, memo)
            + (1.0 / (2.0 * q)) * hermite_coeff(i - 1, j, t - 1, PA, PB, q, memo)
        )
    else:
        result = (
            PB * hermite_coeff(i, j - 1, t, PA, PB, q, memo)
            + (t + 1) * hermite_coeff(i, j - 1, t + 1, PA, PB, q, memo)
            + (1.0 / (2.0 * q)) * hermite_coeff(i, j - 1, t - 1, PA, PB, q, memo)
        )
    memo[key] = result
    return result


def overlap_1d(l1, l2, Ax, Bx, alpha, beta):
    q = alpha + beta
    Px = (alpha * Ax + beta * Bx) / q
    PA = Px - Ax
    PB = Px - Bx
    prefactor = math.exp(-alpha * beta * (Ax - Bx) ** 2 / q) * math.sqrt(math.pi / q)
    total = 0.0
    for t in range(l1 + l2 + 1):
        if t % 2 == 1:
            continue
        coeff = hermite_coeff(l1, l2, t, PA, PB, q)
        moment = double_factorial(t - 1) / ((2 ** t) * (q ** (t // 2))) if t > 0 else 1.0
        total += coeff * moment
    return prefactor * total


def kinetic_1d(l1, l2, Ax, Bx, alpha, beta):
    def overlap_term(a, b):
        return overlap_1d(a, b, Ax, Bx, alpha, beta)

    term = 0.0
    if l1 > 0 and l2 > 0:
        term += l1 * l2 * overlap_term(l1 - 1, l2 - 1)
    if l1 > 0:
        term -= 2 * beta * l1 * overlap_term(l1 - 1, l2 + 1)
        term += 2 * beta * Bx * l1 * overlap_term(l1 - 1, l2)
    if l2 > 0:
        term -= 2 * alpha * l2 * overlap_term(l1 + 1, l2 - 1)
        term += 2 * alpha * Ax * l2 * overlap_term(l1, l2 - 1)
    term += 4 * alpha * beta * overlap_term(l1 + 1, l2 + 1)
    term -= 4 * alpha * beta * Bx * overlap_term(l1 + 1, l2)
    term -= 4 * alpha * beta * Ax * overlap_term(l1, l2 + 1)
    term += 4 * alpha * beta * Ax * Bx * overlap_term(l1, l2)
    return 0.5 * term


def numeric_overlap(l1, l2, Ax, Bx, alpha, beta):
    def chi(l, x, A, a):
        return x ** l * math.exp(-a * (x - A) ** 2)

    xs = np.linspace(-20, 20, 400001)
    y = [chi(l1, x, Ax, alpha) * chi(l2, x, Bx, beta) for x in xs]
    return np.trapz(y, xs)


def numeric_kinetic(l1, l2, Ax, Bx, alpha, beta):
    def chi(l, x, A, a):
        return x ** l * math.exp(-a * (x - A) ** 2)

    def d2chi(l, x, A, a):
        if l == 0:
            return (4 * a * a * (x - A) ** 2 - 2 * a) * math.exp(-a * (x - A) ** 2)
        if l == 1:
            return (x * (4 * a * a * (x - A) ** 2 - 2 * a) - 4 * a * (x - A)) * math.exp(-a * (x - A) ** 2)
        raise ValueError('l>1')

    xs = np.linspace(-20, 20, 400001)
    y = [chi(l1, x, Ax, alpha) * (-0.5 * d2chi(l2, x, Bx, beta)) for x in xs]
    return np.trapz(y, xs)


for params in [
    (0, 0, 0.0, 0.5, 0.6, 0.7),
    (0, 1, 0.3, -0.2, 0.5, 0.8),
    (1, 0, -0.5, 0.4, 0.6, 0.9),
    (1, 1, 0.1, 0.2, 0.7, 0.9),
]:
    l1, l2, Ax, Bx, alpha, beta = params
    s_form = overlap_1d(l1, l2, Ax, Bx, alpha, beta)
    s_num = numeric_overlap(l1, l2, Ax, Bx, alpha, beta)
    print('Overlap', params, s_form, s_num, abs(s_form - s_num))
    t_form = kinetic_1d(l1, l2, Ax, Bx, alpha, beta)
    t_num = numeric_kinetic(l1, l2, Ax, Bx, alpha, beta)
    print('Kinetic', params, t_form, t_num, abs(t_form - t_num))
