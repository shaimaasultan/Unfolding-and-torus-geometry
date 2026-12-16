"""Independent direct Fourier integrals and projected folds for von Mangoldt weights."""
import math
import numpy as np
from check_prime_error import modes, power, flank


def powers(limit):
    sieve = np.ones(limit+1, bool)
    sieve[:2] = False
    for p in range(2,math.isqrt(limit)+1):
        if sieve[p]:
            sieve[p*p::p] = False
    base = np.flatnonzero(sieve)
    extra = []
    for p in base[base<=math.isqrt(limit)]:
        v = int(p)**2
        while v<=limit:
            extra.append((v,int(p)))
            v *= int(p)
    nums = np.r_[base,[v for v,p in extra]]
    logs = np.log(np.r_[base,[p for v,p in extra]])
    order = np.argsort(nums)
    nums = nums[order]
    assert np.all(np.diff(nums)>0)
    for v,p in [(4,2),(8,2),(9,3),(16,2),(25,5),(27,3),(81,3)]:
        assert logs[order[np.searchsorted(nums,v)]] == np.log(p)
    return np.log(nums),logs[order]/np.sqrt(nums)


def support(data,l,r):
    x,w = data
    i,j = np.searchsorted(x,[l,r],side='left')
    return x[i:j],w[i:j]


def direct(data,d,n):
    # On [0,1], integrate (r-u)_+ against frequencies 0 and 1.
    h = 2*d
    x,w = support(data,h*n-h,h*n+2*h)
    z = 2j*np.pi
    def ramp(u):
        b = np.clip(1-u,0,1)
        return np.array([w @ (b*b/2+np.maximum(0,-u)),
                         w @ (-b/z+np.expm1(z*b)/z**2)])
    def tri(s):
        v = (x-h*n)/h
        return (h/s**2)*(ramp(v-s/h)-2*ramp(v)+ramp(v+s/h))
    return 4*(tri(h)-math.cosh(d/4)**2*tri(d))


def edge_piece(data,d,j):
    x,w = support(data,(j-1)*d,(j+3)*d)
    v = (x-j*d)/d
    mass = np.r_[0.,np.cumsum(w)]
    moment = np.r_[0.,np.cumsum(w*v)]
    r = np.unique(np.clip(np.r_[0.,1.,*(v+s for s in (-2,-1,0,1))],0,1))
    def tri(t):
        a,b,c = (np.searchsorted(v,t+s) for s in (-1,0,1))
        return ((1-t)*(mass[b]-mass[a])+moment[b]-moment[a]
                +(1+t)*(mass[c]-mass[b])-moment[c]+moment[b])/d
    return modes((r,math.exp(d/2)*tri(r)-tri(r+1)),8)


def check(d,last):
    data = powers(math.ceil(math.exp((8*last+19)*d)))
    b = math.exp(-d/2)
    q = b**4
    pieces = {j:edge_piece(data,d,j) for j in range(1,8*last+17)}
    def combine(f):
        mid = {s:sum(flank(f,s,d,1)) for s in (-4,-2,0,2)}
        return sum(flank(mid,0,2*d,2))
    print('n parent fine_average sufficient_bound ratio')
    for n in range(1,last+1):
        v = {s:sum(pieces[8*n+s+j]*np.array([1,np.exp(-2j*np.pi*j/8)])
                   for j in range(8))/8 for s in range(-7,10)}
        gap = combine({s:(q*v[s-1]-v[s+3])/4 for s in range(-6,4)})
        inside = combine({s:((b-q)*v[s-1]+(b-1)*(v[s]+v[s+1]+v[s+2]))/4
                          for s in range(-6,4)})
        actual = direct(data,4*d,n)
        np.testing.assert_allclose(gap+inside,actual,atol=2e-6,rtol=1e-7)
        budget = sum(power(direct(data,d,4*n+j)) for j in range(4))/4
        bound = 2*(power(gap)+power(inside))
        assert power(actual) <= bound+1e-6
        print(n,*(f'{y:.8f}' for y in (power(actual),budget,bound,bound/budget)))


if __name__ == '__main__':
    check(1/(2*math.pi),10)
