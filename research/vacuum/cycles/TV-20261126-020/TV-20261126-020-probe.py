import json
from cmath import exp
from math import pi,gcd
worst=0
cells=0
example=[]
for n in range(3,32,2):
    for a in range(n):
        wave=[exp(2j*pi*((a*j*j)%n)/n) for j in range(n)]
        peaks=[]
        for h in range(n):
            mod=abs(sum(wave[(j+h)%n]*wave[j].conjugate() for j in range(n)))/n
            predicted=int((2*a*h)%n==0)
            worst=max(worst,abs(mod-predicted))
            if mod>0.5:
                peaks.append(h)
            cells+=1
        assert len(peaks)==gcd(a,n)
        if (n,a)==(15,3):
            example=peaks
assert worst<1e-10
print(json.dumps({"cells":cells,"max_abs_error":worst,"n15_a3_peaks":example}))
