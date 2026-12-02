"""Exact coverage bounds for odd distinct moduli dividing 45*M, gcd(45,M)=1."""

from collections import Counter
from fractions import Fraction
from functools import cache
from itertools import product


BASE_DIVISORS = (3, 5, 9, 15, 45)


def residual_profiles():
    """Counts of uncovered residues in each nonempty class modulo d | 45."""
    profiles = set()
    for a9, a15, a45 in product(range(9), range(15), range(45)):
        residual = [
            x
            for x in range(45)
            if x % 3 and x % 5 and x % 9 != a9 and x % 15 != a15 and x != a45
        ]
        shapes = tuple(
            tuple(sorted(Counter(x % d for x in residual).values(), reverse=True))
            for d in BASE_DIVISORS
        )
        profiles.add((len(residual), shapes))
    return profiles


def subsets(mask):
    subset = mask
    while subset:
        yield subset
        subset = (subset - 1) & mask
    yield 0


def coverage_bound(rates, *, mixed_overlap=True):
    """Upper bound on covered mass after eliminating the initial classes."""
    full = (1 << len(rates)) - 1
    product_rates = [Fraction(1)]
    surviving = [Fraction(1)]
    for rate in rates:
        product_rates += [value * rate for value in product_rates]
        surviving += [value * (1 - rate) for value in surviving]
    mixed_supports = [
        (mask, product_rates[mask])
        for mask in range(full + 1)
        if mask.bit_count() >= 2
    ]
    mixed_mass = sum(weight for _, weight in mixed_supports)

    @cache
    def single_support_bound(sizes, mask):
        if not sizes or not mask:
            return Fraction(0)
        if len(sizes) == 1:
            return sizes[0] * (1 - surviving[mask])
        return max(
            sizes[0] * (1 - surviving[here])
            + single_support_bound(sizes[1:], mask ^ here)
            for here in subsets(mask)
        )

    @cache
    def mixed_bound(top, second, top_mask):
        # A mixed-support cylinder is either in the largest row or in a
        # smaller row. Only the former needs its overlap accounted for here.
        return sum(
            weight * max(second, top * surviving[top_mask & ~support])
            for support, weight in mixed_supports
        )

    @cache
    def divisor_bound(sizes):
        top = sizes[0]
        second = sizes[1] if len(sizes) > 1 else 0
        if not mixed_overlap or top == second:
            return single_support_bound(sizes, full) + top * mixed_mass
        return max(
            top * (1 - surviving[here])
            + single_support_bound(sizes[1:], full ^ here)
            + mixed_bound(top, second, here)
            for here in subsets(full)
        )

    return mixed_mass + max(
        sum(divisor_bound(sizes) for sizes in shapes) / size
        for size, shapes in residual_profiles()
    )


def main():
    profiles = residual_profiles()
    previous_ratio = min(
        Fraction(size, size + sum(sizes[0] for sizes in shapes))
        for size, shapes in profiles
    )
    assert len(profiles) == 17
    assert min(size for size, _ in profiles) == 16
    assert previous_ratio == Fraction(17, 42)
    print(f"Profiles: {len(profiles)}; previous density ratio: {previous_ratio}")

    smallest_six = (7, 11, 13, 17, 19, 23)
    squarefree = tuple(Fraction(1, p - 1) for p in smallest_six)
    expected = {
        37: Fraction(32520421, 32313600),
        41: Fraction(251882221, 252046080),
    }
    for last in (37, 41, 67, 71):
        rates = (*squarefree, Fraction(1, last - 2))
        single_bound = coverage_bound(rates, mixed_overlap=False)
        full_bound = coverage_bound(rates)
        print(f"q={last}: single {single_bound}; full {full_bound} ({float(full_bound):.8f})")
        assert full_bound <= single_bound
        if last in expected:
            assert full_bound == expected[last]
    assert expected[41] < 1


if __name__ == "__main__":
    main()
