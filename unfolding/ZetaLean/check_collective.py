"""Fixed-a, increasing paired cutoffs. No claim of convergence or RH."""
import mpmath as mp

mp.mp.dps = 60
half = mp.mpf('0.5')
t0 = mp.im(mp.zetazero(1))
a = 2*mp.atan(2/(mp.sqrt(1+4*t0)-1))
q = mp.pi/a

def H(s):
    k = s-half
    if k == 1j*q or k == -1j*q:
        return -k*a/4
    return -q*q*mp.sinh(k*a)/(2*(k*k+q*q))

offsets = [mp.mpf('0.25'), mp.pi/(4*a), mp.pi/(2*a)]
xs = [half + sign*u for u in offsets for sign in [1, -1]]
Z = {x: mp.mpc(0) for x in xs}
print('Fixed a =', mp.nstr(a, 15))
print('pairs  offset  log10|odd complex|  log10|odd real|  relative phase error')
for n in range(1, 21):
    rho = mp.zetazero(n)
    assert rho.real == half
    for x in xs:
        Z[x] += sum(H(s)*mp.exp(mp.j*s*x) for s in (rho, 1-rho))
    if n in (1, 2, 5, 10, 20):
        for u in offsets:
            X = (half+u, half-u)
            odd = (Z[X[0]]-Z[X[1]])/2
            err = max(abs(Z[x]+mp.exp(mp.j*x)*mp.conj(Z[x]))/max(1,abs(Z[x])) for x in X)
            assert err < mp.mpf('1e-50')
            print(n, *(mp.nstr(v, 9) for v in (u, mp.log10(abs(odd)), mp.log10(abs(odd.real)), err)))
