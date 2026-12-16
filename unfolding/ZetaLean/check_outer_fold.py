"""Outer support sensitivity of the actual projected full-power comparison."""
import math
import numpy as np
from check_full_powers import direct, powers, power
from check_power_pairs import shape, terms


def check(d, last):
    x, w = powers(math.ceil(math.exp((8*last+16)*d)))
    slope = (shape(d)-shape(4*d)/4)/d
    print("n inner_norm outer_norm parent_norm budget centered critical_increase")
    for n in range(1,last+1):
        t = 8*d*n
        lo, hi = np.searchsorted(x,[t-8*d,t+16*d])
        y, v = x[lo:hi], w[lo:hi]
        outer = (y < t-2*d) | (y > t+10*d)
        data = y,v
        a = direct((y[~outer],v[~outer]),4*d,n)
        b = direct((y[outer],v[outer]),4*d,n)
        parent = terms(data,4*d,n)
        fine = sum(terms(data,d,4*n+j) for j in range(4))/4
        margin, diag, shared, cross = fine-parent
        main = slope*(t+4*d)
        np.testing.assert_allclose(power(a+b),parent[0],atol=1e-7)
        np.testing.assert_allclose(cross+main,margin-(diag-main)-shared,atol=1e-7)
        # Positive root of P(a+b+eps*b) = fine[0] for these passing cells.
        linear = 2*np.vdot((a+b)*[1,2],b).real
        assert margin > 0 and power(b)>0
        eps = (math.sqrt(linear**2+4*power(b)*margin)-linear)/(2*power(b))
        changed = y,v*(1+eps*outer)
        for j in range(4):
            np.testing.assert_allclose(direct(changed,d,4*n+j),direct(data,d,4*n+j))
        np.testing.assert_allclose(power(direct(changed,4*d,n)),fine[0],atol=1e-6)
        print(n,*(f"{z:.8f}" for z in
                  (math.sqrt(power(a)),math.sqrt(power(b)),math.sqrt(parent[0]),
                   fine[0],cross+main,eps)))


if __name__ == "__main__":
    check(1/(2*math.pi),10)

