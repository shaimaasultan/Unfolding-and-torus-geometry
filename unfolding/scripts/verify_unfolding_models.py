"""Independent numerical checks for the formal unfolding note.

These checks supplement the analytic proofs; they do not prove global claims.
"""
import cmath
import math
import random

checks = 0


def close(actual, expected, *, tolerance=2e-10):
    global checks
    assert abs(actual-expected) <= tolerance*max(1, abs(actual), abs(expected)), (actual, expected)
    checks += 1


def h(s):
    return s*math.log(s)/math.pi


def solve_h(target):
    lo, hi = 1., max(2., target*math.pi+2)
    for _ in range(100):
        m = (lo+hi)/2
        if h(m) < target:
            lo = m
        else:
            hi = m
    return (lo+hi)/2


def original(a, b, s, sigma=-1):
    return math.e*(a+1j*b)+cmath.exp(math.pi-sigma*b*h(s)+sigma*1j*a*h(s))


def revised(a, b, s):
    q = a*h(s)
    return math.e*(a+1j*b)+cmath.exp(math.pi+b*math.sin(q)-1j*q)


rng = random.Random(20261205)
for _ in range(140):
    a, b, s = rng.uniform(-10, 10), rng.uniform(-4, 4), rng.uniform(.02, 4)
    w = a+1j*b
    for sigma in (-1, 1):
        direct = math.e*w+math.exp(math.pi)*cmath.exp(sigma*1j*w*h(s))
        close(original(a, b, s, sigma), direct)
    close(original(a, b, 1), math.e*w+math.exp(math.pi))
    close(revised(a, b, 1), math.e*w+math.exp(math.pi))
    # Check that both coordinates of a complex preimage matter.
    displacement = original(a, b, s)-math.e*w
    close(abs(displacement), math.exp(math.pi+b*h(s)))

close(h(1), 0)
close(h(math.exp(math.pi)), math.exp(math.pi))
assert h(30) > 30 and h(10) < 10
checks += 1

for a in (-9., -2.5, .4, 1., 9.):
    for b in (-2., 0., .5, 1., 2., 3., 4.):
        for k in range(5):
            s = solve_h(2*math.pi*k/abs(a))
            close(abs(a)*h(s), 2*math.pi*k)
            close(revised(a, b, s), revised(a, b, 1))

for b in (-1., .5, 1., 3.):
    a, s0 = 9., math.pi
    s1 = solve_h(h(s0)+2*math.pi/a)
    c = math.e*(a+1j*b)
    close((original(a,b,s1)-c)/(original(a,b,s0)-c), math.exp(2*math.pi*b/a))
    normalized = c+math.exp(b*(h(s0)-h(s1)))*(original(a,b,s1)-c)
    close(normalized, original(a,b,s0))
    assert abs(original(a,b,s1)-original(a,b,s0)) > .1
    checks += 1

close(original(9,2,.1,1), complex(45.63750541298823,-10.983740660419329))
close(original(9,2,.1,-1), complex(40.257288120527,17.684340001649))
close(original(9,1,math.pi), complex(-21.979138973495026,58.64748540495703))

# Integer-column row alignment and its continuous-column counterexample.
for k in range(1, 4):
    s = solve_h(k*math.pi)
    for a in range(-5, 6):
        for b in (0., .3, 1.):
            close(original(a,b,s).imag, math.e*b, tolerance=2e-9)
    H = 2*math.pi*k
    s = solve_h(H)
    a = math.pi/H
    close(revised(a,0,s)-math.e*a, -math.exp(math.pi))
    assert abs(revised(a,0,s)-revised(a,0,1)) > 40
    checks += 1

# Principal logarithmic wrapping, deliberately away from branch cuts.
for _ in range(80):
    t = rng.uniform(-20,20)
    if abs(abs(cmath.phase(cmath.exp(-1j*t)))-math.pi) < 1e-7:
        continue
    n = math.floor((t+math.pi)/(2*math.pi))
    direct = cmath.exp(-1j*cmath.log(cmath.exp(-1j*t)))
    close(direct, math.exp(2*math.pi*n-t))
    assert math.exp(-math.pi) < direct.real <= math.exp(math.pi)
    checks += 1

for T in (-7, 0, 1, 7):
    for n in range(2, 20):
        direct = (-1)**n*(-1)**n-1+T*sum((-1)**j*(-1)**j for j in range(2,n))
        close(direct,T*(n-2))

# Polar closed-curve regularity and the sufficient torus-lift condition.
for b in (-2.,0.,.55,1.5):
    major = math.exp(abs(b))+1  # dimensionless r0=1
    for j in range(70):
        u = 2*math.pi*j/70
        rho = math.exp(b*math.sin(u))
        rp = b*math.cos(u)*rho
        cylindrical_radius = major+rho*math.cos(u)
        assert cylindrical_radius > 0
        assert cylindrical_radius**2*(rp**2+rho**2) > 0
        checks += 2

print(f'{checks} numerical checks passed.')
print('Verified signs, initial positions, h crossover, returns, spirals, row alignment,')
print('continuous-grid counterexamples, wrapping, finite sums, and torus regularity.')
