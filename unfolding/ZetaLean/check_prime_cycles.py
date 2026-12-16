"""Finite integer-cycle powers and a tail estimate, with no zero input."""
import math
import numpy as np
from check_prime_scale import values
from check_prime_cross import prime_logs, cell_cross


def spectrum(logs, j, d, K):
    # In fine-cell coordinate r, a prime at relative position v contributes
    # w*(p*tent(r-v)-tent(r+1-v)). Its four knots differ by integers.
    left = j*d
    u = logs[(logs > left-d) & (logs < left+3*d)]
    v = (u-left)/d
    w = u*np.exp(-u/2)/d
    p = math.exp(d/2)
    def f(r):
        return np.sum(w*(p*np.maximum(0.,1-abs(r-v))-np.maximum(0.,1-abs(r+1-v))))
    x, y = f(0.), f(1.)
    knots, jumps = [], []
    for shift, scale in zip((-2,-1,0,1), (-1,p+2,-2*p-1,p)):
        z = v+shift
        mask = (0 < z) & (z < 1)
        knots.append(z[mask])
        jumps.append(scale*w[mask])
    z = np.concatenate(knots)
    jump = np.concatenate(jumps)
    # The chord minus the triangular corrections integrates to this mean.
    mean = (x+y-np.sum(jump*z*(1-z)))/2
    J = abs(y-x)/(2*math.pi)
    D = 2*np.abs(jump).sum()/(2*math.pi)**2
    power = np.empty(K+1)
    power[0] = mean**2
    phase = np.exp(-2j*np.pi*z)
    mode = np.ones_like(phase)
    for k in range(1,K+1):
        mode *= phase
        omega = 2j*math.pi*k
        coeff = (x-y)/omega + np.sum(jump*(mode-1))/omega**2
        assert abs(coeff) <= J/k + D/k**2 + 1e-8
        power[k] = 2*abs(coeff)**2
    exact = values(logs,d,left,d)
    tail = 2*(J+D/(K+1))**2/K
    assert power.sum() <= exact+1e-7 and exact <= power.sum()+tail+1e-7
    return power, tail, exact, D


def check(logs,d,last,K):
    lam = math.exp(-d)
    print(f'd={d:.8f}, K={K}')
    print('cell  constant  +/-1  band  tail-cap  fresh  lower-margin  weighted-excess-cap  jump-tail-cap')
    failed = []
    misses = []
    prev = None
    for n in range(last+1):
        a,ta,ea,Da = spectrum(logs,2*n,d,K)
        b,tb,eb,Db = spectrum(logs,2*n+1,d,K)
        power = ((1+lam)*a+b)/2
        tail = ((1+lam)*ta+tb)/2
        fresh = ((1+lam)*ea+eb)/2
        jump_tail = 2*K*power[-1] + 8*((1+lam)*Da**2+Db**2)/K**3
        assert fresh <= power.sum()+jump_tail+1e-7
        M = K//2
        m = M+1+np.argmin(power[M+1:2*M+1])
        S = power[:2*M+1].sum()
        D2 = (1+lam)*Da**2+Db**2
        assert M*power[m] <= S+1e-8
        assert fresh <= power[:m+1].sum()+2*m*power[m]+8*D2/m**3+1e-7
        assert fresh <= 5*S+8*D2/M**3+1e-7
        A = cell_cross(logs,n,2*d,d)[1]
        if prev is None:
            upper = fresh + lam*values(logs,d,-d,d)/2 - 8*A
        else:
            lower = 8*(A-lam*prev)-power.sum()-tail
            upper = lam*upper-lower
            if upper > 1e-8:
                misses.append(n)
            if lower < 1:
                failed.append(n)
            if n in (7,16,25,28,36,44,last):
                print(n,*(f'{x:.7f}' for x in (power[0],power[1],power.sum(),tail,fresh,lower,upper,jump_tail)))
        prev = A
    print('Destination cells without a margin of 1 from this estimate:',failed)
    print('Destination cells where the weighted test is inconclusive:',misses)


if __name__ == '__main__':
    d = 1/(2*math.pi)
    logs = prime_logs(math.ceil(math.exp(46*2*d)))
    check(logs,d,44,256)
