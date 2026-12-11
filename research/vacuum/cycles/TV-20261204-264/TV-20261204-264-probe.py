"""TV264: discrete phase-only two-bin Fourier bound; stdlib."""
import cmath
import itertools
import json
import math
import time

TOL = 1e-10
TAU = 2 * math.pi

def bound(q):
    return 2 / (q * math.sin(math.pi / (2 * q))) ** 2

def coefficients(z):
    n = len(z)
    return [sum(x * cmath.exp(-1j * TAU * k * j / n)
                for j, x in enumerate(z)) / n for k in range(n)]

def design(n, k, l):
    q = n // math.gcd(n, l-k)
    theta = 0 if q % 2 else math.pi / q
    v = [cmath.exp(1j * TAU*k*j/n) +
         cmath.exp(1j * (theta+TAU*l*j/n)) for j in range(n)]
    return [x/abs(x) for x in v]

def main():
    start = time.process_time()
    g1 = g2 = g3 = 0
    worst = 0.0
    for n in range(2, 41):
        for d in range(1, n):
            k = 3 % n
            l = (k+d) % n
            q = n // math.gcd(n, d)
            z = design(n, k, l)
            c = coefficients(z)
            a, b = abs(c[k])**2, abs(c[l])**2
            err = max(max(abs(abs(x)-1) for x in z),
                      abs(sum(abs(x)**2 for x in c)-1),
                      abs(a-b), abs(2*min(a,b)-bound(q)))
            worst = max(worst, err)
            assert err < TOL, (n,d,err)
            g1 += 1
    for q in range(2, 41):
        vals = [0.5*(sum(abs(1+cmath.exp(1j*TAU*(j+h/16)/q))
                        for j in range(q))/q)**2 for h in range(16)]
        assert abs(max(vals)-bound(q)) < TOL, q
        g2 += 1
    alphabet = [cmath.exp(1j*TAU*i/8) for i in range(8)]
    quantized = {}
    for q in range(2, 6):
        w = [cmath.exp(-1j*TAU*j/q) for j in range(q)]
        best = 0.0
        for z in itertools.product(alphabet, repeat=q):
            a = abs(sum(z)/q)**2
            b = abs(sum(x*y for x,y in zip(z,w))/q)**2
            objective = 2*min(a,b)
            assert objective <= bound(q)+TOL, (q,z,objective)
            best = max(best, objective)
            g3 += 1
        quantized[str(q)] = best
    assert abs(quantized["2"]-1) < TOL
    assert abs(bound(2)-1) < TOL
    assert abs(bound(3)-8/9) < TOL
    assert abs(bound(4)-(2+math.sqrt(2))/4) < TOL
    assert 8/math.pi**2 < bound(40) < 0.812
    assert all(bound(q) < 1 for q in range(3,41))
    assert bound(2)-bound(12) > 0.18
    print(json.dumps({"gates": {"G1":g1, "G2":g2, "G3":g3, "G4":"PASS"},
                      "max_witness_error":worst, "quantized_max":quantized,
                      "bounds": {str(q):bound(q) for q in (2,3,4,6,12,40)},
                      "continuous_limit":8/math.pi**2,
                      "cpu_seconds":time.process_time()-start}, indent=2))

if __name__ == "__main__":
    main()
