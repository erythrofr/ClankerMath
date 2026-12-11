from itertools import combinations
from fractions import Fraction as F
import json


def score(e):
    n = len(e)
    x = [2*i-n+1 for i in range(n)]
    a = sum(e)
    return a*sum(w*(3*z*z+1) for w,z in zip(e,x))-3*sum(w*z for w,z in zip(e,x))**2


def pair_score(e):
    a = sum(e)
    return a*a+12*sum(e[i]*e[j]*(j-i)**2 for i in range(len(e)) for j in range(i+1,len(e)))


def centered(n,k):
    start = (n-k)//2
    return set(range(start,start+k))


def layout(n,k,r,outer=False):
    s = set(range(n))-centered(n,n-k) if outer else centered(n,k)
    return tuple(r if i in s else 1 for i in range(n))


def run():
    counts = dict(patterns=0, pair=0, extrema=0, reflection=0, homogeneous=0, uniform=0)
    for n in range(2,13):
        assert score([1]*n)==n**4
        counts['uniform'] += 1
        for k in range(n+1):
            for r in (2,5,16,128):
                vals=[]
                for s in combinations(range(n),k):
                    e=tuple(r if i in s else 1 for i in range(n))
                    v=score(e)
                    counts['patterns']+=1
                    assert v==pair_score(e)
                    counts['pair']+=1
                    assert v==score(e[::-1])
                    counts['reflection']+=1
                    vals.append(v)
                lo,hi=min(vals),max(vals)
                assert (lo,hi)==(score(layout(n,k,r)),score(layout(n,k,r,True)))
                counts['extrema']+=1
                assert lo<=sum(layout(n,k,r))**2*n*n<=hi
                counts['homogeneous']+=1
    a=12+2*127
    lo=F(score(layout(12,2,128)),12*a)
    hi=F(score(layout(12,2,128,True)),12*a)
    hom=F(a*12**2,12)
    assert hi/lo>10
    print(json.dumps(dict(counts=counts,witness=dict(n=12,k=2,r=128,A=a,center=str(lo),outer=str(hi),homogeneous=str(hom),ratio=str(hi/lo))),sort_keys=True))


if __name__=='__main__':
    run()
