"""Numerical checks of the quarter-cycle identity against the first six zeta heights."""
import mpmath as mp
mp.mp.dps = 55
for n in range(1,7):
    y = mp.zetazero(n).imag
    a = 2*mp.atan(2/(mp.sqrt(1+4*y)-1))
    errors = []
    for j in range(-5,6):
        t = (4*j+1)*mp.pi/(4*a)
        r = mp.cot(a*(mp.mpf('0.5')+t))
        v = mp.cot(a*(mp.mpf('0.5')-t))
        errors.extend([abs(r*v+1), abs(mp.sin(2*a*t)-1),
                       abs(2*(1+r)/(1-r)**2-y)])
    assert max(errors) < mp.mpf('1e-47')
    print(n,*(mp.nstr(z,16) for z in (y,a,r)),mp.nstr(max(errors),4))
