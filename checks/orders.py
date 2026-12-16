"""Finite checks of the order counts, loss constructions and Pell examples."""
from math import gcd, lcm, prod
from functools import lru_cache

if not __debug__:
    raise RuntimeError("Run without -O so assertions are checked.")

@lru_cache(None)
def factors(n):
    assert n > 0
    ans = {}
    q = 2
    while q*q <= n:
        while n % q == 0:
            n //= q
            ans[q] = ans.get(q, 0)+1
        q += 1
    if n > 1:
        ans[n] = 1
    return ans

def phi(n):
    for q in factors(n):
        n = n//q*(q-1)
    return n

def order(x, p):
    r = p-1
    for q in factors(r):
        while r % q == 0 and pow(x, r//q, p) == 1:
            r //= q
    return r

def test():
    # Every r|v in the subtraction after the field inequality.
    pairs = 0
    for v in range(2,451):
        divisors = [d for d in range(1,v+1) if v%d == 0]
        for r in divisors:
            a = v//r
            assert sum(phi(d) for d in divisors if d//gcd(d,a)==r) == a*phi(r)
            pairs += 1
    # The exponent of the unit group and small-order class count.
    counts = 0
    for v in range(2,241):
        orders = []
        for x in range(v):
            if gcd(x,v) == 1:
                j = 1
                while pow(x,j,v)!=1:
                    j+=1
                orders.append(j)
        exponent = lcm(*orders)
        tau = prod(a+1 for a in factors(exponent).values())
        for b in range(1,v+1):
            assert sum(j<=b for j in orders)*exponent <= b*tau*phi(v)
            counts += 1
    # Every possible removed factor in small partial-loss examples.
    partial = 0
    for j in (1,2,3,6):
        for v in (3,5,7,11,13,17,19,23):
            if v <= j or v*j>40: continue
            base=2**j
            primes = {p:a for p,a in factors(base**v-1).items() if order(base,p)==v}
            for p in primes:
                d = order(2,p)//v
                assert order(2,p)==v*d and j%d==0 and gcd(j,p)==1 and p%v==1
            for mask in range(1<<len(primes)):
                Q = prod(p for i,p in enumerate(primes) if mask>>i & 1)
                assert gcd(Q,j)==1
                full = prod(p**a for p,a in primes.items())
                remaining = prod(p**a for p,a in primes.items() if (v*Q)%p)
                assert remaining*Q <= full
                partial += 1
    # Canonical obstruction at 4|v, including the example in the text.
    for v in range(4,81,4):
        Q = prod(p for p in factors(2**(v//2)-1) if order(2,p)==v//2)
        assert gcd(Q,v)==1 and Q%2==1
        if v==12: assert Q==1
        if v==20: assert Q==11
    z,y=45,13
    for _ in range(10):
        assert z*z-12*y*y==-3
        x=(z-1)//2
        assert x%4==2 and x*x+x+1==3*y*y
        while True:
            z,y=7*z+24*y,2*z+7*y
            if (z%8,y%8)==(5,5): break
    print(pairs,'order sums,',counts,'residue counts,',partial,'blocking subsets, 20 canonical products, 10 Pell examples')

if __name__=='__main__':
    test()
