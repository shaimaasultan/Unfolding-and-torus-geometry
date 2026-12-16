"""Check actual endpoint mismatch and its signed correction in modes 0 and +/-1."""
import math
import numpy as np
from check_prime_error import modes, power, flank, grid, prime_logs
from check_prime_cross import integrate_square


def outgoing(logs,d,j):
    l = j*d
    u = logs[(logs>l-d)&(logs<l+3*d)]
    v = (u-l)/d
    w = u*np.exp(-u/2)/d
    mass = np.r_[0.,w.cumsum()]
    moment = np.r_[0.,(w*v).cumsum()]
    r = np.unique(np.clip(np.r_[0.,1.,*(v+s for s in (-2,-1,0,1))],0,1))
    def tent(x):
        a,b,c = (np.searchsorted(v,x+s) for s in (-1,0,1))
        return ((1-x)*(mass[b]-mass[a])+moment[b]-moment[a]
                +(1+x)*(mass[c]-mass[b])-moment[c]+moment[b])
    return r,math.exp(d/2)*tent(r)-tent(r+1)


def check(d,last):
    logs = prime_logs(math.ceil(math.exp((8*last+19)*d)))
    b = math.exp(-d/2)
    q = b**4
    pieces = {}
    recent = {}
    ratios = []
    for j in range(1,8*last+17):
        r,y = outgoing(logs,d,j)
        pieces[j] = modes((r,y),8)
        if j>4:
            x,z = recent.pop(j-4)
            t = np.union1d(x,r)
            left,right = np.interp(t,x,z),np.interp(t,r,y)
            inp = (right-q*left)/(1-q)
            E = lambda a: integrate_square(t,a)
            np.testing.assert_allclose(E(right),q*E(left)+(1-q)*E(inp)
                                      -q*(1-q)*E(left-inp),atol=1e-8,rtol=1e-8)
            if E(left)>1e-10:
                ratios.append(math.sqrt(E(right-q*left)/E(left)))
        recent[j] = r,y
    print("RMS gap / RMS earlier endpoint: min median max",np.percentile(ratios,[0,50,100]))
    print("n gap correction cross actual four_avg")
    def combine(x):
        mid = {s:sum(flank(x,s,d,1)) for s in (-4,-2,0,2)}
        return sum(flank(mid,0,2*d,2))
    ratios2 = []
    for n in range(1,last+1):
        v = {s:sum(pieces[8*n+s+j]*np.array([1,np.exp(-2j*np.pi*j/8)])
                   for j in range(8))/8 for s in range(-7,10)}
        gap,cor = {},{}
        for s in range(-6,4):
            gap[s] = (q*v[s-1]-v[s+3])/4
            cor[s] = ((b-q)*v[s-1]+(b-1)*(v[s]+v[s+1]+v[s+2]))/4
        g,c = combine(gap),combine(cor)
        actual = modes(grid(logs,n,8*d,4*d))
        np.testing.assert_allclose(g+c,actual,atol=2e-6,rtol=1e-7)
        cross = 2*(g[0]*c[0].conjugate()+2*g[1]*c[1].conjugate()).real
        budget = sum(power(modes(grid(logs,4*n+j,2*d,d))) for j in range(4))/4
        ratios2.append(2*(power(g)+power(c))/budget)
        print(n,*(f'{z:.7f}' for z in (power(g),power(c),cross,power(actual),budget)))


    print('max sufficient bound / budget',max(ratios2))


if __name__ == '__main__':
    check(1/(2*math.pi),10)
