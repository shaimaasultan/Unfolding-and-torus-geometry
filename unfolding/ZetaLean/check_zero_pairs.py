"""Check individual reflected modes, not the infinite sum or the remainder."""
import mpmath as mp

mp.mp.dps = 55
half = mp.mpf("0.5")
for j in (1, 2, 3):
    rho = mp.zetazero(j)
    t = rho.imag
    c = (mp.sqrt(1+4*t)-1)/2
    a = 2*mp.atan(1/c)
    q = mp.pi/a
    def weight(s):
        return mp.quad(lambda u: q/4*mp.sin(q*u)*mp.exp((half-s)*u), [-a, 0, a])
    h = weight(rho)
    hr = weight(1-rho)
    k = rho-half
    explicit = -q*q*mp.sinh(k*a)/(2*(k*k+q*q))
    assert abs(h-explicit) < mp.mpf('1e-45')
    assert abs(h+hr) < mp.mpf('1e-45')
    def pair(x):
        return h*mp.exp(mp.j*rho*x)+hr*mp.exp(mp.j*(1-rho)*x)
    def odd(u):
        return (pair(half+u)-pair(half-u))/2
    assert abs(pair(0)) < mp.mpf('1e-45')
    assert abs(odd(half/2)) > 1
    print(j, *(mp.nstr(v, 11) for v in (a, t, h.imag, abs(odd(half/2)), abs(odd(mp.pi/(4*a))))))
