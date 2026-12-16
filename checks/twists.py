"""Finite checks of cyclotomic twists and binomial transfers."""
from functools import lru_cache
from math import gcd, lcm
from collections import Counter

if not __debug__:
    raise RuntimeError("Run without -O so assertions are checked.")

def units(n):
    return [a for a in range(n) if gcd(a,n)==1]

@lru_cache(None)
def phi(n):
    return len(units(n))

def check(limit=90):
    count=0
    for v in range(1,limit+1):
        for t in range(1,limit+1):
            R=lcm(v,t)
            losses=Counter()
            for z in units(v):
                J=gcd(R,z*(R//v)-R//t)
                L=R//J
                assert J==v//gcd(v,L)
                assert phi(L)*J>=phi(R)
                losses[J]+=1
                count+=1
            assert min(losses)<=2
            for r in range(1,v+1):
                if v%r==0:
                    assert phi(r)*sum(c for j,c in losses.items() if j%r==0)<=phi(v)
    print(count,'twisted branches')
    # Fibres of primitive n-th roots under k-th powers, including wild primes.
    for n in range(2,limit+1):
        for k in range(1,limit+1):
            g=gcd(n,k)
            v=n//g
            assert Counter((z*(k//g))%v for z in units(n))==Counter({u:phi(n)//phi(v) for u in units(v)})
    print((limit-1)*limit,'radical maps')
    # Verify the coefficient divisibility needed at primes dividing k.
    from math import comb
    checks=0
    for k in range(2,limit+1):
        for p in range(2,k+1):
            if k%p or phi(p)!=p-1: continue
            q=1
            while k%(q*p)==0: q*=p
            for g in range(1,k+1):
                if k%g or g%p==0: continue
                assert all(comb(k//g,i)%p==0 for i in range(1,q))
                checks+=1
    print(checks,'wild binomial checks')

if __name__=='__main__':
    check()
