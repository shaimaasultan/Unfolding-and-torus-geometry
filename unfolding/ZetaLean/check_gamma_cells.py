"""Test the calibrated cell recurrence with the full prime sums at each width."""
import math
import numpy as np
from check_prime_scale import values
from check_prime_correlation import correlations, prime_logs


def check(logs, gamma, last):
    c = 2*gamma/(math.sqrt(1+4*gamma)+1)
    a = 2*math.atan(1/c)
    d = 1/(4*a)
    h = 2*d
    lam = math.exp(-d)
    assert math.isclose(1/math.tan(a/2)**2+1/math.tan(a/2),gamma)
    e = np.array([values(logs,d,k*d,d) for k in range(2*last+2)])
    rows = np.array([correlations(logs,n,d) for n in range(last+1)])
    B,A = 8*rows[:,3],rows[:,4]
    carried = e[1::2]/2
    fresh = ((1+lam)*e[::2]+e[1::2])/2
    assert np.allclose(B[1:],lam*carried[:-1]+fresh[1:],atol=1e-7,rtol=1e-8)
    assert np.all(B[1:] <= lam*B[:-1]+fresh[1:]+1e-7)
    margin = 8*(A[1:]-lam*A[:-1])-fresh[1:]
    upper = [B[0]-8*A[0]]
    for j,m in enumerate(margin,1):
        upper.append(lam*upper[-1]-m)
        direct = lam**j*upper[0]-np.dot(lam**np.arange(j-1,-1,-1),margin[:j])
        assert abs(direct-upper[-1]) < 1e-7
        assert B[j]-8*A[j] <= upper[-1]+1e-7
    print(f'Gamma={gamma:g}, a={a:.8f}, lambda={lam:.8f}, last={last}')
    print('B > 8A:',np.flatnonzero(B > 8*A+1e-8).tolist())
    print('Nonpositive drift margin (destination cells):',(np.flatnonzero(margin <= 1e-8)+1).tolist())
    print('Last six minimum margin:',round(margin[-6:].min(),6))
    print('Weighted test misses:',np.flatnonzero(np.array(upper)>1e-8).tolist())
    if gamma == 2:
        print('cell, carried after weighting, fresh, B, 8A, margin, excess upper bound')
        for j in (6,7,10,16,21,25,28,44):
            print(j, *(f'{x:.6f}' for x in (lam*carried[j-1],fresh[j],B[j],8*A[j],margin[j-1],upper[j])))
    return lam


if __name__ == '__main__':
    # These are calibration parameters, with no input from a zero table.
    cases = [(1,62),(2,44),(6,25),(12,16)]
    endpoint = max((last+2)/(4*math.atan(2/(math.sqrt(1+4*t)-1))) for t,last in cases)
    logs = prime_logs(math.ceil(math.exp(endpoint)))
    weights = [check(logs,t,last) for t,last in cases]
    assert np.all(np.diff(weights)<0)
