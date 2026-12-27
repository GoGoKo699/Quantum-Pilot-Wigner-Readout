"""Independent finite checks for parity readout under shared uniform fading."""

from fractions import Fraction as Q
from math import comb, factorial, fsum, isqrt, sqrt


def check(condition, *case):
    if not condition:
        raise AssertionError(case)


def binomial(n, k, p):
    return comb(n, k) * p**k * (1 - p)**(n - k)


def term(y, cap, cutoff):
    """Return the coefficient and degree multiplying one pilot statistic."""
    j = y if y % 2 else y - 1
    if not 1 <= j <= cutoff:
        return 0, 0
    degree = min(j, cap)
    return (-2 * (j + degree + 1) if y == j else 2 * (j + 1)), degree


def fock(n, k, cutoff, ordinary=False):
    # Total survivors are uniform. Split that total by sampling without replacement.
    mean = Q(0)
    for total in range(n + k + 1):
        denom = (n + k + 1) * comb(n + k, total)
        for y in range(max(0, total - k), min(n, total) + 1):
            z = total - y
            prob = Q(comb(n, y) * comb(k, z), denom)
            c, d = term(y, k, cutoff)
            pilot = Q(z, k)**d if ordinary else Q(comb(z, d), comb(k, d))
            mean += prob * (1 + c * pilot)
    return mean


def poisson_moment(k, d, power):
    """Coefficients in eta by Newton interpolation on the observed count."""
    values = [(Q(factorial(d) * comb(z, d), k**d))**power
              for z in range(d * power + 1)]
    coefficients = []
    while values:
        r = len(coefficients)
        # E[binom(Z,r)] = (k eta)^r / r! for Z Poisson.
        coefficients.append(values[0] * Q(k**r, factorial(r)))
        values = [b - a for a, b in zip(values, values[1:])]
    return coefficients


def check_estimators():
    cutoff = 8
    for k in range(10):
        for n in range(30):
            target = (-1)**n if n <= cutoff else 1
            check(fock(n, k, cutoff) == target, 'Fock', n, k)

    # The raw power of the survival fraction is biased for d > 1.
    bad = fock(3, 3, cutoff, ordinary=True)
    check(bad == Q(-59, 45) and bad != -1, 'raw power', bad)
    print('Fock: 300 exact means. Raw power rejected at n=k=3, mean', bad)

    for k in (0, 1, 2, 4, 7, 9, 15, 25, 49, 100):
        cap = isqrt(k)
        moments = {}
        for d in range(cap + 1):
            first = poisson_moment(k, d, 1)
            second = poisson_moment(k, d, 2)
            check(first == [0] * d + [1], 'first moment', k, d)
            check(all(v == 0 for v in second[:d]) and min(second) >= 0
                  and sum(second) <= 3, 'second moment', k, d)
            moments[d] = first
        for n in range(30):
            mean = Q(1)
            for y in range(n + 1):
                c, d = term(y, cap, cutoff)
                for r, a in enumerate(moments[d]):
                    # Integrate eta^r times the binomial count probability.
                    mean += c * a * Q(comb(n, y), (n + r + 1) * comb(n + r, y + r))
            check(mean == ((-1)**n if n <= cutoff else 1), 'coherent', n, k)
    print('Coherent: 300 exact means. First and second pilot moments passed.')


def mixture(lo, hi):
    return [sum(Q(comb(j, n), 2**j) for j in range(max(n, lo), hi + 1))
            / (hi - lo + 1) for n in range(hi + 1)]


def pair(m):
    eps = Q(1, 256 * m)
    h = mixture(1, 32*m)
    b = mixture(m, 2*m) + [Q(0)] * (30*m)
    null = [8*eps * (p + q) for p, q in zip(h, b)]
    alt = [p - 4*eps * (-1)**n * b[n] for n, p in enumerate(null)]
    for rare, parity in ((null, 0), (alt, -4*eps)):
        full = [p + (1 - 16*eps)/2 if n < 2 else p for n, p in enumerate(rare)]
        check(min(full) >= 0 and sum(full) == 1, 'normalization', m)
        check(sum(n*p for n, p in enumerate(full)) <= 1, 'energy', m)
        check(sum((-1)**n * p for n, p in enumerate(full)) == parity, 'parity', m)
        if parity == 0:
            # Expand sum_n (-1)^n p_n L_n(x) in the basis x^j/j!.
            for j in range(len(full)):
                coeff = sum((-1)**(n+j) * comb(n, j) * full[n]
                            for n in range(j, len(full)))
                check(coeff >= 0, 'Wigner polynomial', m, j)
    return eps, null, alt


def thin(p, y, eta):
    return sum(p[n] * binomial(n, y, eta) for n in range(y, len(p)))


def quantiles(a, b):
    """Joint masses from intersecting two partitions of the unit interval."""
    i = j = 0
    a, b = a.copy(), b.copy()
    while i < len(a) and j < len(b):
        mass = min(a[i], b[j])
        yield i, j, mass
        a[i] -= mass
        b[j] -= mass
        i += a[i] == 0
        j += b[j] == 0


def check_transport(grid, rows):
    # Fix one signal count and condition each law on this count in the grid model.
    a, b = [[p / sum(row) for p in row] for row in rows]
    joint = list(quantiles(a, b))
    for side, target in enumerate((a, b)):
        marginal = [sum(t[2] for t in joint if t[side] == j) for j in range(len(grid))]
        check(marginal == target, 'quantile marginal', side)
    for k in (0, 1, 4, 16):
        no_loss = fsum(float(p) * sqrt(float((grid[i] * grid[j])**k))
                       for i, j, p in joint)
        lost = fsum(sqrt(float(x*y)) * float(1 - eta**k)
                    for eta, x, y in zip(grid, a, b))
        outputs = [[sum(p * binomial(k, z, eta) for p, eta in zip(row, grid))
                    for z in range(k + 1)] for row in (a, b)]
        affinity = fsum(sqrt(float(x*y)) for x, y in zip(*outputs))
        check(0 <= lost + no_loss <= affinity + 1e-12, 'overlap', k)
        if k == 0:
            check(abs(no_loss - 1) <= 1e-12, 'vacuum')
        else:
            check(lost + 1 > affinity + 1e-12, 'missing no-loss attenuation', k)


def check_pairs():
    grid = [Q(i, 8) for i in range(4, 9)]
    for m in (2, 3, 5):
        eps, null, alt = pair(m)
        for y in range(2*m + 1):
            rows = [[thin(law, y, eta) for eta in grid] for law in (null, alt)]
            for eta, a, b in zip(grid, *rows):
                direct = sum(binomial(j, y, Q(1, 2)) * eta**j
                             for j in range(max(m, y), 2*m + 1)) / (m + 1)
                check(a - b == 4*eps * (-1)**y * direct, 'thinning', m, y, eta)
                check(eps/(8*m) <= min(a, b) <= max(a, b) <= 50*eps/m,
                      'density bounds', m, y, eta)
            check_transport(grid, rows)
    print('Source pairs: energy, parity, Wigner positivity and thinning passed.')
    print('Transport: 92 finite overlap comparisons passed. Missing attenuation rejected.')


if __name__ == '__main__':
    check_estimators()
    check_pairs()
