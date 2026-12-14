"""Numerically compare the two log derivatives and the signed phase integrals."""
import mpmath as mp
from check_six_cells import J, K, a

mp.mp.dps = 65
half = mp.mpf("0.5")


def completion(z):
    return mp.pi**(-z/2)*mp.gamma(z/2)*mp.zeta(z)


def pole_factor(z):
    return z*(z-1)/2


def xi(z):
    return pole_factor(z)*completion(z)


def compare(s):
    x = mp.mpf('0.37')
    k = s-half
    lx = mp.diff(xi,s)/xi(s)
    ll = mp.diff(completion,s)/completion(s)
    scale = pole_factor(s)/2
    correction = scale*(lx-ll)
    wave = lambda u: mp.exp(-k*u)
    transform = lambda f: mp.quad(lambda u: f(u)*wave(u), [-a,0,a])
    tj = transform(J)
    tk = transform(K)
    th = transform(lambda u: mp.diff(K,u))
    xi_only = tk + scale*lx*tj
    synthesis = lambda y: lx*tj*mp.exp(1j*s*y)
    errors = [
        abs(correction-k/2),
        abs(lx-ll-1/s-1/(s-1)),
        abs(tk+correction*tj),
        abs(th+k*k*tj/2),
        abs(xi_only-scale*ll*tj),
        abs(lx*th*mp.exp(1j*s*x)+k*correction*synthesis(x)),
        abs(-1j*mp.diff(synthesis,x)/2-synthesis(x)/4-correction*synthesis(x))
    ]
    for r in (2,3,6):
        b = mp.pi/r
        errors.append(abs(mp.quad(lambda u: (K(u)+correction*J(u))*wave(u), [0,b])))
    assert max(errors) < mp.mpf('1e-50')
    print('s',mp.nstr(s,9),'coefficient',mp.nstr(correction,14),
          'xi-only remainder',mp.nstr(xi_only,14),'max error',mp.nstr(max(errors),4))
    return xi_only


if __name__ == '__main__':
    residual = compare(mp.mpc(half,6))
    assert abs(residual) > mp.mpf('0.1')
    compare(mp.mpc('0.33',7))
    compare(mp.mpc('1.2',14))
