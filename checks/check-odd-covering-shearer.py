"""Rational certificates excluding two prime supports and all larger ones."""

from fractions import Fraction
from functools import cache
from math import comb, prod


def bernstein_certificate(primes, excluded_moduli):
    """Exclude one residue modulo q to remove the congruence modulo a*q."""
    index = {prime: i for i, prime in enumerate(primes)}
    row_mass = [Fraction(0) for _ in primes]
    saved_mass = {}
    assert len(set(excluded_moduli)) == len(excluded_moduli)
    for a, q in excluded_moduli:
        assert a != q and a in index and q in index
        row_mass[index[q]] += Fraction(1, q)
        support = (1 << index[a]) | (1 << index[q])
        saved_mass[support] = saved_mass.get(support, 0) + Fraction(1, a * q)

    pure_power_mass = [Fraction(1, p - 1) for p in primes]
    remaining = [
        1 - pure - excluded
        for pure, excluded in zip(pure_power_mass, row_mass)
    ]
    assert min(remaining) > 0

    full = (1 << len(primes)) - 1
    weights = [Fraction(0)] * (full + 1)
    for mask in range(1, full + 1):
        if mask.bit_count() < 2:
            continue
        indices = [i for i in range(len(primes)) if mask & (1 << i)]
        weights[mask] = (
            prod(pure_power_mass[i] for i in indices) - saved_mass.get(mask, 0)
        ) / prod(remaining[i] for i in indices)
        assert weights[mask] >= 0

    @cache
    def power_coefficients(mask):
        if not mask:
            return (Fraction(1),)
        first = mask & -mask
        others = mask ^ first
        coefficients = list(power_coefficients(others))
        degree = mask.bit_count() // 2
        coefficients.extend([Fraction(0)] * (degree + 1 - len(coefficients)))
        subset = others
        while subset:
            for k, value in enumerate(power_coefficients(others ^ subset), start=1):
                coefficients[k] -= weights[first | subset] * value
            subset = (subset - 1) & others
        return tuple(coefficients)

    coefficients = power_coefficients(full)
    degree = len(coefficients) - 1
    return tuple(
        sum(
            Fraction(comb(j, k), comb(degree, k)) * coefficients[k]
            for k in range(j + 1)
        )
        for j in range(degree + 1)
    )


def main():
    cases = (
        ((3, 5, 11, 13, 17, 19, 23, 29, 31), ((5, 19),),
         Fraction(4629689107689763, 989529126513683175)),
        ((3, 5, 7, 19, 23, 29, 31, 37, 41), (),
         Fraction(155579637732889, 39880582689730035)),
    )
    for primes, extra, expected in cases:
        excluded_moduli = tuple((3, p) for p in primes[2:]) + extra
        coefficients = bernstein_certificate(primes, excluded_moduli)
        smallest = min(coefficients)
        if smallest != expected or smallest <= 0:
            raise AssertionError(f"Unexpected coefficients for {primes}: {coefficients}")
        print(f"{primes}: minimum Bernstein coefficient {smallest} ({float(smallest):.10f})")

    rank_eight_gap = Fraction(1, 1_002_375)
    smallest_eight = (3, 5, 7, 11, 13, 17, 19, 23)
    large_prime_limit = prod(Fraction(p, p - 1) for p in smallest_eight) / rank_eight_gap
    largest_allowed = 1 + large_prime_limit.numerator // large_prime_limit.denominator
    assert largest_allowed == 3_063_715
    print(f"Rank-nine largest-prime bound from the rank-eight density gap: {largest_allowed}")


if __name__ == "__main__":
    main()
