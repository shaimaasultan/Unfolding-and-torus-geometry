"""Finite-window interior tests. Frequencies 30 and 33 are probes, not zeta zeros."""
import mpmath as mp
mp.mp.dps = 65
a, L = mp.pi/3, 30
half = mp.mpf('0.5')
def integrate(f):
    return mp.quad(f, [-a,0,a])
def gap(m,t):
    v = mp.pi/(2*a*m)
    d = lambda x: mp.sin(x/2)*mp.sinh(t*x)
    return d(half+v)-d(half-v)
def test(matched):
    if matched:
        W = lambda u: mp.cos(L*u)
        Wp = lambda u: -L*mp.sin(L*u)
        Wpp = lambda u: -L**2*mp.cos(L*u)
    else:
        W = lambda u: (1+mp.cos(3*u))/2
        Wp = lambda u: -3*mp.sin(3*u)/2
        Wpp = lambda u: -9*mp.cos(3*u)/2
    J = lambda u: W(u)*mp.sin(L*u)/L
    C = lambda u: -W(u)*mp.cos(L*u)/2
    D = lambda u: -Wp(u)*mp.sin(L*u)/(2*L)
    Cp = lambda u: (L*W(u)*mp.sin(L*u)-Wp(u)*mp.cos(L*u))/2
    Dp = lambda u: -(Wpp(u)*mp.sin(L*u)/L+Wp(u)*mp.cos(L*u))/2
    for m in (5,6):
        assert abs(mp.quad(lambda u: C(u)+D(u),[0,mp.pi/m])) < mp.mpf('1e-54')
    def weights(t):
        w = tuple(integrate(lambda u: f(u)*mp.sin(t*u)) for f in (Cp,Dp))
        k=mp.j*t
        Jp=lambda u: -2*(C(u)+D(u))
        end=lambda f: f(a)*mp.exp(-k*a)-f(-a)*mp.exp(k*a)
        val = -(end(Jp)+k*end(J)+k*k*integrate(lambda u:J(u)*mp.exp(-k*u)))/2
        assert abs(-mp.j*sum(w)-val)<mp.mpf('1e-52')
        return w
    ts=[30,33,60,mp.mpf('14.125')]
    ws=[weights(t) for t in ts]
    if matched:
        assert max(abs(p-q) for p,q in ws)<mp.mpf('1e-52')
        assert abs(ws[2][0]-L*a/2)<mp.mpf('1e-52')
    else:
        expected=[(30*a/4,0),(33*a/8,33*a/80)]
        assert max(abs(x-y) for actual,exact in zip(ws,expected)
                   for x,y in zip(actual,exact))<mp.mpf('1e-52')
    P,Q,R,S = [mp.fsum(gap(m,t)*w[j] for t,w in zip(ts,ws))
               for m in (5,6) for j in (0,1)]
    d=(P*S-Q*R)/(abs(P*S)+abs(Q*R))
    print('matched' if matched else 'tapered','relative determinant, four probes',mp.nstr(d,16))
    if not matched:
        det=(gap(5,30)*gap(6,33)-gap(5,33)*gap(6,30))*ws[0][0]*ws[1][1]
        print('two-probe determinant',mp.nstr(det,16))
        assert det<0
test(True)
test(False)

# Independent probe of the matched profile after fixing a and L.
# H=-i*w with w=(L/2) integral sin(2Lu)sin(tu) du.
def matched_weight(t):
    sinc = lambda z: a if z == 0 else mp.sin(z*a)/z
    return L*(sinc(2*L-t)-sinc(2*L+t))/2

heights = [mp.im(mp.zetazero(n)) for n in range(1,21)]
for t in heights[:3]:
    direct = integrate(lambda u: L/2*mp.sin(2*L*u)*mp.sin(t*u))
    assert abs(direct-matched_weight(t)) < mp.mpf('1e-52')
    print('t, common w',mp.nstr(t,12),mp.nstr(direct,12))
for n in [1,5,10,20]:
    sums = [-2*mp.fsum(matched_weight(t)*gap(m,t) for t in heights[:n]) for m in (5,6)]
    print('height pairs, e, f',n,*(mp.nstr(v,10) for v in sums))
