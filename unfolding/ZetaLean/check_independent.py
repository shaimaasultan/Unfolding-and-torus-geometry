"""Check (5.6) with a spatial input independent of the zeros."""
import mpmath as mp
from check_six_cells import K


def transform(s):
    # Trial input on [0,1]. Frequency convention of section 5.2.
    return mp.quad(lambda x: K(mp.pi*(x-mp.mpf("0.5"))) * mp.exp(-1j*s*x),
                   [0, mp.mpf("0.5"), 1])


def xi_slope(s):
    return (1/s + 1/(s-1) - mp.log(mp.pi)/2 + mp.digamma(s/2)/2
            + mp.zeta(s, derivative=1)/mp.zeta(s))


def check_single_calibration():
    """Compare the recovered mode with a second weighting of that same mode."""
    half = mp.mpf("0.5")
    for sigma in (half/2, half, 3*half/2):
        w = mp.mpc(sigma, 1)  # algebraic probe, not a claimed zero
        b = transform(w)  # trial multiplicity one
        assert abs(b) > mp.mpf("1e-10")
        target = abs(b)**2 * (sigma-half)/mp.pi
        for n in (2, 3, 6, 100, 10**6, 10**12):
            x = 1/(mp.pi*n)
            mx = b * mp.exp(1j*w*x)
            direct = n*(mp.exp(-0.5j*x)*mx*mp.conj(b)).imag
            extra = n*(mp.exp(-0.5j*x)*K(mp.pi*x)*mx*mp.conj(K(0)*b)).imag
            if sigma != half:
                assert direct*target > 0
                assert abs(extra/direct - K(0)*K(mp.pi*x)) < mp.mpf("1e-60")
        assert abs(direct-target) < abs(b)**2 * mp.mpf("1e-12")
        assert abs(extra-target/4) < abs(b)**2 * mp.mpf("1e-12")
        print("sigma, direct/|b|^2, extra/|b|^2", mp.nstr(sigma, 3),
              mp.nstr(direct/abs(b)**2, 14), mp.nstr(extra/abs(b)**2, 14))


def check_extra_taper():
    """Separate comparison with an extra real multiplier on each sample."""
    half = mp.mpf("0.5")
    for sigma in (half/2, half, 3*half/2):
        w = mp.mpc(sigma, 1)
        target = (sigma-half)/(4*mp.pi)
        for n in (2, 3, 6, 100, 10**6, 10**12):
            x = 1/(mp.pi*n)
            # A common oscillation affects both samples.
            b = (-1)**n * mp.exp(1j*n)
            m0 = K(0)*b
            mx = K(mp.pi*x)*b*mp.exp(1j*w*x)
            scaled = n*(mp.exp(-0.5j*x)*mx*mp.conj(m0)).imag
            if sigma == half:
                assert abs(scaled) < mp.mpf("1e-60")
            if n == 2 and sigma != half:
                assert scaled*target < 0
            print("extra taper", mp.nstr(sigma, 3), n, mp.nstr(scaled, 14))
        assert abs(scaled-target) < mp.mpf("1e-13")


def check_offsets(rho, value):
    """Compare actual translated samples before and after local normalization."""
    half = mp.mpf("0.5")
    bases = [(-2, 0), (0, half), (3, 1-mp.mpf("1e-12"))]
    probes = [(mp.mpc("0.25", 1), mp.mpc(2, -3)),
              (mp.mpc("0.75", 1), mp.mpc(2, -3)), (rho, value)]
    for w, b in probes:
        for a in (mp.pi/2, mp.mpf("0.3"), mp.mpf(4)):
            limit = (w.real-half)/(2*a)
            for m in (2, 3, 6, 100, 10**10):
                step = 1/(2*a*m)
                expected = mp.exp(1j*(w-half)*step)
                for n, r in bases + [(m, mp.mpf(1)/(m+1))]:
                    x = (n+r)/(2*a)
                    for y in (x, 1-x):
                        left = b*mp.exp(1j*w*y)
                        right = b*mp.exp(1j*w*(y+step))
                        product = mp.exp(-0.5j*step)*right*mp.conj(left)
                        local = product/abs(left)**2
                        assert abs(local-expected) < mp.mpf("1e-55")
                        raw = m*product.imag
                        power = abs(b)**2*mp.exp(-2*w.imag*y)
                        assert abs(raw/power-m*expected.imag) < mp.mpf("1e-45")
            assert abs(m*local.imag-limit) < mp.mpf("1e-9")
            print("offsets", mp.nstr(w, 6), "a", mp.nstr(a, 6),
                  "scaled", mp.nstr(m*local.imag, 12), "limit", mp.nstr(limit, 12))


def check():
    mp.mp.dps = 80
    check_single_calibration()
    check_extra_taper()
    rho = mp.mpc("0.5", mp.findroot(mp.siegelz, (14, 15)))
    value = transform(rho)
    check_offsets(rho, value)
    print("F(rho)", mp.nstr(value, 18))
    assert abs(value) > 1
    for direction in [1, 1j]:
        print("direction", direction, "step, |quotient|, |quotient/step - F(rho)|")
        for power in (4, 8, 16, 24):
            step = direction * mp.mpf(10)**(-power)
            s = rho + step
            q = transform(s) / xi_slope(s)
            error = abs(q/step - value)
            print(power, mp.nstr(abs(q), 10), mp.nstr(error, 10))
            assert error < 10*abs(value*step)
            # Recover the height from two limiting samples of a single mode.
            m0 = q/step
            m1 = m0 * mp.exp(1j*s)
            height = mp.log(abs(m0)/abs(m1))
            assert abs(height - rho.imag) < 2*abs(step)
        print("height from magnitudes", mp.nstr(height, 19))
        measured_real = mp.mpf("0.5") + mp.arg(
            mp.exp(-0.5j) * m1 * mp.conj(m0))
        assert abs(measured_real - rho.real) < 2*abs(step)
        print("real part from phase", mp.nstr(measured_real, 19))

    # Algebraic test point, not a claimed zero.
    w = mp.mpc("0.25", 1)
    # Compare successive subdivisions with a single step. Use a nonreal amplitude.
    b = mp.mpc(2, -3)
    for z in (w, rho, 1-mp.conj(w)):
        def transfer(x):
            return mp.exp(1j*(z-mp.mpf("0.5"))*x)

        for m, n in ((2, 1), (2, 3), (10, 10), (1000, 1000)):
            x = mp.mpf(1)/(m*n)
            assert abs((transfer(x)**n)**m - transfer(1)) < mp.mpf("1e-65")
            sample = b*mp.exp(1j*z*x)
            test = (mp.exp(-0.5j*x)*sample*mp.conj(b)).imag
            scaled = test / (x*abs(b)**2)
            offset = z.real - mp.mpf("0.5")
            assert abs(scaled - offset) < x
            print(mp.nstr(z, 6), m*n, "phase test", mp.nstr(test, 9),
                  "scaled", mp.nstr(scaled, 9))
    y = (w-mp.mpf("0.5"))**2
    for j in (1, 2, 5, 100, 10000):
        u = (-1)**j * mp.exp(1j*j)/j
        alpha, beta = -y*u/2, (y-mp.mpf("0.25"))*u/4
        index = alpha/(alpha+2*beta)
        skew = (alpha*mp.conj(beta)).imag
        assert abs(index - 4*y) < mp.mpf("1e-70")
        assert abs(skew*j*j + mp.mpf(1)/64) < mp.mpf("1e-70")
        print(j, "skew", mp.nstr(skew, 10), "index", mp.nstr(index, 10))


if __name__ == "__main__":
    check()
