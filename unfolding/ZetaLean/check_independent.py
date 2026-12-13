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


def check():
    mp.mp.dps = 80
    rho = mp.mpc("0.5", mp.findroot(mp.siegelz, (14, 15)))
    value = transform(rho)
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
