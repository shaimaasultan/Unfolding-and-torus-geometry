"""Full-window tests for 2aL = n*pi. The frequency match is a separate condition."""
import mpmath as mp


def height(a):
    c = mp.cot(a/2)
    return c*(c+1)


def check_window(a, n):
    L = n*mp.pi/(2*a)
    W = mp.quad(lambda u: L*mp.sin(2*L*u)*mp.exp(-2j*L*u), [-a, 0, a])
    tol = mp.mpf("1e-46")
    assert abs(W + 1j*n*mp.pi/2) < tol
    assert abs(-W.imag/L - a) < tol
    assert abs(W.imag/(2*a*L)/(2*a) + 1/(4*a)) < tol
    for x in [0, mp.mpf("0.23"), mp.mpf("0.5"), 1]:
        carrier = mp.exp(-2j*L*(2*a*x-a))
        assert abs(carrier - (-1)**n*mp.exp(-2j*n*mp.pi*x)) < tol
    return L, W


def match(n):
    # Solve a*height(a) = n*pi, without using zeta or a table of zeros.
    lo, hi = mp.mpf(0), mp.pi
    for _ in range(180):
        a = (lo+hi)/2
        if a*height(a) > n*mp.pi:
            lo = a
        else:
            hi = a
    a = (lo+hi)/2
    L, W = check_window(a, n)
    assert abs(height(a)-2*L) < mp.mpf("1e-45")
    return a, L, W


def main():
    mp.mp.dps = 60
    print("Fixed a = pi/2: n, L, Im W, normalized scale")
    for n in (1, 2, 3, 6, 12):
        a = mp.pi/2
        L, W = check_window(a, n)
        assert abs(L-n) < mp.mpf("1e-50")
        print(n, *(mp.nstr(v, 14) for v in (L, W.imag, W.imag/(2*a*L)/(2*a))))
    print("Variable a: n, a, L, height, |zeta(1/2+i*height)|")
    for n in range(1, 7):
        a, L, _ = match(n)
        t = height(a)
        if n == 1:
            assert abs(a-mp.pi/2) < mp.mpf("1e-50")
        # Diagnostic only, evaluated after choosing the angle and frequency.
        print(n, *(mp.nstr(v, 13) for v in (a, L, t, abs(mp.zeta(mp.mpc("0.5", t))))))


if __name__ == "__main__":
    main()
