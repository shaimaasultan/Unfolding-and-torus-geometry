"""Signed cell normalization. All parameters are fixed before sampling any zeros."""
import mpmath as mp
from math import lcm

mp.mp.dps = 60
a = mp.mpf(1)
sigma = a/3
c = mp.cos(a)
G = lambda u: mp.exp(-u*u/(2*sigma**2))
B = lambda u: (mp.cos(u)+c)/(1+c)
W = lambda u: G(u)*B(u)**2
def Wprime(u):
    return G(u)*B(u)*(-u*B(u)/sigma**2-2*mp.sin(u)/(1+c))
def What(t):
    f = lambda z: mp.exp(-(sigma*z)**2/2)
    return mp.sqrt(2*mp.pi)*sigma*((c*c+mp.mpf('.5'))*f(t)+c*(f(t-1)+f(t+1))
           +(f(t-2)+f(t+2))/4)/(1+c)**2

def check(m, modulate=False):
    L = lcm(m,m+1)
    h = 2*L if modulate else 0
    V = lambda u: W(u)*mp.cos(h*u)
    dV = lambda u: Wprime(u)*mp.cos(h*u)-h*W(u)*mp.sin(h*u)
    Vhat = lambda t: (What(t-h)+What(t+h))/2
    P = lambda u: V(u)*mp.cos(L*u)
    Q = lambda u: dV(u)*mp.sin(L*u)/L
    F = lambda u: -(P(u)+Q(u))/2
    assert F(0) == -mp.mpf('.5') and F(mp.pi/L)>0
    def row(k):
        return [mp.quad(f,[0,mp.pi/k]) for f in (P,Q)]
    p,q = row(m)
    r,s = row(m+1)
    print('m,L',m,L,'cell P,Q,p2,q2,det',*[mp.nstr(v,11) for v in (p,q,r,s,p*s-q*r)])
    assert max(abs(p+q),abs(r+s),abs(p*s-q*r)) < mp.mpf('1e-48')
    # H(1/2+it)=-i*w. Carrier and correction weights, whole real line.
    def weights(t):
        left,right = Vhat(t-L),Vhat(t+L)
        carrier = t*(left+right)/4
        total = t*t*(left-right)/(4*L)
        return carrier,total-carrier
    ts = [mp.im(mp.zetazero(i)) for i in range(1,41)]
    print('modulation frequency',h,'negative/positive weights',sum(sum(weights(t))<0 for t in ts),sum(sum(weights(t))>0 for t in ts))
    for t in ts[:2]:
        direct = -2*t*mp.quad(lambda u: F(u)*mp.cos(t*u), [0,1,2,4,mp.inf])
        assert abs(direct-sum(weights(t))) < mp.mpf('1e-42')
    def resp(k,N):
        u = mp.pi/(2*a*k)
        def gap(t):
            d = lambda x: mp.sin(x/2)*mp.sinh(t*x)
            return d(mp.mpf('.5')-u)-d(mp.mpf('.5')+u)
        return [mp.fsum(weights(t)[j]*gap(t) for t in ts[:N]) for j in (0,1)]
    for N in [10,20,40]:
        p,q = resp(m,N)
        r,s = resp(m+1,N)
        print('N, residuals, needed coefficients, relative determinant',N,
              *[mp.nstr(v,12) for v in (p+q,r+s,-p/q,-r/s,(p*s-q*r)/(abs(p*s)+abs(q*r)))])
for level in (2,3,4):
    check(level)
    check(level, True)
