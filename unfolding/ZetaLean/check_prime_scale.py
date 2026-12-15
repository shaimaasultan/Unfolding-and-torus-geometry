"""Compare V on common windows. All prime contributions are piecewise affine."""
import math
import numpy as np
from check_prime_cross import prime_logs, integrate_square


def values(logs, d, left, h):
    u = logs[(logs > left-d) & (logs < left+h+2*d)]
    v = u-left
    w = u*np.exp(-u/2)
    mass = np.r_[0., np.cumsum(w)]
    moment = np.r_[0., np.cumsum(v*w)]
    grid = np.unique(np.clip(np.r_[0., h, *(v+j*d for j in (-2,-1,0,1))], 0., h))

    def P(t):
        a,b,c = (np.searchsorted(v, t+s) for s in (-d,0.,d))
        return ((d-t)*(mass[b]-mass[a]) + (moment[b]-moment[a])
                + (d+t)*(mass[c]-mass[b]) - (moment[c]-moment[b]))/d**2

    V = math.exp(d/2)*P(grid)-P(grid+d)
    return integrate_square(grid,V)/h


def compare(logs, d, h, n):
    s = d/4
    cache = {}
    def energy(k,j):
        if (k,j) not in cache:
            cache[k,j] = values(logs,k*s,n*h+j*s,h)
        return cache[k,j]

    def lift(k,j,f):
        p = math.exp(k*s/2)
        weights = np.array([p,2*p+1,p+2,1])/(4*(p+1))
        return sum(w*f(j+i*k) for i,w in zip(range(-1,3),weights))

    def norm(k,j):
        return energy(k,j)/math.expm1(k*s/2)**2

    a = norm(4,0)
    b = lift(2,0,lambda j: norm(2,j))
    c = lift(2,0,lambda j: lift(1,j,lambda l: norm(1,l)))
    assert a <= b+1e-6 and b <= c+1e-6
    return [energy(k,0) for k in (4,2,1)], [a,b,c]


if __name__ == '__main__':
    d = 1/(2*math.pi)
    h = 2*d
    logs = prime_logs(math.ceil(math.exp(46*h)))
    rows = [compare(logs,d,h,n) for n in range(45)]
    print('cell   E(d) E(d/2) E(d/4)    normalized translated bounds')
    for n in (7,10,16,28,36,44):
        raw,upper = rows[n]
        print(n, *(f'{x:.6f}' for x in raw+upper))
    print('Strict raw increases:',[n for n,(r,_) in enumerate(rows)
                                    if min(np.diff(r)) > 1e-8])
    h = math.log(2)/128
    raw,_ = compare(logs,16*h,h,128)
    print('Prime 2 window:',raw)
    assert min(np.diff(raw)) > 0
