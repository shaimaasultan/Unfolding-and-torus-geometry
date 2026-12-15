"""Ordered, uncentered edge products on the full prime sequence."""
import math
import numpy as np
from check_prime_cross import cell_cross, prime_logs, integrate_square


def correlations(logs, n, d):
    h = 2*d
    left = n*h
    u = logs[(logs > left-2*d) & (logs < left+h+2*d)]
    v = u-left
    w = u*np.exp(-u/2)
    mass = np.r_[0., np.cumsum(w)]
    moment = np.r_[0., np.cumsum(v*w)]
    grid = np.unique(np.clip(np.r_[0., h, *(v+j*d for j in range(-2, 3))], 0., h))

    def fine(t):
        a,b,c = (np.searchsorted(v, t+s) for s in (-d,0.,d))
        return ((d-t)*(mass[b]-mass[a]) + (moment[b]-moment[a])
                + (d+t)*(mass[c]-mass[b]) - (moment[c]-moment[b]))/d**2

    p = math.exp(d/2)
    q = 1/p
    x,y,z = (fine(grid+j*d) for j in (-1,0,1))
    # Each difference has already lost its pole. All pieces are affine.
    a,b = x-q*y, p*y-z
    base = (integrate_square(grid,a)+integrate_square(grid,b))/h
    dx = np.diff(grid)
    corr = np.sum(dx*(2*a[:-1]*b[:-1]+a[:-1]*b[1:]+a[1:]*b[:-1]+2*a[1:]*b[1:]))/(6*h)
    _,diag,_,_,cross,energy = cell_cross(logs,n,h,d)
    threshold = (base-16*diag)/2
    assert np.isclose((base-2*corr)/16,energy,rtol=1e-8,atol=1e-8)
    assert np.isclose(corr-threshold,-8*cross,rtol=1e-8,atol=1e-7)
    assert energy <= base/8 + 1e-8
    return corr,threshold,cross,base/8,diag


if __name__ == '__main__':
    d = 1/(2*math.pi)
    logs = prime_logs(math.ceil(math.exp(46*2*d)))
    rows = [correlations(logs,n,d) for n in range(45)]
    print('cell   edge product    threshold    ordered cross    edge bound    diagonal')
    for n in (6,7,10,16,28,36,44):
        print(n, *(f'{x:.7f}' for x in rows[n]))
    print('Negative edge products:',[n for n,(c,*_) in enumerate(rows) if c < -1e-9])
    print('Below threshold:',[n for n,(c,t,*_) in enumerate(rows) if c < t-1e-9])
    print('Edge bound exceeds diagonal:',[n for n,(*_,b,a) in enumerate(rows) if b > a+1e-9])
