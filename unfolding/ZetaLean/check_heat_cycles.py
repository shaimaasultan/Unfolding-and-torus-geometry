"""Integer pi cycles and a Gaussian heat test. No special zeta functions or zero table."""
import csv
from pathlib import Path
import mpmath as mp


def height(n, order):
    c = mp.cot(mp.pi*n/(2*order))
    return c*(c+1)


def build_test(nodes, modes, cutoff):
    # Integrate in u = log x. Each +/- k pair has heat energy (k*pi)^2/pi.
    xs, ws = mp.gauss_quadrature(nodes, "legendre")
    terms = []
    for x, w in zip(xs, ws):
        u = (x+1)*cutoff/2
        b = mp.pi*mp.exp(u)
        heat = 2*mp.fsum(mp.exp(-b*k*k) for k in range(1, modes+1))
        terms.append((u/2, w*cutoff/2*mp.exp(u/4)*heat))

    def residual(t):
        return (t*t+mp.mpf('0.25'))*mp.fsum(w*mp.cos(t*v) for v,w in terms)-1
    return residual


def brackets(test, order):
    prev = None
    for n in range(order-1, 0, -1):
        t = height(n, order)
        if t < 10:
            continue
        if t > 65:
            break
        y = test(t)
        if y == 0:
            raise ArithmeticError("Grid value rounded to zero. Increase precision.")
        if prev is not None and y*prev < 0:
            yield n
        prev = y


def direct_score(t):
    """Cross-check both halves of the Mellin integral without reciprocal folding."""
    s = mp.mpf('0.5')+1j*t
    def integrand(u):
        x = mp.exp(u)
        b = mp.pi*x
        # Bound the first omitted exponential by exp(-210).
        kmax = int(mp.sqrt(210/b))
        h = 2*mp.fsum(mp.exp(-b*k*k) for k in range(1,kmax+1))
        if u < 0:
            h += 1-1/mp.sqrt(x)
        return mp.exp(u*s/2)*h
    # The two one-sided values at u=0 coincide.
    return s*(1-s)/2*mp.quad(integrand, [-4,-2,0,2,4])


def refine(test, n, order, steps):
    start = test(height(n, order))
    assert start*test(height(n+1, order)) < 0
    for _ in range(steps):
        n, order = 2*n, 2*order
        y = test(height(n+1, order))
        if y == 0:
            raise ArithmeticError("Midpoint rounded to zero. Increase precision.")
        if y*start > 0:
            n += 1
    return 2*n+1, 2*order


if __name__ == '__main__':
    mp.mp.dps = 65
    test = build_test(112, 7, 4)
    for m in (5, 11, 23, 47):
        order = m*(m+1)
        cells = list(brackets(test, order))
        print(m, order, len(cells), flush=True)
    pairs = [(n, *refine(test, n, order, 90)) for n in cells]
    mp.mp.dps = 80
    check = build_test(152, 9, 5)
    assert cells == list(brackets(check, order))
    with mp.workdps(55):
        for t in (height(1,3), height(cells[0],order)):
            score = 1+check(t)
            discrepancy = abs(direct_score(t)-score)
            print("Two-sided check", mp.nstr(t,12), mp.nstr(score,18), mp.nstr(discrepancy,5))
            assert discrepancy < mp.mpf('1e-45')
    rows = []
    for n,p,q in pairs:
        t = height(p,q)
        lo, hi = check(height(p-1,q)), check(height(p+1,q))
        assert lo*hi < 0 and n*q < p*order < (n+1)*q
        error = abs(check(t))
        assert error < mp.mpf('1e-25')
        rows.append([n,order,p,q,mp.nstr(t,34),mp.nstr(error,8),mp.nstr(lo,8),mp.nstr(hi,8)])
        print(n, mp.nstr(t,20), mp.nstr(error,6))
    with Path(__file__).with_name('heat_candidates.csv').open('w',newline='',encoding='utf8') as f:
        writer = csv.writer(f)
        writer.writerow(['index','order','mid_index','mid_order','height','abs_score_minus_one',
                         'residual_at_index_minus_one','residual_at_index_plus_one'])
        writer.writerows(rows)
