"""Check the pi/4 half-angle example by quadrature from the signed primitive."""
import mpmath as mp

mp.mp.dps = 60
a = mp.pi / 2
eps = mp.mpf("1e-50")


def J(u):
    return mp.cos(u)**2 * mp.sin(6*u) / 6


def P(u):
    return -mp.cos(u)**2 * mp.cos(6*u) / 2


def Q(u):
    return mp.cos(u) * mp.sin(u) * mp.sin(6*u) / 6


def K(u):
    return P(u) + Q(u)


def signal(t):
    # The complex transform of the odd derivative, computed from J itself.
    value = mp.quad(lambda u: -mp.diff(J, u, 2)/2 * mp.exp(-1j*t*u), [-a, 0, a])
    assert abs(value.real) < eps
    return -value.imag


def check():
    mass = {2: 0, 3: mp.sqrt(3)/128, 6: -mp.sqrt(3)/128}
    for m in (2, 3, 6):
        b = mp.pi/m
        p, q = mp.quad(P, [0,b]), mp.quad(Q, [0,b])
        assert abs(p-mass[m]) < eps and abs(p+q) < eps
        for j in range(-(m//2), m//2):
            assert abs(mp.quad(K, [j*b, (j+1)*b])) < eps
        weighted = mp.quad(lambda u: K(u)*mp.exp(-6j*u), [0,b])
        check_re = -mp.quad(lambda u: mp.cos(u)**2 * mp.sin(6*u)**2, [0,b])/2
        assert abs(weighted.real-check_re) < eps and weighted.real < 0
        print("level, p, q, real weighted integral", m, *[mp.nstr(x,15) for x in (p,q,weighted.real)])
    exact = {0:0, 2:0, 4:mp.pi/6, 6:3*mp.pi/4, 8:2*mp.pi/3, 10:0, 12:0}
    values = {t:signal(t) for t in exact}
    for t,v in exact.items():
        assert abs(values[t]-v) < eps
    ratio = {t:y/values[6] for t,y in values.items()}
    folds = {m:ratio[24//m]**m for m in (2,3,4,6)}
    defect = mass[3]*(folds[3]-folds[4])
    assert abs(defect - mp.sqrt(3)/128*((mp.mpf(8)/9)**3-1)) < eps
    assert abs(ratio[4]-ratio[8]) > mp.mpf('0.6')
    assert abs(ratio[8]-ratio[10]) > mp.mpf('0.8')
    print("level 3 weighted row", mp.nstr(defect,20))
    print("offset folds at 12, levels 3 and 6", mp.nstr(ratio[10]**3,8),mp.nstr(ratio[8]**6,20))


if __name__ == "__main__":
    check()
