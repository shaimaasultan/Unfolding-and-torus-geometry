"""Quarter-turn on the continued trigonometric profile, fixed integration limits."""
import mpmath as mp

mp.mp.dps = 55
a = mp.pi/3
L = 5*6
delta = mp.pi/(2*L)
dx = delta/(2*a)
tol = mp.mpf('1e-45')
C = lambda u: -mp.cos(L*u)**2/2
D = lambda u: mp.sin(L*u)**2/2
F = lambda u: C(u)+D(u)
Q = lambda u: D(u+delta)
R = lambda u: C(u)-Q(u)+mp.mpf('.5')
Cp = lambda u: L*mp.sin(2*L*u)/2
Dp = lambda u: L*mp.sin(L*u)*mp.cos(L*u)
Qp = lambda u: Dp(u+delta)
def weight(f,s):
    return mp.quad(lambda u: f(u)*mp.exp((mp.mpf('.5')-s)*u), [-a,0,a])

assert abs(dx-1/mp.mpf(40))<tol
for n in range(-40,41):
    u = n*a/40
    assert abs(D(u+mp.pi/2)-D(u)) < tol
    assert abs(C(u)+Q(u)) < tol
    assert abs(F(u)-R(u)) < tol
    assert abs(Cp(u)+Qp(u)) < tol
for m in (5,6):
    assert abs(mp.quad(R,[0,mp.pi/m])) < tol
for s in (mp.mpc('.5',2*L), mp.zetazero(1), mp.mpc('.37',17)):
    U,V,T = (weight(f,s) for f in (Cp,Dp,Qp))
    original = weight(lambda u: Cp(u)+Dp(u),s)
    rephased = weight(lambda u: Cp(u)-Qp(u),s)
    assert max(abs(U-V),abs(U+T),abs(original-rephased),abs(rephased-2*U))<tol
    assert abs(original)>tol
    print('s',mp.nstr(s,12),'difference',mp.nstr(abs(U-V),4),'rephased',mp.nstr(rephased,14))
    if s == mp.mpc('.5',2*L):
        assert abs(rephased+mp.j*L*a)<tol
