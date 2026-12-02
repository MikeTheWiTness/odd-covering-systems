# Odd Distinct Covering Systems

[中文说明](README.zh.md)

Can finitely many congruence classes cover all integers when their moduli are odd, greater than one, and pairwise distinct? This is the Erdős–Selfridge odd covering problem. The notes here give partial results for systems whose moduli have a least common multiple $N$ with nine distinct prime divisors. The general problem remains open. [Erdős Problem 7](https://www.erdosproblems.com/7)

## Results

| Result | Scope | Proof |
| --- | --- | --- |
| Prime restrictions via Shearer's lemma | If $N$ has exactly nine prime divisors $p_1<\cdots<p_9$, then $(p_1,p_2,p_3)=(3,5,7)$ and $p_4\in\{11,13,17\}$. The exponents are arbitrary. | [Chinese proof](proofs/odd-covering-shearer-proof.md) |
| Nonexistence via weighted residues | No cover has all its moduli dividing $45q_1q_2q_3q_4^{e_4}q_5^{e_5}q_6^{e_6}q_7^{e_7}$, where $7\le q_1<\cdots<q_7$ are primes and $e_4,\ldots,e_7\ge1$. | [Chinese proof](proofs/odd-covering-weighted-proof.md) |
| Earlier nonexistence bound | With $e_4=e_5=e_6=1$ in the preceding family, an independent, simpler estimate excludes $q_7\ge41$. The weighted result covers that entire family. | [Chinese proof](proofs/odd-covering-nine-primes.md) |

The weighted proof bounds coverage of the remaining test distribution by $9715398019/9716112000<1$. The Shearer proof uses two rational certificates for positivity of a degree-four polynomial on $[0,1]$.

## Remaining Case

Prime replacement reduces the nine-prime nonexistence problem to the support $\{3,5,7,11,13,17,19,23,29\}$ with arbitrary exponents. The proofs here leave some exponent choices on that support unresolved. A proof of nonexistence on this support would, together with Schroeder's result for at most eight primes, raise the necessary number of distinct prime divisors of $N$ to ten. [Schroeder's paper and formalization](https://michaelschroeder.ai/research/NinePrimeSupport/companion)

## Reproduce

Run the three arithmetic verifiers from the repository root with Python 3.10 or newer. They use only the standard library.

```sh
python3 checks/check-odd-covering.py
python3 checks/check-odd-covering-weighted.py
python3 checks/check-odd-covering-shearer.py
```

The scripts verify the finite certificates using exact arithmetic. The accompanying notes give the mathematical reductions. The results in this repository are available for independent review.

## References

- Dai, Li, Li, and Yi derive the necessary condition $45\mid N$. [On the moduli of distinct covering systems](https://arxiv.org/abs/2611.15110)
- Schroeder proves that $N$ must have at least nine distinct prime factors and gives a quantitative density bound for systems with at most eight. [Nine Prime Divisors in Odd Distinct Covering Systems](https://doi.org/10.5281/zenodo.22759614)
- Scott and Sokal present the independent-set polynomial form of Shearer's lemma. [The Repulsive Lattice Gas, the Independent-Set Polynomial, and the Lovász Local Lemma](https://arxiv.org/abs/cond-mat/0309352)

MikeTheWiTness initiated the investigation and publishes the notes. OpenAI Codex developed the arguments, proof drafts, and arithmetic checks.
