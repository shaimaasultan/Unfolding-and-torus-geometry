"""Actual weighted budget and stable three-mode mismatch, no zero input."""
import math
import numpy as np
from check_full_powers import direct, powers, power


def measure(data, angle, n):
    d = 1/(4*angle)
    x,w = data
    t = 8*d*n
    lo,hi = np.searchsorted(x,[t-8*d,t+16*d])
    y,v = x[lo:hi],w[lo:hi]
    inside = (y >= t-2*d) & (y <= t+10*d)
    a,b = [direct((y[m],v[m]),4*d,n) for m in (inside,~inside)]
    budget = sum(power(direct(data,d,4*n+j)) for j in range(4))/4
    def errors(u,v):
        r,s = math.sqrt(power(u)), math.sqrt(power(v))
        return np.array([(r-s)**2, r*s*power(u/r+v/s) if r*s else 0.])
    costs = errors(a,b)
    gamma = 1/math.tan(angle/2)
    phase = np.exp(1j*gamma*(gamma+1)/(2*angle))
    np.testing.assert_allclose(costs,errors(phase*a,phase*b),atol=1e-10)
    np.testing.assert_allclose(costs.sum(),power(direct(data,4*d,n)),atol=1e-8)
    def vector(z):
        return np.array([z[0].real, math.sqrt(2)*z[1].real, math.sqrt(2)*z[1].imag])
    u,v = vector(a),vector(b)
    assert u @ v <= 0
    cross = np.cross(u,v)
    prod = np.linalg.norm(u)*np.linalg.norm(v)
    assert prod > 0
    gram = (cross @ cross)/prod
    assert gram-1e-10 <= costs[1] <= 2*gram+1e-10
    return budget,costs,costs[0]+2*gram


if __name__ == "__main__":
    data = powers(math.ceil(math.exp(96/(2*math.pi))))
    print("a n budget radial/B angular/B joint/B sufficient/B")
    for a,last in [(math.pi/2,10),(math.pi/4,4),(math.pi/6,2),(math.pi/8,1)]:
        for n in range(1,last+1):
            budget,costs,bound = measure(data,a,n)
            print(f"{a:.5f}", n, *(f"{x:.9f}" for x in
                  (budget,*tuple(costs/budget),costs.sum()/budget,bound/budget)))

