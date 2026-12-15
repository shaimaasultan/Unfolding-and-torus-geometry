"""Compare the joint upper bound with signed energy. No zero data."""
import math
import numpy as np
from check_prime_cross import prime_logs, cell_cross


def error_energy(logs, k, d):
    # Translate first, then integrate on each affine piece of the prime sum.
    t = k*d
    u = logs[(logs > t-d) & (logs < t+2*d)]
    v = u-t
    w = u*np.exp(-u/2)
    grid = np.unique(np.clip(np.r_[0., v-d, v, v+d, d], 0., d))
    mass = np.r_[0., np.cumsum(w)]
    moment = np.r_[0., np.cumsum(v*w)]
    a, b, c = (np.searchsorted(v, grid+s) for s in (-d, 0., d))
    p = ((d-grid)*(mass[b]-mass[a]) + moment[b]-moment[a]
         + (d+grid)*(mass[c]-mass[b]) - (moment[c]-moment[b])) / d**2
    W = (math.sinh(d/4)/(d/4))**2
    nodes, weights = np.polynomial.legendre.leggauss(5)
    result = 0.
    for f, weight in zip((nodes+1)/2, weights/2):
        x = grid[:-1]+f*np.diff(grid)
        y = p[:-1]+f*np.diff(p)
        result += weight*np.sum(np.diff(grid)*(W*np.exp((t+x)/2)-y)**2)
    return result/d


if __name__ == '__main__':
    d = 1/(2*math.pi)
    h = 2*d
    last = 44
    logs = prime_logs(math.ceil(math.exp((last+2)*h)))
    E = [error_energy(logs, k, d) for k in range(2*last+3)]
    K = 2+(4*math.cosh(d/4)**2-2)**2
    print('cell   signed E     K J / 16    diagonal')
    misses = []
    for n in range(1, last+1):
        J = np.dot([1,2,2,1], E[2*n-1:2*n+3])/2
        _, A, _, _, _, signed = cell_cross(logs, n, h, d)
        bound = K*J/16
        assert signed <= bound+1e-7
        if bound > A:
            misses.append(n)
        if n in (6,7,16,28,36,44):
            print(n, *(f'{x:.7f}' for x in (signed, bound, A)))
    print('Cells where the sufficient bound exceeds the diagonal:', misses)
