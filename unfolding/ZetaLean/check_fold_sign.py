"""Compare distinct-prime and folded Fourier signs on the SAME residual."""
import math
import numpy as np
from check_prime_cross import cell_cross, prime_logs


def folded(grid, values, order):
    nodes, weights = np.polynomial.legendre.leggauss(order)
    total = 0.
    energy = 0.
    a = np.zeros(2,complex)
    b = np.zeros(2,complex)
    for i in range(0,len(grid)-1,4096):
        g = grid[i:i+4097]
        v = values[i:i+4097]
        w = np.diff(g)[:,None]*weights/2
        r = g[:-1,None]+np.diff(g)[:,None]*(1+nodes)/2
        f = v[:-1,None]+np.diff(v)[:,None]*(1+nodes)/2
        p = 1/(1+np.exp(-4*np.pi*(r-.5)))
        total += np.sum(2*p*(1-p)*w*f*f)
        energy += np.sum(w*f*f)
        for k in (0,1):
            z = w*f if k == 0 else w*f*np.exp(-2j*np.pi*r)
            a[k] += (p*z).sum()
            b[k] += ((1-p)*z).sum()
    cross = 2*(a*b.conj()).real*np.array([1,2])
    assert 0 <= total <= energy/2+1e-8
    assert np.dot([1,2],abs(a+b)**2) <= energy+1e-8
    return np.array([*cross,total,energy])


if __name__ == '__main__':
    d = 1/(2*math.pi)
    logs = prime_logs(math.ceil(math.exp(46*2*d)))
    rows = []
    for n in range(1,45):
        data = []
        result = cell_cross(logs,n,2*d,d,direct=n<=16,
                            observe=lambda g,v: data.append((g,v)))
        z = folded(*data[0],20)
        np.testing.assert_allclose(z,folded(*data[0],32),atol=1e-8,rtol=1e-8)
        np.testing.assert_allclose(z[-1],16*result[-1],atol=1e-6,rtol=1e-7)
        rows.append([result[-2],*z[:-1]])
    a = np.array(rows)
    print('cell prime_cross folded_0 folded_pair folded_all')
    for n in (6,7,16,25,28,36,44):
        print(n,*(f'{v:.7f}' for v in a[n-1]))
    print('negative, positive counts per column')
    print((a < -1e-8).sum(0),(a > 1e-8).sum(0))
    print('prime dominance with positive low cross',
          np.flatnonzero((a[:,0]<-1e-8)&(a[:,1]+a[:,2]>1e-8))+1)
