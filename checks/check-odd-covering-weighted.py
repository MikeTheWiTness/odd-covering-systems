"""Exact certificate for 45*p1*p2*p3*p4^e4*...*p7^e7, with ascending primes."""

from collections import Counter
from fractions import Fraction
from functools import cache
from itertools import combinations, product
from math import gcd, lcm, prod


DIVISORS = (3, 5, 9, 15, 45)
RATE_DENOMINATORS = (6, 10, 12, 15, 17, 21, 27)
ANCHOR = (1 << 0) | (1 << 1)

# Additional test weights for the two residual sets where the standard grid
# gives a bound at least 1. Each vector is in ascending residue order.
EXTRA_WEIGHTS = {
    (1, 2, 4, 7, 8, 11, 16, 17, 19, 22, 26, 29, 31, 34, 37, 44):
        (92, 114, 104, 92, 123, 114, 104, 105, 104, 104, 105, 114, 104, 104, 104, 93),
    (1, 2, 4, 7, 11, 14, 16, 19, 22, 23, 29, 31, 32, 34, 37, 41):
        (104, 114, 92, 92, 114, 105, 104, 104, 104, 123, 114, 104, 105, 104, 104, 93),
}


def residual_sets():
    residues = range(45)
    units = [x for x in residues if gcd(x, 45) == 1]
    raw = {
        tuple(
            x for x in residues
            if x % 3 and x % 5 and x % 9 != a9 and x % 15 != a15 and x != a45
        )
        for a9, a15, a45 in product(range(9), range(15), residues)
    }
    return sorted({
        min(tuple(sorted(u * x % 45 for x in sample)) for u in units)
        for sample in raw
    })


def test_weights(sample):
    starting = [(1,) * len(sample)]
    for divisor in DIVISORS[:-1]:
        sizes = Counter(x % divisor for x in sample)
        scale = lcm(*sizes.values())
        starting.append(tuple(scale // sizes[x % divisor] for x in sample))
    total = lcm(*(sum(weights) for weights in starting))
    starting = [
        tuple(weight * (total // sum(weights)) for weight in weights)
        for weights in starting
    ]
    candidates = set(starting)
    for left, right in combinations(starting, 2):
        for k in range(1, 8):
            candidates.add(tuple(
                k * a + (8 - k) * b for a, b in zip(left, right)
            ))
    if sample in EXTRA_WEIGHTS:
        candidates.add(EXTRA_WEIGHTS[sample])
    return {
        tuple(weight // gcd(*weights) for weight in weights)
        for weights in candidates
    }


def subset_products(factors):
    values = [1]
    for factor in factors:
        values += [value * factor for value in values]
    return values


def subsets(mask):
    subset = mask
    while subset:
        yield subset
        subset = (subset - 1) & mask
    yield 0


def endpoint_bound(anchor_present):
    denominators = subset_products(RATE_DENOMINATORS)
    numerators = subset_products(d - 1 for d in RATE_DENOMINATORS)
    full = len(denominators) - 1
    # This denominator clears every product, including an anchor factor.
    anchor_denom = denominators[ANCHOR]
    scale = prod(RATE_DENOMINATORS) * anchor_denom
    survival = [
        numerator * (scale // denominator)
        for numerator, denominator in zip(numerators, denominators)
    ]
    mixed = [mask for mask in range(full + 1) if mask.bit_count() >= 2]
    mixed_mass = sum(scale // denominators[mask] for mask in mixed)
    choices = [tuple(subsets(mask)) for mask in range(full + 1)]

    d1_bound = mixed_mass - scale // anchor_denom
    if anchor_present:
        d1_bound += scale // anchor_denom
        d1_bound -= sum(
            scale // (anchor_denom * denominators[mask])
            for mask in mixed if not (mask & ANCHOR)
        )

    covered = [scale - value for value in survival]
    if anchor_present:
        for mask in range(full + 1):
            covered[mask] -= (scale - survival[mask & ~ANCHOR]) // anchor_denom

    @cache
    def single_bound(sizes, mask):
        if not sizes or not mask:
            return 0
        if len(sizes) == 1:
            return sizes[0] * covered[mask]
        return max(
            sizes[0] * covered[here] + single_bound(sizes[1:], mask ^ here)
            for here in choices[mask]
        )

    @cache
    def mixed_bound(top, second, assigned):
        return sum(
            max(
                second * (scale // denominators[support]),
                top * numerators[assigned & ~support]
                * (scale // denominators[support | assigned]),
            )
            for support in mixed
        )

    @cache
    def divisor_bound(sizes):
        top = sizes[0]
        second = sizes[1] if len(sizes) > 1 else 0
        if top == second:
            return single_bound(sizes, full) + top * mixed_mass
        return max(
            top * covered[here] + single_bound(sizes[1:], full ^ here)
            + mixed_bound(top, second, here)
            for here in choices[full]
        )

    def evaluate(shapes, total):
        numerator = total * d1_bound + sum(divisor_bound(row) for row in shapes)
        return Fraction(numerator, total * scale)

    return evaluate


def weighted_shapes(sample, weights):
    shapes = []
    for divisor in DIVISORS:
        counts = Counter()
        for x, weight in zip(sample, weights):
            counts[x % divisor] += weight
        shapes.append(tuple(sorted(counts.values(), reverse=True)))
    return shapes


def main():
    samples = residual_sets()
    assert len(samples) == 53
    assert set(EXTRA_WEIGHTS).issubset(samples)
    endpoints = (endpoint_bound(False), endpoint_bound(True))
    worst = Fraction(0)
    for sample in samples:
        bounds = []
        for weights in test_weights(sample):
            shapes = weighted_shapes(sample, weights)
            bounds.append(max(evaluate(shapes, sum(weights)) for evaluate in endpoints))
        worst = max(worst, min(bounds))
    expected = Fraction(9715398019, 9716112000)
    if worst != expected or worst >= 1:
        raise AssertionError(f"Unexpected coverage bound: {worst}")
    print(f"{len(samples)} residual sets up to multiplication by units")
    print(f"Coverage at most {worst} = {float(worst):.12f}")
    print(f"Uncovered weighted mass at least {1 - worst}")


if __name__ == "__main__":
    main()
