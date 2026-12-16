"""Three simultaneous scales, using the same physical parent window for signed shifts."""
import math
import numpy as np
from check_prime_cross import prime_logs
from check_fold_joint import grid


def modes(data, width=1):
    # Normalized offset on one slice. width is the number of slices per parent.
    x,y = data
    nodes,weights = np.polynomial.legendre.leggauss(12)
    ans = np.zeros(2,complex)
    for i in range(0,len(x)-1,4096):
        g,v = x[i:i+4097],y[i:i+4097]
        r = g[:-1,None]+np.diff(g)[:,None]*(1+nodes)/2
        f = v[:-1,None]+np.diff(v)[:,None]*(1+nodes)/2
        z = f*weights*np.diff(g)[:,None]/2
        ans += [z.sum(),(z*np.exp(-2j*np.pi*r/width)).sum()]
    return ans


def power(z):
    return abs(z[0])**2+2*abs(z[1])**2


def flank(f,t,d,step):
    m = 2*math.cosh(d/2)
    return ((f[t-2*step]+(m+1)*f[t-step])/2, ((m+1)*f[t]+f[t+step])/2)


def check(d,last):
    limit = math.ceil(math.exp((8*last+16)*d))
    logs = prime_logs(limit)
    gain = (2+2*math.cosh(d/2))*(2+2*math.cosh(d))
    cache = {}
    def piece(j):
        if j not in cache:
            cache[j] = modes(grid(logs,j,d,d),8)
        return cache[j]
    print('n left right cross coarse four_avg bound_floor side_bound')
    ratios = []
    for n in range(1,last+1):
        shift = {s:sum(piece(8*n+s+j)*np.array([1,np.exp(-2j*np.pi*j/8)])
                       for j in range(8))/8 for s in range(-6,7)}
        blocks = {s:sum(shift[s+j] for j in range(4))/4 for s in range(-6,4)}
        middle = {s:sum(flank(blocks,s,d,1)) for s in (-4,-2,0,2)}
        a,b = flank(middle,0,2*d,2)
        coarse = modes(grid(logs,n,8*d,4*d))
        np.testing.assert_allclose(a+b,coarse,atol=2e-6,rtol=1e-7)
        budget = sum(power(modes(grid(logs,4*n+j,2*d,d))) for j in range(4))/4
        cross = 2*(a[0]*b[0].conjugate()+2*a[1]*b[1].conjugate()).real
        np.testing.assert_allclose(power(a)+power(b)+cross,power(coarse),atol=2e-5)
        floor = 3*(gain*max(abs(z).max() for z in blocks.values()))**2
        side = 2*(power(a)+power(b))
        assert power(coarse) <= side+2e-5
        ratios.append(side/budget)
        print(n,*(f'{v:.7f}' for v in (power(a),power(b),cross,power(coarse),budget,floor,side)))
    print('maximum side bound / fine average',max(ratios))


if __name__ == '__main__':
    check(1/(2*math.pi),10)
