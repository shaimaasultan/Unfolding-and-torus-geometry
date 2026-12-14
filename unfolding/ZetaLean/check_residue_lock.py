"""Residue checks for the signed level-six probe and a separate symmetric model."""
import mpmath as mp
from check_six_cells import J, K, a

mp.mp.dps = 90
half = mp.mpf('0.5')
eps = mp.mpf('1e-22')


def P(z):
    return z*(z-1)/2


def xi(z):
    return P(z)*mp.pi**(-z/2)*mp.gamma(z/2)*mp.zeta(z)


def moment(z):
    return mp.quad(lambda u: J(u)*mp.exp((half-z)*u), [-a,0,a])


def H(z):
    return mp.quad(lambda u: mp.diff(K,u)*mp.exp((half-z)*u), [-a,0,a])


def residue(f,w):
    return eps*(f(w+eps)-f(w-eps))/2


def test(label, X, w, m):
    def L(z):
        return X(z)/P(z)
    def A(z):
        return mp.diff(X,z)/X(z)*H(z)
    def R(z):
        return P(z)/2*mp.diff(L,z)/L(z)*moment(z)
    alpha, beta = residue(A,w), residue(R,w)
    k = w-half
    y = k*k
    U = m*moment(w)
    skew = (alpha*mp.conj(beta)).imag
    expect = k.real*w.imag*abs(U)**2/16
    jump = mp.exp(-k*a)-mp.exp(k*a)
    err = max(abs(alpha+y*U/2),abs(beta-P(w)*U/2),abs(skew-expect),
              abs((y+16)*(y+36)*(y+64)*U/m-2*(3*y-32)*jump))
    assert err < mp.mpf('1e-36'), err
    assert abs(alpha)>mp.mpf('1e-10') and abs(beta)>mp.mpf('1e-10')
    print(label,'w',mp.nstr(w,18),'order',m)
    print('alpha',mp.nstr(alpha,14),'beta',mp.nstr(beta,14),
          'Im(alpha conj(beta))',mp.nstr(skew,12),'error',mp.nstr(err,4))
    return skew


if __name__=='__main__':
    t = mp.findroot(mp.siegelz,(14,15))
    rho = mp.mpc(half,t)
    assert abs(xi(rho)) < mp.mpf('1e-80')
    assert abs(test('Numerical xi probe',xi,rho,1)) < mp.mpf('1e-36')

    # This polynomial is not xi. Its roots are chosen to test the symmetry argument.
    w = mp.mpc('0.25',1)
    d = (w-half)**2
    def polynomial(z):
        y = (z-half)**2
        return ((y-d)*(y-mp.conj(d)))**2
    def model(z):
        return polynomial(z)/(2*polynomial(0))
    v = test('Polynomial',model,w,2)
    reflected = test('Polynomial reflected',model,1-w,2)
    conjugated = test('Polynomial conjugate',model,mp.conj(w),2)
    assert abs(v)>mp.mpf('1e-12')
    assert max(abs(v-reflected),abs(v+conjugated))<mp.mpf('1e-36')
