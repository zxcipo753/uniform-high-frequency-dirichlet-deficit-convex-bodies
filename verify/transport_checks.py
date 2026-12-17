"""Unit frequency in a growing ball/cube. Only the Gram budget uses exact bounds."""

from fractions import Fraction
from math import comb, factorial, pi, sqrt


def obstacle_rate(radius, cutoff):
    previous = -1j
    current = -1 - 1j / radius
    rate = 1.0
    for degree in range(1, cutoff + 1):
        rate += (2 * degree + 1) * (1 / abs(current)) ** 2
        previous, current = current, (2 * degree + 1) * current / radius - previous
    return rate / pi


def triangular(order):
    return Fraction(2, (2 * order + 1) * (2 * order + 2))


def uniform(order):
    return Fraction(1, 2 * order + 1)


def cube_moment(order):
    total = 0
    for first in range(order + 1):
        for second in range(order - first + 1):
            third = order - first - second
            pairs = triangular(second) * (1 + int(third == 0))
            pairs += 4 * uniform(second) * uniform(third)
            total += comb(order, first) * comb(order - first, second) * triangular(first) * pairs
    return total / 6


def ball_moment(order):
    return Fraction(4 ** order, order + 1)


def arctan_sum(inverse, count):
    return sum(Fraction((-1) ** index, (2 * index + 1) * inverse ** (2 * index + 1))
               for index in range(count))


def gram_budget(moment, size_squared, turns_squared, pi_exponent):
    pi_lower = 16 * arctan_sum(5, 12) - 4 * arctan_sum(239, 13)
    pi_upper = 16 * arctan_sum(5, 13) - 4 * arctan_sum(239, 12)
    result = Fraction(0)
    for lower, upper in [(Fraction(0), Fraction(1, 2)), (Fraction(1, 2), Fraction(1))]:
        mass = upper ** 3 - lower ** 3
        integral = Fraction(0)
        for order in range(25):
            exponent = 2 * order + 3
            endpoint = pi_lower if order % 2 else pi_upper
            power = (-4 * size_squared * endpoint ** 2) ** order
            integral += (6 * power * moment(order) * (upper ** exponent - lower ** exponent)
                         / (exponent * factorial(2 * order + 2)))
        squared = turns_squared * pi_upper ** pi_exponent * mass * integral
        assert squared > 0
        numerator = int(10 ** 6 * sqrt(squared)) + 1
        bound = Fraction(numerator, 10 ** 6)
        assert bound ** 2 >= squared
        result += bound
    assert result < 1
    return float(result)


if __name__ == '__main__':
    print('radius   clockwise Dirichlet turns per radius   Weyl derivative')
    for radius in [0.1, 1, pi, 5, 10, 30]:
        measured = obstacle_rate(radius, 65)
        assert abs(measured - obstacle_rate(radius, 80)) < 1.e-10
        print(f'{radius:7.4f}  {measured:16.8f}                  {2 * radius ** 2 / (3 * pi):14.8f}')
    print('Upper bounds on integrated operator norm in turns at first eigenvalue:')
    print('ball', gram_budget(ball_moment, 1, Fraction(4, 81), 4))
    print('cube', gram_budget(cube_moment, 3, Fraction(3, 4), 2))
