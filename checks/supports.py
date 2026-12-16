"""Calculate the two or four products in Corollary 3 by trial division.

For modest reduced orders, with Python 3.10 or later. All arithmetic is
exact. The theorem makes no claim about how early the minimum is attained
by these particular progressions. Use --verify for internal consistency tests.
"""
from argparse import ArgumentParser
from fractions import Fraction
from functools import lru_cache
from itertools import combinations
from math import gcd, prod
from orders import factors, order


@lru_cache(None)
def cyclotomic(n, base):
    """Phi_n(base), or its norm for a Gaussian base stored as a pair."""
    if isinstance(base, int):
        value = base**n - 1
    else:
        a, b = base
        x, y = 1, 0
        for _ in range(n):
            x, y = x*a - y*b, x*b + y*a
        value = (x-1)**2 + y*y
    divisor = prod(cyclotomic(d, base) for d in range(1, n) if n % d == 0)
    quotient, rem = divmod(value, divisor)
    assert rem == 0
    return quotient


def integers(v):
    """The integers before excluding primes over 2v, in the paper's order."""
    w = v // gcd(v, 2)
    if v % 4 == 0:
        r = w // (w & -w)
        return (cyclotomic(w, 2), cyclotomic(r, 2**(w//(2*r))))
    return (cyclotomic(w, 2), cyclotomic(2*w, 2),
            cyclotomic(v, (1, 1)), cyclotomic(v, (-1, 1)))


def supports(v, simple_above=None):
    """An integer threshold B means count only exponent-one primes p > B."""
    return [prod(p for p, a in factors(m).items()
                 if (2*v) % p and
                 (simple_above is None or (p > simple_above and a == 1)))
            for m in integers(v)]


def density(v, products):
    return (1 - prod(Fraction(q-1, q) for q in products)) / v


def verify(limit=40):
    values = valuations = twists = periods = 0
    for v in range(3, limit+1):
        w = v // gcd(v, 2)
        for i, m in enumerate(integers(v)):
            values += 1
            for p, e in factors(m).items():
                if (2*v) % p == 0:
                    continue
                r = order(2, p)
                if i == 0:
                    assert r == w
                elif v % 4 == 0:
                    assert w % r == 0 and (w//r) & (w//r-1) == 0 and r < w
                elif i == 1:
                    assert r == 2*w
                else:
                    assert r == 4*w
                    root = pow(2, w, p)
                    assert (root**2 + 1) % p == 0
                    real = 1 if i == 2 else -1
                    signs = [order((real+s*root) % p, p) for s in (-1, 1)]
                    assert signs.count(v) == 1
                assert pow(2, r, p**e) == 1 and pow(2, r, p**(e+1)) != 1
                valuations += 1
        for cutoff in (None, 0, v):
            products = supports(v, cutoff)
            assert all(gcd(a, b) == 1 for a, b in combinations(products, 2))
            period = prod(products)
            if period < 20000:
                caught = sum(any(k % q == 0 for q in products)
                             for k in range(1, period+1))
                assert density(v, products) == Fraction(caught, v*period)
                periods += 1
        # The residue-group assertion in (7.1). Fix a generator of C_v.
        for m in range(1, v+1, 2):
            if v % m == 0:
                for a in range(1, v):
                    if gcd(a, v) == 1:
                        assert any(gcd(a + j*(v//m), v) == 1
                                   for j in range(m) if gcd(j, m) == 1)
                        twists += 1
    print(values, 'integers,', valuations, 'prime valuations,',
          periods, 'periods,', twists, 'odd-twist tests')


if __name__ == '__main__':
    parser = ArgumentParser(description=__doc__)
    parser.add_argument('v', type=int, nargs='?', help='reduced order, e.g. 20')
    parser.add_argument('--simple-above', type=int, metavar='B',
                        help='restrict to simple ideals over primes p > B')
    parser.add_argument('--verify', action='store_true')
    args = parser.parse_args()
    if args.verify:
        verify()
    if args.v is not None:
        if args.v < 3:
            parser.error('v must be at least 3')
        products = supports(args.v, args.simple_above)
        print('Products in the order of Corollary 3:', *products)
        print('First member of the periodic union:', args.v*min(products))
        print('Density of the periodic union:', density(args.v, products))
    elif not args.verify:
        parser.error('supply v or --verify')
