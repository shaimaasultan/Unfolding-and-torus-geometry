"""Fixed scale. Compare the finite derivative transform and two whole-line extensions."""
import mpmath as mp
mp.mp.dps = 65
a = mp.mpf(1)
s1,s2 = 1/mp.mpf(3), 1/mp.mpf(2)
c = mp.cos(a)
ts = [mp.im(mp.zetazero(j)) for j in range(1,41)]
offsets = [mp.mpf(1)/4, mp.pi/(4*a), mp.pi/(2*a)]

def mass(s,t):
    E=lambda v: mp.exp(-(s*v)**2/2)
    return t*mp.sqrt(2*mp.pi)*s/(2*(1+c))*(c*E(t)+(E(t-1)+E(t+1))/2)

def quad_mass(s,t,edge):
    def derivative(u):
        return mp.exp(-(u/s)**2/2)*(mp.sin(u)+u*(mp.cos(u)+c)/s**2)/(2*(1+c))
    return 2*mp.quad(lambda u: derivative(u)*mp.sin(t*u),[0,edge])

def bump_mass(t):
    # a=1. E(u)=exp(-u^2/(1-u^2)) on |u|<1 and zero elsewhere.
    # Integration by parts uses F(1)=F(-1)=0.
    def integrand(u):
        if u == 1:
            return mp.mpf(0)
        return mp.exp(-u*u/(1-u*u))*(mp.cos(u)+c)*mp.cos(t*u)
    return t*mp.quad(integrand,[0,mp.mpf(".75"),1])/(1+c)

def gap(t,u):
    def d(x):
        return 2*mp.sin(x/2)*mp.sinh(t*x)
    return d(mp.mpf('.5')+u)-d(mp.mpf('.5')-u)

def odd(weights,u,n):
    return -mp.fsum(w*gap(t,u) for w,t in zip(weights[:n],ts[:n]))/2

for s in (s1,s2):
    assert abs(quad_mass(s,ts[0],mp.inf)-mass(s,ts[0])) < mp.mpf('1e-48')
finite = [quad_mass(s1,t,a) for t in ts]
bump = [bump_mass(t) for t in ts]
G1,G2 = ([mass(s,t) for t in ts] for s in (s1,s2))
u0=offsets[1]
b = odd(G2,u0,20)/(odd(G2,u0,20)-odd(G1,u0,20))
mix = [b*x+(1-b)*y for x,y in zip(G1,G2)]
print('coefficient of narrower Gaussian fitted on first 20 pairs',mp.nstr(b,18))
print('N v finite bump full_1/3 full_1/2 fitted')
for n in [5,10,20,40]:
    for u in offsets:
        print(n,*(mp.nstr(v,11) for v in (u,odd(finite,u,n),odd(bump,u,n),odd(G1,u,n),odd(G2,u,n),odd(mix,u,n))))
assert abs(odd(mix,u0,40)) < mp.mpf('1e-40')
assert abs(odd(mix,offsets[0],40)) > mp.mpf('1e-15')

u1 = 5*u0
print('next cycle v, fitted odd part, 40 pairs',mp.nstr(u1,12),mp.nstr(odd(mix,u1,40),15))
p,q = (odd(g,u0,40) for g in (G1,G2))
r,s = (odd(g,offsets[0],40) for g in (G1,G2))
print('determinant for first refinement and interior sample',mp.nstr(p*s-q*r,14))
assert abs(p*s-q*r) > mp.mpf('1e-6')
