"""Track actual squared differences on the full prime sequence, in coarse units."""
import math
from collections import defaultdict
import numpy as np
from check_prime_cross import prime_logs, integrate_square
from check_prime_correlation import correlations


def split(logs, left, h, s):
    # Parent width 2s. All five functions are affine between these common knots.
    u = logs[(logs > left-2*s) & (logs < left+h+4*s)]
    v = u-left
    w = u*np.exp(-u/2)
    mass = np.r_[0., np.cumsum(w)]
    moment = np.r_[0., np.cumsum(v*w)]
    grid = np.unique(np.clip(np.r_[0.,h,*(v+j*s for j in range(-4,3))],0.,h))

    def P(x, width):
        a,b,c = (np.searchsorted(v, x+i*width) for i in (-1,0,1))
        return ((width-x)*(mass[b]-mass[a]) + (moment[b]-moment[a])
                + (width+x)*(mass[c]-mass[b]) - (moment[c]-moment[b]))/width**2

    def W(x,width):
        return (math.exp(width/2)*P(x,width)-P(x+width,width))/math.expm1(width/2)

    parent = W(grid,2*s)
    p = math.exp(s/2)
    weights = np.array([p,2*p+1,p+2,1])/(4*(p+1))
    fine = loss = 0.
    for j,wt in zip(range(-1,3),weights):
        child = W(grid+j*s,s)
        fine += wt*integrate_square(grid,child)/h
        loss += wt*integrate_square(grid,child-parent)/h
    return weights, fine, loss


def check(logs,n,depth):
    d = 1/(2*math.pi)
    h = 2*d
    _,_,_,bound,diag = correlations(logs,n,d)
    # Combine the offsets 0 and -d, including the original reciprocal weight.
    unit = math.expm1(d/2)**2/8
    offsets = {0: unit, -1: unit*math.exp(-d)}
    total = 0.
    for k in range(1,depth+1):
        s = d/2**k
        children = defaultdict(float)
        budget = step = 0.
        for i,weight in offsets.items():
            weights,fine,loss = split(logs,n*h+2*i*s,h,s)
            budget += weight*fine
            step += weight*loss
            for j,wt in zip(range(-1,3),weights):
                children[2*i+j] += weight*wt
        offsets = children
        total += step
        assert step >= 0
        assert abs(budget-total-bound) < 2e-6
        if k in (1,3,5,7):
            print(f'{n:2} {k} {budget:14.5f} {100*total/budget:13.8f} '
                  f'{budget-total:11.7f} {diag:11.7f}')


if __name__ == '__main__':
    logs = prime_logs(math.ceil(math.exp(30/math.pi)))
    print(' n k       budget/8     % removed    residual/8   diagonal')
    for n,k in ((6,7),(7,7),(16,5),(28,3)):
        check(logs,n,k)
