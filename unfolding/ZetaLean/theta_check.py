"""Section 17.10 theta integral vs. direct xi evaluation. Numerical evidence only."""
from pathlib import Path
import csv
import mpmath as m

m.mp.dps = 65
def kernel(t):
    total = 0
    for n in range(1, 9):
        p = m.pi*n*n*m.exp(2*t)
        total += (8*p*p-12*p)*m.exp(-p)
    return m.exp(t/2)*total

def mesh(N):
    return [(t, kernel(t)/(2*N if j in (0,3*N) else N))
            for j in range(3*N+1) for t in [m.mpf(j)/N]]

def integral(grid, d, y):
    v = dv = 0
    for t, w in grid:
        z = (d+1j*y)*t
        v += w*m.cosh(z)
        dv += w*t*m.sinh(z)
    return v,dv

def xi(s):
    return s*(s-1)/2*m.power(m.pi,-s/2)*m.gamma(s/2)*m.zeta(s)

def phi(x,y):
    a = 2*m.atan(2/(m.sqrt(1+4*y)-1))
    A, B = m.cot(a*x), m.cot(a*(1-x))
    S = m.sqrt(A*B)
    return (S-A)*(S+A-1)

def test():
    coarse, fine = mesh(64), mesh(96)
    rows = []
    for ys in '2 5 10 14 14.13472514173469379046 15.586 17.5 21.022039638772 25.0108575801 30.4248761259 32.9350615877 37.5861781588 50 75 100'.split():
        y = m.mpf(ys)
        for xs in '0.01 0.2 0.45 0.4999 0.5001 0.55 0.8 0.99'.split():
            x = m.mpf(xs)
            v,dv = integral(fine,x-m.mpf('.5'),y)
            u,du = integral(coarse,x-m.mpf('.5'),y)
            s = x+1j*y
            ref,dr = xi(s),m.diff(xi,s)
            r,i = 2*v.real*dv.real,2*v.imag*dv.imag
            slope = r+i
            direct = 2*(m.conj(ref)*dr).real
            weight = phi(x,y)
            errs = [abs((v-ref)/ref),abs((dv-dr)/dr),abs((slope-direct)/direct),
                    abs((2*(m.conj(u)*du).real-slope)/slope)]
            rows.append([xs,ys,weight,r,i,slope,weight*slope,direct,*errs])
    with Path(__file__).with_name('theta_check.csv').open('w',newline='') as f:
        out=csv.writer(f)
        out.writerow('x gamma phi real_contribution imaginary_contribution slope product direct_slope rel_xi rel_derivative rel_slope rel_mesh_change'.split())
        out.writerows([[m.nstr(v,20) if not isinstance(v,str) else v for v in row] for row in rows])
    print('positive products',sum(row[6]>0 for row in rows),'of',len(rows))
    print('opposing components',sum(row[3]*row[4]<0 for row in rows))
    print('max relative differences',*[m.nstr(max(row[j] for row in rows),5) for j in range(8,12)])
    for row in rows:
        if row[0]=='0.55' and row[3]*row[4]<0:
            print('example',row[:2],*[m.nstr(v,8) for v in row[3:6]])
            break

if __name__ == '__main__':
    test()
