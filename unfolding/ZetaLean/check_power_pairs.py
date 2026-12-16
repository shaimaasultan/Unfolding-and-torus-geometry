"""Signed low-mode powers for individual indices and pairs. No zero input."""
import math
import numpy as np
from check_full_powers import powers, direct, power


def atoms(x,d,n):
    h = 2*d
    z = 2j*np.pi
    def ramp(u):
        b = np.clip(1-u,0,1)
        return np.array([b*b/2+np.maximum(0,-u), -b/z+np.expm1(z*b)/z**2])
    def tri(s):
        v = (x-h*n)/h
        return (h/s**2)*(ramp(v-s/h)-2*ramp(v)+ramp(v+s/h))
    ans = 4*(tri(h)-math.cosh(d/4)**2*tri(d))
    ans[:,(x<=h*(n-1))|(x>=h*(n+2))] = 0
    return ans


def terms(data,d,n):
    x,w = data
    i,j = np.searchsorted(x,[(n-1)*2*d,(n+2)*2*d])
    x,w = x[i:j],w[i:j]
    a = atoms(x,d,n)*w
    total = power(a.sum(axis=1))
    np.testing.assert_allclose(a.sum(axis=1),direct(data,d,n),atol=1e-7,rtol=1e-8)
    diag = power(a).sum()
    # Only bases <= exp(6*d) can have two exponents on this support.
    base_log = w*np.exp(x/2)
    shared = 0.
    for p in range(2,math.ceil(math.exp(6*d))+1):
        mask = abs(base_log-math.log(p)) < 1e-10
        if mask.sum()>1:
            shared += power(a[:,mask].sum(axis=1))-power(a[:,mask]).sum()
    if len(x)<500:
        gram = ((a.T * np.array([1,2])) @ a.conj()).real
        mask = np.abs(base_log[:,None]-base_log[None,:]) < 1e-10
        np.fill_diagonal(gram,0.)
        np.testing.assert_allclose([gram[mask].sum(),gram[~mask].sum()],
                                   [shared,total-diag-shared],atol=1e-8)
    return np.array([total,diag,shared,total-diag-shared])


def shape(d):
    # Unit-width profile with the original calibration. Piece boundaries at integers.
    t,w = np.polynomial.legendre.leggauss(40)
    u = np.concatenate([j+(t+1)/2 for j in range(-2,4)])
    vals = power(d*atoms(d*u,d,0))
    return np.tile(w/2,6) @ vals


def check(d,last):
    data = powers(math.ceil(math.exp((8*last+16)*d)))
    slope = (shape(d)-shape(4*d)/4)/d
    print('d, shape(d), shape(4d), slope per log unit', d,shape(d),shape(4*d),slope)
    print('n diag linear_prediction shared distinct margin distinct_plus_prediction')
    for n in range(1,last+1):
        parent = terms(data,4*d,n)
        fine = sum(terms(data,d,4*n+j) for j in range(4))/4
        margin,diag,shared,distinct = fine-parent
        predicted = slope*(8*n+4)*d
        np.testing.assert_allclose(diag+shared+distinct,margin,atol=1e-8)
        print(n,*(f'{x:.9f}' for x in (diag,predicted,shared,distinct,margin,distinct+predicted)))


if __name__ == '__main__':
    check(1/(2*math.pi),10)
