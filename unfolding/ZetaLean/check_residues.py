"""Independent numerical checks of local residues, not a contour inversion."""
import mpmath as m

m.mp.dps = 85
I = m.j
def xi_near_zero(s):
    return (s-1)*m.power(m.pi, -s/2)*m.gamma(1+s/2)*m.zeta(s)

def slope(s):
    return (1/(s-1) - m.log(m.pi)/2 + m.digamma(1+s/2)/2
            + m.zeta(s, derivative=1)/m.zeta(s))

L0 = m.log(4*m.pi)/2 - 1 - m.euler/2
assert abs(m.diff(xi_near_zero,0)/xi_near_zero(0)-L0) < m.mpf('1e-75')
print('xi slope at 0:',m.nstr(L0,24))
x = m.mpf('0.63')
for a in (m.mpf('0.589696164585552'),m.pi/2,m.mpf('2.0')):
    r = m.cot(a)/a
    print('a, kernel residue at zero, common weight:',*(m.nstr(v,20) for v in (a,r,r*L0)))
    for w in [0,1]:
        h = (1+I)*m.mpf('1e-26')
        s = w+h
        kernel = m.cot(a*s)*m.cot(a*(1-s))
        e1 = abs(h*kernel-(-1)**w*r)
        e2 = abs(h*kernel*slope(s)*m.exp(I*s*x)-r*L0*m.exp(I*w*x))
        assert max(e1,e2) < m.mpf('1e-23')
        print(' endpoint', w, 'absolute errors', m.nstr(e1,4), m.nstr(e2,4))
    proj = (m.cos(a*x)+m.cos(a*(1-x)))/(2*m.cos(a/2))
    assert abs(proj-m.cos(a*(x-m.mpf('.5')))) < m.mpf('1e-75')
z=m.mpf('.25')
print('image at 1/4:',m.nstr(abs(m.gamma(z)*m.gamma(1-z)),18),
      m.nstr(abs(m.cot(m.pi*z)*m.cot(m.pi*(1-z))-m.pi),18))
