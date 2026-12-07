"""Numerical consistency checks for Section 18, independent finite differences.

Copyright (c) 2026 Shaimaa Said Soltan. MIT License.
"""
import math
import numpy as np

checks = 0


def close(x, y, tol=2e-7):
    global checks
    assert np.allclose(x, y, rtol=tol, atol=tol), (x, y)
    checks += 1


def b(t): return .3+.4*math.sin(.7*t)
def bd(t): return .28*math.cos(.7*t)
def r(t): return 3+.2*math.sin(.9*t)
def rd(t): return .18*math.cos(.9*t)


def surface(t, u, v):
    rho = math.exp(b(t)*math.sin(u))
    d = r(t)+rho*math.cos(u)
    return np.array([d*math.cos(v), d*math.sin(v), rho*math.sin(u)])


rng = np.random.default_rng(1806)
for t, u, v in rng.uniform([0, -8, -8], [10, 8, 8], (120, 3)):
    rho = math.exp(b(t)*math.sin(u))
    ru = rho*b(t)*math.cos(u); rt = rho*bd(t)*math.sin(u)
    e = rho*rho+ru*ru; g = (r(t)+rho*math.cos(u))**2
    vv = rd(t)**2+2*rd(t)*rt*math.cos(u)+rt*rt
    k = rd(t)*(ru*math.cos(u)-rho*math.sin(u))+rt*ru
    eps = 1e-5
    tt = (surface(t+eps,u,v)-surface(t-eps,u,v))/(2*eps)
    tu = (surface(t,u+eps,v)-surface(t,u-eps,v))/(2*eps)
    tv = (surface(t,u,v+eps)-surface(t,u,v-eps))/(2*eps)
    close(tu@tu,e); close(tv@tv,g); close(tu@tv,0)
    close(tt@tt,vv); close(tt@tu,k); close(tt@tv,0)
    c = 2
    metric = np.array([[-c*c+vv,k,0],[k,e,0],[0,0,g]])
    close(np.linalg.det(metric), e*g*(-c*c+vv-k*k/e), 1e-6)
    assert (np.linalg.eigvalsh(metric)[0]<0) == (vv-k*k/e<c*c)
    checks += 1
    delta = rng.normal(size=3)
    embedded_velocity = tt*delta[0]+tu*delta[1]+tv*delta[2]
    close(delta@metric@delta, embedded_velocity@embedded_velocity-c*c*delta[0]**2)
    assert r(t)>math.exp(abs(b(t)))
    checks += 1
    # Verify both angular seams without changing time.
    close(surface(t,u+2*math.pi,v),surface(t,u,v))
    close(surface(t,u,v+2*math.pi),surface(t,u,v))

for z in rng.normal(size=150)+1j*rng.normal(size=150):
    den = 1+abs(z)**2
    p = np.array([2*z.real/den,2*z.imag/den,(abs(z)**2-1)/den])
    close(p@p,1); close((p[0]+1j*p[1])/(1-p[2]),z)

def frame(a, b0, h):
    return math.e*(a+1j*b0)+math.exp(math.pi+b0*math.sin(a*h))*np.exp(-1j*a*h)

for n in (1,2,3):
    for p in (-2,0,1,4):
        for b0 in (-.7,0,.4):
            # Section 18 endpoint-return family; endpoint A=p/n, H=2pi*n.
            close(frame(p/n,b0,0),frame(p/n,b0,2*math.pi*n))
            rho = math.exp(b0*math.sin(2*math.pi*p))
            rr = math.exp(abs(b0))+.5
            start = np.array([rr+1,0,0])
            end = np.array([(rr+rho*math.cos(2*math.pi*p))*math.cos(2*math.pi*n),
                            (rr+rho*math.cos(2*math.pi*p))*math.sin(2*math.pi*n),
                            rho*math.sin(2*math.pi*p)])
            close(start,end)

# Example demonstrating endpoint return does not imply full time periodicity.
def q(t): return (1+.2*math.sin(2*math.pi*t))*2*math.pi*t
assert abs(np.exp(1j*q(.25))-np.exp(1j*q(1.25)))>.1
checks += 1

# Validate derivatives when A and B both move, using a nonlinear S clock.
for t in np.linspace(.1,4,80):
    def phase(t):
        s=1+t; h=s*math.log(s)/math.pi
        return (1+.2*math.sin(t))*h
    def logrho(t): return b(t)*math.sin(phase(t))
    h=(1+t)*math.log(1+t)/math.pi
    hd=(math.log(1+t)+1)/math.pi
    qd=.2*math.cos(t)*h+(1+.2*math.sin(t))*hd
    eps=1e-5
    close((phase(t+eps)-phase(t-eps))/(2*eps),qd)
    close((logrho(t+eps)-logrho(t-eps))/(2*eps),bd(t)*math.sin(phase(t))+b(t)*math.cos(phase(t))*qd)

print(f'{checks} Section 18 checks passed: evolving surfaces, seams, metrics, derivatives, returns and sphere map.')
