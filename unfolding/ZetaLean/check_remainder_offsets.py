"""Numerical offset checks for model signals. No zeta contour is assumed."""
import mpmath as mp
from check_six_cells import K


def compare(a, n, m, Z, parts):
    """Integrate directly and by the three determinant terms on the same cell."""
    h = 1/(2*a*m)
    phase = mp.exp(-0.5j*h)

    def samples(r):
        x = (n+r)/(2*a)
        z, zp = Z(x), Z(x+h)
        e = [p(x) for p in parts]
        ep = [p(x+h) for p in parts]
        f, fp = z+sum(e), zp+sum(ep)
        assert min(abs(z), abs(f)) > mp.mpf("1e-8")
        full = m*(phase*fp/f).imag
        zero = m*(phase*zp/z).imag
        changes = [m*(phase*(v*z-zp*u)/(f*z)).imag for u, v in zip(e, ep)]
        assert abs(full-zero-sum(changes)) < mp.mpf("1e-39")
        return [full, zero, *changes]

    # Direct Gauss-Legendre quadrature on [0,1]. The integrands here are smooth.
    nodes, weights = mp.gauss_quadrature(48, "legendre")
    rows = [(weight/2, samples((node+1)/2)) for node, weight in zip(nodes, weights)]
    totals = [mp.fsum(c*row[j] for c, row in rows) for j in range(2+len(parts))]
    assert abs(totals[0]-totals[1]-sum(totals[2:])) < mp.mpf("1e-39")
    return totals


def parity_checks(a):
    """Test the midpoint reflection law on whole and shifted cells."""
    half = mp.mpf("0.5")
    target = -1/(4*a)
    # Tune a smooth phase to hit the proposed target in the first cell only.
    lam = target/(1-mp.cos(mp.pi/a))

    def harmonic(x):
        return mp.cos(2*a*x)/6

    def pole(_):
        return mp.mpf(1)/8

    def real_sum(x):
        return -1+mp.cos(2*mp.pi*x)/5

    def complex_sum(x):
        return -mp.exp(1j*lam*mp.cos(2*mp.pi*x))

    for z in (real_sum, complex_sum):
        def tail(x):
            return -half-z(x)-harmonic(x)-pole(x)

        parts = [harmonic, pole, tail]
        for x in (mp.mpf("0.17"), half, mp.mpf("0.91")):
            assert abs(z(x)-z(1-x)) < mp.mpf("1e-50")
            assert abs(tail(x)-tail(-x)) < mp.mpf("1e-50")
            assert abs(sum(p(x)-p(1-x) for p in parts)) < mp.mpf("1e-50")
        for m in (6, 10**4, 10**10):
            values = []
            for u in (0, a-half, 2*a-1):
                row = compare(a, u, m, z, parts)
                values.append(mp.fsum(row[2:]))
            print(z.__name__, m, *(mp.nstr(v, 12) for v in values))
        expected = target if z is complex_sum else mp.mpf(0)
        for value, limit in zip(values, (expected, 0, -expected)):
            assert abs(value-limit) < mp.mpf("1e-9")


def main():
    mp.mp.dps = 55
    a = mp.pi/2
    parity_checks(a)
    w = mp.mpc("0.25", 1)
    def mode(x):
        return mp.exp(1j*w*x)

    # Illustrative T, P and R in the functional forms on page 27.
    parts = [lambda x: mp.cos(2*a*x)/6,
             lambda x: 2+mp.cos(a*x)/10+mp.sin(a*x)/12,
             lambda x: mp.exp(-x*x)/8]
    for m in (2, 6, 10000):
        row = compare(a, 0, m, mode, parts)
        print("model", m, "A Z dT dP dR", *(mp.nstr(v, 12) for v in row))

    # Real total and complex mode. E contains everything other than this mode.
    for m in (6, 10**4, 10**9):
        row = compare(a, 0, m, mode, [lambda x: 2+mp.cos(x)-mode(x)])
        print("real total", m, "A Z change", *(mp.nstr(v, 14) for v in row))
    assert abs(row[0]+1/(4*a)) < mp.mpf("1e-9")
    assert abs(row[2]+w.real/(2*a)) < mp.mpf("1e-9")

    # A constant even remainder can mask a nonzero normalized phase.
    row = compare(a, 0, 10**8, lambda x: mp.exp(1j*x), [lambda x: 1])
    assert abs(row[0]) < mp.mpf("1e-39") and abs(row[1]-1/(4*a)) < mp.mpf("1e-12")
    print("constant", *(mp.nstr(v, 12) for v in row))

    # Bracket one interior zero per whole unit-offset cell inside [0,1].
    def signed(x):
        return K(mp.pi*(x-mp.mpf("0.5")))

    nodes, weights = mp.gauss_quadrature(48, "legendre")
    for n, (i, j) in enumerate(((3, 5), (6, 9), (12, 15))):
        lo, hi = mp.mpf(i)/18, mp.mpf(j)/18
        assert n/mp.pi < lo < hi < (n+1)/mp.pi
        assert signed(lo)*signed(hi) < 0
        root = mp.findroot(signed, (lo, hi), solver="bisect", maxsteps=200)
        assert abs(signed(root)) < mp.mpf("1e-45")
        assert abs(mp.diff(signed, root)) > 1
        print("signed cell", n, "root x", mp.nstr(root, 14),
              "offset", mp.nstr(mp.pi*root-n, 14))
        samples = [((n+(u+1)/2)/mp.pi, wt/2) for u, wt in zip(nodes, weights)]
        energy = mp.fsum(c*signed(x)**2 for x, c in samples)
        assert energy > 0
        for m in (6, 10**9):
            h = 1/(mp.pi*m)
            phase = mp.exp(-0.5j*h)
            raw = mp.fsum(c*m*(phase*signed(x+h)*signed(x)).imag for x, c in samples)
            print("energy ratio", n, m, mp.nstr(raw/energy, 12))
        assert abs(raw/energy + 1/(2*mp.pi)) < mp.mpf("1e-8")


if __name__ == "__main__":
    main()
