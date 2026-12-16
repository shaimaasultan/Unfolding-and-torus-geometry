"""New left/right prime ramps vs the retained primes. No zeta zeros used."""
import math
import numpy as np
from check_prime_cross import prime_logs
from check_fold_joint import grid
from check_fold_transfer import samples, low


def ramp_modes(u, length, d):
    # length is the fraction of the parent window where the ramp is positive.
    scale = u*np.exp(-u/2)/d
    a = np.sum(scale*length**2/2)
    z = 2j*np.pi
    b = np.sum(scale*(-length/z+np.expm1(z*length)/z**2))
    return np.array([a,b])


def power(v):
    return abs(v[0])**2+2*abs(v[1])**2


def alignment(u, v):
    # Both signs of mode 1 occur with equal power for a real profile.
    weights = np.array([1., 2.])
    x,y = np.abs(u), np.abs(v)
    radial = weights @ (x-y)**2
    ux = np.divide(u,x,out=np.zeros_like(u),where=x>0)
    vy = np.divide(v,y,out=np.zeros_like(v),where=y>0)
    phase = weights @ (x*y*np.abs(ux+vy)**2)
    np.testing.assert_allclose(radial+phase,power(u+v),atol=1e-9,rtol=1e-8)
    return radial,phase


def check(logs,d,count,limit):
    assert math.log(limit) >= (4*count+8)*d
    cross_terms, margins = [], []
    for n in range(1,count+1):
        t = 4*n*d
        u = logs[(logs>t-4*d)&(logs<=t-2*d)]
        v = logs[(logs>=t+6*d)&(logs<t+8*d)]
        left = ramp_modes(u,(u-t+4*d)/(4*d),d).conj()
        right = ramp_modes(v,(t+8*d-v)/(4*d),d)
        new = left+right
        assert min(left[0].real,left[1].real,right[0].real,right[1].real)>=-1e-10
        parent = samples(*grid(logs,n,4*d,2*d))[0][[0,2]]
        inside = logs[(logs>t-2*d)&(logs<t+6*d)]
        kept = samples(*grid(inside,n,4*d,2*d))[0][[0,2]]
        np.testing.assert_allclose(new+kept,parent,atol=1e-6,rtol=1e-7)
        child = sum(low(samples(*grid(logs,j,2*d,d))[0]) for j in (2*n,2*n+1))/2
        cross = 2*(new[0]*kept[0].conjugate()+2*new[1]*kept[1].conjugate()).real
        np.testing.assert_allclose(power(new)+power(kept)+cross,power(parent),
                                   atol=2e-5,rtol=1e-7)
        radial,phase = alignment(new,kept)
        np.testing.assert_allclose(radial+phase,power(parent),atol=2e-5,rtol=1e-7)
        if n==count:
            print("final cell: radial, phase, sum, budget", radial,phase,radial+phase,child)
            print("retained/incoming for k=0,1",kept/new)
        cross_terms.append(cross)
        margins.append(child-power(parent))
        if n in (1,3,7,10,15,21):
            print(n,len(u),len(v),*(f'{x:.7f}' for x in
                (power(new),power(kept),cross,power(parent),child)))


    print("negative cross terms",sum(x < 0 for x in cross_terms),"of",count,
          "minimum child average minus parent",min(margins))


if __name__ == '__main__':
    d = 1/(2*math.pi)
    limit = math.ceil(math.exp(96*d))
    logs = prime_logs(limit)
    print('n left right new kept cross parent child_avg')
    check(logs,d,21,limit)
    check(logs,2*d,10,limit)
