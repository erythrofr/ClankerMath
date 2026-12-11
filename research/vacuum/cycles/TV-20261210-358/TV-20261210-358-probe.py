from itertools import combinations, combinations_with_replacement
from math import lcm, gcd, prod
import json, time

def robust_range(moduli, q):
    if not 0 <= q < len(moduli) or min(moduli) < 2:
        raise ValueError("invalid moduli or fault budget")
    return min(lcm(*s) for s in combinations(moduli, len(moduli)-q))

def one_erasure(moduli):
    n=len(moduli)
    if n<2 or min(moduli)<2:
        raise ValueError("need at least two moduli >=2")
    a=[1]*(n+1); b=[1]*(n+1)
    for i,m in enumerate(moduli):
        a[i+1]=lcm(a[i],m)
    for i in range(n-1,-1,-1):
        b[i]=lcm(b[i+1],moduli[i])
    return min(lcm(a[i],b[i+1]) for i in range(n))

def scan(moduli,q):
    return next(d for d in range(1,prod(moduli)+1)
                if sum(d%m!=0 for m in moduli)<=q)

def main():
    start=time.process_time()
    tuples=cases=g1=g2=g3=coprime_checks=product_over=full_over=0
    for n in (2,3,4):
        for m in combinations_with_replacement(range(2,8),n):
            tuples+=1
            pairwise=all(gcd(a,b)==1 for a,b in combinations(m,2))
            for q in range(n):
                cases+=1
                r=robust_range(m,q)
                g1+=r==scan(m,q)
                p=prod(m[:n-q])
                g3+=p>=r
                product_over+=p>r
                if pairwise:
                    assert p==r
                    coprime_checks+=1
                if q==1:
                    full_over+=lcm(*m)>r
                    ok=one_erasure(m)==r
                    collide=False
                    for s in combinations(m,n-1):
                        words={tuple(x%v for v in s) for x in range(r)}
                        ok=ok and len(words)==r
                        collide=collide or tuple(r%v for v in s) in words
                    g2+=ok and collide
    witnesses={
        "4,6,9":[robust_range((4,6,9),q) for q in range(3)],
        "2,3,5":[robust_range((2,3,5),q) for q in range(3)],
        "2,2,2":one_erasure((2,2,2)),
    }
    gates={"G1":g1==cases,"G2":g2==tuples,
           "G3":g3==cases and product_over>0 and full_over>0,
           "G4":witnesses=={"4,6,9":[36,12,4],"2,3,5":[30,6,2],"2,2,2":2}
           and prod((4,6))==24}
    print(json.dumps(dict(tuples=tuples,cases=cases,g1=g1,g2=g2,g3=g3,
        coprime_checks=coprime_checks,product_over=product_over,
        full_over=full_over,witnesses=witnesses,gates=gates,
        cpu_seconds=time.process_time()-start),sort_keys=True))
    assert all(gates.values())
if __name__=="__main__":
    main()
