"""Check simultaneous kernel and cell doubling with h = 2d."""
import math
import numpy as np
from check_prime_cross import cell_cross, prime_logs
from check_fold_transfer import samples, low


def grid(logs,j,h,d):
    out = []
    cell_cross(logs,j,h,d,observe=lambda x,v: out.append((x,v)))
    return out[0]


def half(z):
    return abs(z[0])**2 + 2*abs(z[1])**2


def check(logs,d,count,limit):
    h = 2*d
    assert math.log(limit) >= 2*h*(count+1)+4*d, "Incomplete prime support"
    m = 2*math.cosh(d/2)
    weights = np.array([1,m+2,2*m+2,m+2,1])/4
    np.testing.assert_allclose(weights.sum(),m+2)
    ratios = []
    print('n parent child_avg half_change defect ratio')
    for n in range(1,count+1):
        pieces = [grid(logs,j,h,d) for j in range(2*n-1,2*n+3)]
        x = np.concatenate([r+i-1 if i==0 else r[1:]+i-1 for i,(r,v) in enumerate(pieces)])
        y = np.concatenate([v if i==0 else v[1:] for i,(r,v) in enumerate(pieces)])
        assert np.all(np.diff(x)>=0)
        child = [samples(*pair)[0] for pair in pieces[1:3]]
        avg = sum(map(low,child))/2
        mixed = []
        for i in range(2):
            offsets = np.arange(-2,3)/2+i
            t = np.unique(np.clip(np.concatenate([x-u for u in offsets]),0,1))
            v = sum(w*np.interp(t+u,x,y) for w,u in zip(weights,offsets))
            mixed.append(samples(t,v))
        (l,_,pl,_),(r,_,_,pr) = mixed
        parent,share,*_ = samples(*grid(logs,n,2*h,2*d))
        for f,a,b in [(parent,l,r),(share,pl,pr)]:
            np.testing.assert_allclose(2*f[[0,2,3]],[a[0]+b[0],a[1]-b[1],a[2]+b[2]],
                                       atol=1e-6,rtol=1e-7)
        change = (half(l)+half(r))/2-avg
        loss = abs(l[0]-r[0])**2/4+abs(l[1]+r[1])**2/2
        np.testing.assert_allclose(low(parent)-avg,change-loss,atol=1e-6,rtol=1e-7)
        ratios.append(low(parent)/avg)
        if n in (1,3,7,10,15,21):
            print(n,*(f'{a:.7f}' for a in (low(parent),avg,change,loss,ratios[-1])))
    print('Increases',np.flatnonzero(np.array(ratios)>1)+1)
    print('Ratio range',min(ratios),max(ratios),'weight sum',m+2)


if __name__ == '__main__':
    d = 1/(2*math.pi)
    limit = math.ceil(math.exp(48*2*d))
    logs = prime_logs(limit)
    check(logs,d,21,limit)
    check(logs,2*d,10,limit)
