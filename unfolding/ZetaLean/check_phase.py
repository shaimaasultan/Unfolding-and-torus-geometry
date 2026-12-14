"""Numerical check of the centered transform, independent of any zero list."""
import mpmath as mp

mp.mp.dps = 45
a = mp.mpf("0.6")
def F(u):
    return -mp.cos(mp.pi*u/(2*a))**2 / 2

def G(u):
    return mp.pi/(4*a)*mp.sin(mp.pi*u/a)

def weight(f, s):
    return mp.quad(lambda u: f(u)*mp.exp((mp.mpf("0.5")-s)*u), [-a, 0, a])

def L(s):
    def xi(z):
        return z*(z-1)*mp.pi**(-z/2)*mp.gamma(z/2)*mp.zeta(z)/2
    return mp.diff(xi, s)/xi(s)

for s in [mp.mpc("0.5", 3), mp.mpc("0.33", 7), mp.mpc("1.2", 14)]:
    h = weight(G, s)
    hr = weight(G, 1-s)
    errors = [abs(h+hr), abs(h-(s-mp.mpf("0.5"))*weight(F, s)),
              abs(L(s)*h-L(1-s)*hr)]
    print(mp.nstr(s, 6), "H =", mp.nstr(h, 12), "max error", mp.nstr(max(errors), 4))
    assert max(errors) < mp.mpf("1e-38")
