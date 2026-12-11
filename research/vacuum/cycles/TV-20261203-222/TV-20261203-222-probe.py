import itertools as it
import json
from fractions import Fraction as F
from time import process_time


def cross(a, b):
    return a[0]*b[1]-a[1]*b[0]


def count(poly, u, v, q):
    # poly CCW in integer coordinates scaled by q; phase (u,v)/q.
    edges = [(x, y, b[0]-x, b[1]-y)
             for (x,y), b in zip(poly, poly[1:]+poly[:1])]
    xs, ys = zip(*poly)
    n, boundary = 0, False
    for i in range((min(xs)-u)//q, (max(xs)-u)//q+1):
        for j in range((min(ys)-v)//q, (max(ys)-v)//q+1):
            X,Y = i*q+u,j*q+v
            signs = [dx*(Y-y)-dy*(X-x) for x,y,dx,dy in edges]
            if min(signs)>0:
                n += 1
            elif min(signs)==0:
                boundary = True
    return n, boundary


def run():
    start = process_time()
    q = 11
    points = [p for p in it.product(range(-2,3), repeat=2) if p!=(0,0)]
    g1=g2=panels=0
    for a,b in it.combinations(points,2):
        d = cross(a,b)
        if d==0:
            continue
        if d<0:
            a,b,d = b,a,-d
        tri = [(0,0),a,b]
        para = [(0,0),a,(a[0]+b[0],a[1]+b[1]),b]
        tri,para = [[(q*x,q*y) for x,y in p] for p in (tri,para)]
        tested1=tested2=0
        for u,v in it.product(range(1,q),repeat=2):
            n,h = count(tri,u,v,q)
            m,k = count(tri,q-u,q-v,q)
            if not (h or k):
                assert n+m==d
                g1+=1
                tested1+=1
            n,h = count(para,u,v,q)
            m,k = count(para,q-u,q-v,q)
            if not (h or k):
                assert n==m==d and n+m==2*d
                g2+=1
                tested2+=1
        assert tested1 and tested2
        panels+=1
    p=[(0,0),(q,0),(0,q)]
    counts=[]
    pairs=[]
    for u,v in it.product(range(1,q),repeat=2):
        n,h=count(p,u,v,q)
        m,k=count(p,q-u,q-v,q)
        if not (h or k):
            counts.append(F(n))
            pairs.append(F(n+m,2))
    def variance(xs):
        mean=sum(xs)/len(xs)
        return sum((x-mean)**2 for x in xs)/len(xs)
    variances=[variance(counts),variance([(x+y)/2 for x,y in it.product(counts,repeat=2)]),variance(pairs)]
    assert variances==[F(1,4),F(1,8),F(0)]
    def tetra(u):
        return int(sum(u)<5)+int(sum(5-x for x in u)<5)
    t=[tetra(u) for u in [(1,1,1),(2,2,2)]]
    p=[(0,0),(5,0),(0,5)]
    r=[]
    for u in (1,4):
        n,h=count(p,u,u,10)
        m,k=count(p,10-u,10-u,10)
        assert not(h or k)
        r.append(n+m)
    assert t==r==[1,0]
    print(json.dumps({'G1_triangle_phase_checks':g1,'G2_parallelogram_phase_checks':g2,'panels_each':panels,'G3_unit_triangle_phases':len(counts),'variance_single':str(variances[0]),'variance_independent_pair':str(variances[1]),'variance_reflected_pair':str(variances[2]),'G4_tetra_pair_counts':t,'G4_noninteger_pair_counts':r,'gates':['PASS']*4,'cpu_seconds':process_time()-start},sort_keys=True))

if __name__=='__main__':
    run()
