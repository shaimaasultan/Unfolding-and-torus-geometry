"""Direct quadrature of composed phases, with one copy of the profile."""
import mpmath as mp
from check_six_cells import J, P, Q, K, a

mp.mp.dps = 60
tol = mp.mpf("1e-48")


def phase(u, t, m, n=1):
    # Subdivide the displacement from the center s = 1/2.
    wave = mp.exp(-mp.j*t*u/(m*n))
    return (wave**n)**m


def derivative(u):
    return mp.sin(4*u)/3 + 3*mp.sin(6*u)/2 + 4*mp.sin(8*u)/3


def weight(t, m, n=1):
    return mp.quad(lambda u: derivative(u)*phase(u,t,m,n), [-a,0,a])


def check():
    exact = {2:0, 4:mp.pi/6, 6:3*mp.pi/4, 8:2*mp.pi/3, 24:0}
    paths = [(1,1),(2,1),(3,1),(4,1),(6,1),(2,3),(3,2)]
    signals = {}
    worst = mp.mpf(0)
    for t, expected in exact.items():
        for m,n in paths:
            z = weight(t,m,n)
            worst = max(worst,abs(z+mp.j*expected))
            signals[t,m,n] = -z.imag
    assert worst < tol
    print("Max transform error:",mp.nstr(worst,5))
    # The off-line check uses t complex with s=1/2+i*t.
    t = mp.mpc('5.37','0.13')
    assert abs(weight(t,2,3)-weight(t,1)) < tol
    b = mp.pi/3
    p, q = mp.quad(P,[0,b]), mp.quad(Q,[0,b])
    left, right = p*signals[6,3,1], q*signals[6,4,1]
    assert abs(left-3*mp.pi*mp.sqrt(3)/512)<tol and abs(left+right)<tol
    print("Common response, two terms:",mp.nstr(left,16),mp.nstr(right,16))
    for r in (2,3,6):
        b = mp.pi/r
        raw = mp.quad(lambda u: K(u)*phase(u,6,2,3), [0,b])
        split = mp.quad(lambda u: P(u)*phase(u,6,2)+Q(u)*phase(u,6,3), [0,b])
        corrected = mp.quad(lambda u: (K(u)+3*mp.j*J(u))*phase(u,6,2,3), [0,b])
        assert raw.real < 0 and abs(raw-split)<tol and abs(corrected)<tol
        print("Cell",r,"real part",mp.nstr(raw.real,16),"corrected norm",mp.nstr(abs(corrected),5))
    for t in (4,6,8):
        curv = -mp.diff(lambda u: phase(u,t,2,3),mp.mpf(0),2).real
        assert abs(curv-t*t)<tol
        print("Frequency and phase curvature:",t,mp.nstr(curv,8))


if __name__ == "__main__":
    check()
