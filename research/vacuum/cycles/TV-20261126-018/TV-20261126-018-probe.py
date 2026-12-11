import json
def moments(diagonal, edges, degree):
    v=[1]+[0]*(len(diagonal)-1)
    out=[v[0]]
    for _ in range(degree):
        v=[d*v[i]+(edges[i-1]*v[i-1] if i else 0)
           +(edges[i]*v[i+1] if i<len(edges) else 0) for i,d in enumerate(diagonal)]
        out.append(v[0])
    return out

from math import prod
checks=0
for r in range(1,9):
    for s in range(3):
        d=[(j+s)%4-2 for j in range(r+2)]
        edges=[(-1)**(j+s)*(1+(j+s)%3) for j in range(r+1)]
        for cut in (False,True):
            e=edges[:]
            if cut:
                e[r-1]=0
            full=moments(d,e,2*r)
            short=moments(d[:r],e[:r-1],2*r)
            assert full[:-1]==short[:-1]
            assert full[-1]-short[-1]==prod(x*x for x in e[:r])
            checks+=1
print(json.dumps({"cases_including_disconnected_controls":checks,"r_min_max":[1,8]}))
