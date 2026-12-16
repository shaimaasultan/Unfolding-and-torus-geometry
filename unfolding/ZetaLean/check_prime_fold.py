"""Diagnostic only. Compare folded quadrature with the analytic prime coefficients."""
import math
import numpy as np
from check_prime_cross import prime_logs
from check_prime_cycles import spectrum


def measure(logs, d, j, order):
    left = j*d
    u = logs[(logs > left-d) & (logs < left+3*d)]
    v = (u-left)/d
    w = u*np.exp(-u/2)/d
    grid = np.unique(np.clip(np.r_[0., 1., *(v+s for s in (-2,-1,0,1))], 0., 1.))
    mass = np.r_[0., np.cumsum(w)]
    moment = np.r_[0., np.cumsum(w*v)]

    def tent(t):
        a, b, c = (np.searchsorted(v, t+s) for s in (-1,0,1))
        return ((1-t)*(mass[b]-mass[a])+moment[b]-moment[a]
                +(1+t)*(mass[c]-mass[b])-moment[c]+moment[b])

    val = math.exp(d/2)*tent(grid)-tent(grid+1)
    nodes, weights = np.polynomial.legendre.leggauss(order)
    half = np.diff(grid)[:, None]/2
    r = grid[:-1,None]+half*(1+nodes)
    f = val[:-1,None]+np.diff(val)[:,None]*(1+nodes)/2
    share = 1/(1+np.exp(-4*np.pi*(r-.5)))
    rows = []
    for k in (0,1):
        y = half*weights*f*np.exp(-2j*np.pi*k*r)
        a, b = np.sum(share*y), np.sum((1-share)*y)
        rows.append((1+k)*np.array([abs(y.sum())**2, 2*(abs(a)**2+abs(b)**2), abs(a-b)**2]))
    return np.array(rows)


def check(logs,d,j):
    rows = measure(logs,d,j,24)
    np.testing.assert_allclose(rows,measure(logs,d,j,40),atol=1e-8,rtol=1e-8)
    np.testing.assert_allclose(rows[:,0],spectrum(logs,j,d,1)[0],atol=1e-7,rtol=1e-7)
    np.testing.assert_allclose(rows[:,0]+rows[:,2],rows[:,1],atol=1e-10)
    return rows


if __name__ == '__main__':
    d = 1/(2*math.pi)
    logs = prime_logs(math.ceil(math.exp(46*2*d)))
    print("n mean first_pair cost gap low")
    for n in range(1,45):
        z = ((1+math.exp(-d))*check(logs,d,2*n)+check(logs,d,2*n+1))/2
        if n in (7,16,25,28,36,44):
            print(n,*(f"{x:.7f}" for x in (*z[:,0],z[:,1].sum(),z[:,2].sum(),z[:,0].sum())))
