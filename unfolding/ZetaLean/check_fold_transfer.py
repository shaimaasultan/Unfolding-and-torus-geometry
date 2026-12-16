"""Dyadic cell test. Keep the prime kernel width fixed as the cell width changes."""
import math
import numpy as np
from check_prime_cross import cell_cross, prime_logs


def samples(grid, values):
    nodes, weights = np.polynomial.legendre.leggauss(16)
    out = np.zeros((4,4),complex)
    for i in range(0,len(grid)-1,4096):
        g = grid[i:i+4097]
        v = values[i:i+4097]
        w = np.diff(g)[:,None]*weights/2
        r = g[:-1,None]+np.diff(g)[:,None]*(1+nodes)/2
        f = v[:-1,None]+np.diff(v)[:,None]*(1+nodes)/2
        p = 1/(1+np.exp(-4*np.pi*(r-.5)))
        pl = 1/(1+np.exp(-4*np.pi*(r/2-.5)))
        pr = 1/(1+np.exp(-4*np.pi*(r/2)))
        phase = np.exp(-1j*np.pi*r)
        y = w*f
        for j,k in enumerate((0,1,2,4)):
            z = y*phase**k
            out[:,j] += [z.sum(), (p*z).sum(), (pl*z).sum(), (pr*z).sum()]
    return out


def profile(logs,n,h,d):
    data = []
    row = cell_cross(logs,n,h,d,observe=lambda g,v: data.append(samples(g,v)))
    f = data[0][0]
    assert abs(f[0])**2+2*abs(f[2])**2+2*abs(f[3])**2 <= 16*row[-1]+1e-7
    return data[0]


def low(c):
    return abs(c[0])**2+2*abs(c[2])**2


if __name__ == '__main__':
    h = 1/math.pi
    d = h/2
    logs = prime_logs(math.ceil(math.exp(46*h)))
    children = [profile(logs,j,h,d) for j in range(44)]
    parents = []
    print('n parent_low child_low_avg half_avg loss share_reset_error')
    ratios = []
    for n in range(1,22):
        f,a,_,_ = profile(logs,n,2*h,d)
        parents.append(f)
        l,x,xl,_ = children[2*n]
        r,y,_,yr = children[2*n+1]
        np.testing.assert_allclose(2*a[[0,2,3]], [xl[0]+yr[0],xl[1]-yr[1],xl[2]+yr[2]],
                                   atol=2e-7,rtol=1e-8)
        np.testing.assert_allclose(2*f[[0,2,3]], [l[0]+r[0], l[1]-r[1],l[2]+r[2]],
                                   atol=2e-7,rtol=1e-8)
        budget = (abs(l[0])**2+abs(r[0])**2)/2+abs(l[1])**2+abs(r[1])**2
        loss = abs(l[0]-r[0])**2/4+abs(l[1]+r[1])**2/2
        np.testing.assert_allclose(low(f)+loss,budget,atol=1e-6,rtol=1e-7)
        avg = (low(l)+low(r))/2
        ratios.append(low(f)/avg)
        if n in (1,3,7,10,15,21):
            print(n,*(f'{z:.7f}' for z in (low(f),avg,budget,loss,abs(a[0]-(x[0]+y[0])/2))))
    print('Parent larger than child average:',np.flatnonzero(np.array(ratios)>1)+1)
    print('Range of ratios:',min(ratios),max(ratios))

    ratios2 = []
    for n in range(1,11):
        f = profile(logs,n,4*h,d)[0]
        l,r = parents[2*n-1:2*n+1]
        np.testing.assert_allclose(2*f[[0,2,3]], [l[0]+r[0],l[1]-r[1],l[2]+r[2]],
                                   atol=2e-7,rtol=1e-8)
        ratios2.append(2*low(f)/(low(l)+low(r)))
    print('Second level increases:',np.flatnonzero(np.array(ratios2)>1)+1)
    print('Second range:',min(ratios2),max(ratios2))
