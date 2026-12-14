"""Check the determinant by direct multiplication and the sum of spectral minors."""
import mpmath as mp
from itertools import combinations

mp.mp.dps = 75
c, L, half = mp.cos(1), 20, mp.mpf("0.5")
def what(z):
    f = lambda t: mp.exp(-t*t/18)
    return mp.sqrt(2*mp.pi)/(3*(1+c)**2)*(
        (c*c+half)*f(z)+c*(f(z-1)+f(z+1))+(f(z-2)+f(z+2))/4)

def sample(t,m):
    v = mp.pi/(2*m)
    d = lambda x: mp.sin(x/2)*mp.sinh(t*x)
    return d(half+v)-d(half-v)

def row(t):
    l,r = what(t-L),what(t+L)
    U = t*(l+r)/4
    V = t*t*(l-r)/(4*L)-U
    return sample(t,4),sample(t,5),U,V

def minor(i,j):
    a,b,u,v = i
    A,B,U,V = j
    return (a*B-A*b)*(u*V-U*v)

rows = [row(mp.im(mp.zetazero(j))) for j in range(1,41)]
for n in (1,2,5,10,20,40):
    data = rows[:n]
    P,Q,R,S = [mp.fsum(r[i]*r[j] for r in data) for i in (0,1) for j in (2,3)]
    D = P*S-Q*R
    minors = [minor(i,j) for i,j in combinations(data,2)]
    assert all(d<0 for d in minors)
    assert abs(D-mp.fsum(minors)) < mp.mpf('1e-65')*(abs(P*S)+abs(Q*R))
    assert abs(D-(P*(R+S)-R*(P+Q))) < mp.mpf('1e-65')*(abs(P*S)+abs(Q*R))
    print(n, len(minors), 'minors', *(mp.nstr(v,15) for v in (D,D/(abs(P*S)+abs(Q*R)),-P/Q,-R/S)))
for t in (100,200,300,400):
    center=t/(2*mp.pi)*mp.log(t/(2*mp.pi*mp.e))
    err=mp.mpf('.1038')*mp.log(t)+mp.mpf('.2573')*mp.log(mp.log(t))+mp.mpf('9.3675')
    print('count interval',t,mp.nstr(center-err,9),mp.nstr(center+err,9))
