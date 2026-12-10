"""Test: the trajectory of Z = e(A+iB) + exp(pi + B sin(Ah)) exp(-iAh) loops around the torus and
meets the teal x = 0 and x = 1/2 lines ONLY when it finishes a closed cycle, depending on A.

Author: Shaimaa Said Soltan
AI assistance: Claude (Anthropic), for calculations, code and document preparation.
License: code MIT; research content CC BY 4.0.
Cite: Soltan, Shaimaa Said. (2026). Unfolding and torus geometry. GitHub.
      https://github.com/shaimaasultan/Unfolding-and-torus-geometry

The trajectory (Soltan, geogebra_original_formula_torus.ggb; only read here):
  h = S ln S / pi (revolution angle), q = A h (meridian angle), torus height -sin q.
  On the flat torus this is the straight line q = A h.
Closed cycles:
  planar cycle  q in 2pi Z   (Z itself returns: it is 2pi-periodic in q; the point is on the outer equator)
  revolution    h in 2pi Z
  full closure  both         (the torus point returns to its start; needs A rational)
Teal lines (Soltan, Section 17.3, model elliptic torus tau = i 2^(-1/4), circular tube R = sqrt(1+sqrt2)):
  x = 0   : Re wp'(zeta) = 0        x = 1/2 : Re wp'(zeta) = 1/2,   zeta = a + b tau.
  Matched by angle: a = h / 2pi,  model meridian angle u_m = -q (same height sign), u_m = 2 atan(K tan pi b).
Writes data/closed_cycle_hypothesis.json, figures/fig11, fig12.
"""
from pathlib import Path
import warnings; warnings.filterwarnings("ignore", category=RuntimeWarning)
import json, math
from fractions import Fraction
import numpy as np
import mpmath as mp
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import zeta_fold_core as C

ROOT = Path(__file__).resolve().parents[1]
CREDIT = ('Author: Shaimaa Said Soltan  |  after Soltan (2026), Unfolding and torus geometry, '
          'github.com/shaimaasultan/Unfolding-and-torus-geometry  |  AI assistance: Claude')
mp.mp.dps = 25
TAU = 2*math.pi

# ------------------------------------------------------------------ model torus, wp'
tI = mp.power(2, -mp.mpf(1)/4); Rm = mp.sqrt(1 + mp.sqrt(2)); K = float(mp.sqrt((Rm + 1)/(Rm - 1)))
q_ = mp.exp(-mp.pi*tI); th2, th3, th4 = [mp.jtheta(j, 0, q_)**4 for j in (2, 3, 4)]
e1 = mp.pi**2*(th3 + th4)/3; e2 = mp.pi**2*(th2 - th4)/3; e3 = -mp.pi**2*(th2 + th3)/3
d = mp.sqrt(e1 - e3); m = (e2 - e3)/(e1 - e3); tau = 1j*float(tI)


def wpp_mp(a, b):
    z = mp.mpc(a, 0) + b*mp.mpc(0, tI)
    s = mp.ellipfun('sn', d*z, m); c = mp.ellipfun('cn', d*z, m); n = mp.ellipfun('dn', d*z, m)
    return complex(-2*d**3*c*n/s**3)


def wpp_np(a, b):
    """wp'(z) = -2 sum_m sum_n (z - n - m tau)^-3 = -2 pi^3 sum_m cos(pi w_m)/sin(pi w_m)^3, w_m = z - m tau
    (rows summed exactly; exponential convergence in m; checked against mpmath below)."""
    z = (np.mod(np.asarray(a, float) + .5, 1) - .5) + 1j*(np.mod(np.asarray(b, float) + .5, 1) - .5)*tau.imag
    out = np.zeros(z.shape, complex)
    for mm in range(-14, 15):
        w = math.pi*(z - mm*tau); out += np.cos(w)/np.sin(w)**3
    return -2*math.pi**3*out


rng = np.random.default_rng(3); chk = rng.uniform(0, 1, (40, 2))
lat_err = max(abs(wpp_np(np.array([a]), np.array([b]))[0] - wpp_mp(a, b))/abs(wpp_mp(a, b)) for a, b in chk)
assert lat_err < 1e-10, lat_err


def model_ab(h, A):
    """flat-torus coordinates of the trajectory point at revolution angle h."""
    um = -A*h
    b = np.arctan2(np.sin(um/2), K*np.cos(um/2))/math.pi
    return np.mod(h/TAU, 1), np.mod(b, 1)


def crossings(A, c, hmax, n=None):
    """all h in (0, hmax] where Re wp'(trajectory) = c; passages through the pole (|wp'| -> inf) excluded."""
    n = n or int(4000*max(1, abs(A))*hmax/TAU)
    h = np.linspace(1e-9, hmax, n); a, b = model_ab(h, A); w = wpp_np(a, b); f = w.real - c
    out = []
    for k in np.nonzero(np.sign(f[:-1])*np.sign(f[1:]) < 0)[0]:
        if max(abs(w[k]), abs(w[k + 1])) > 400: continue          # sign flip through the pole, not a crossing
        lo, hi = h[k], h[k + 1]
        g = lambda x: wpp_mp(*[float(v[0]) for v in model_ab(np.array([float(x)]), A)]).real - c
        flo, fhi = g(lo), g(hi)
        if flo*fhi > 0: raise RuntimeError((A, c, lo, hi, flo, fhi))
        for _ in range(60):
            mid = .5*(lo + hi); fm = g(mid)
            if fm == 0: lo = hi = mid; break
            if (fm > 0) == (flo > 0): lo, flo = mid, fm
            else: hi = mid
        r = .5*(lo + hi); lo, hi = h[k], h[k + 1]
        wr = wpp_mp(*[float(v[0]) for v in model_ab(np.array([r]), A)])
        assert lo - 1e-9 <= r <= hi + 1e-9 and abs(wr.real - c) < 1e-7*(1 + abs(wr)), (A, c, r, wr)
        if not out or r - out[-1] > 1e-9: out.append(r)
    return out


def closure_kind(h, A, tol=1e-6):
    tube = abs(((A*h)/TAU + .5) % 1 - .5) < tol/TAU*max(1, abs(A))
    half = abs((h/math.pi + .5) % 1 - .5) < tol/math.pi
    return 'planar' if tube else 'half' if half else None


# exact fact: on the meridian circles a = 0 and a = 1/2 (h in pi Z) wp' is purely imaginary (rectangular lattice),
# so the x = 0 teal set contains both whole circles.
mer = max(abs(wpp_mp(a, b).real)/(1 + abs(wpp_mp(a, b))) for a in (0., .5) for b in np.linspace(.03, .97, 25))
assert mer < 1e-20, mer
# on the outer and inner equators (b = 0, 1/2) wp' is real: x = 0 there only at the half periods, x = 1/2 at one point each
eq = max(abs(wpp_mp(a, b).imag)/(1 + abs(wpp_mp(a, b))) for b in (0., .5) for a in np.linspace(.03, .97, 25))
assert eq < 1e-20, eq


# ------------------------------------------------------------------ the test over many A
H_USER = 20*math.log(20)/math.pi                                   # the file's slider S in [1, 20]
cases = [('1', 1), ('2', 2), ('3', 3), ('4', 4), ('5', 5), ('1/2', .5), ('3/2', 1.5), ('5/2', 2.5), ('2/3', 2/3),
         ('sqrt 2', math.sqrt(2)), ('golden', (1 + math.sqrt(5))/2), ('pi', math.pi)]
results = []
for name, A in cases:
    fr = Fraction(A).limit_denominator(12) if abs(Fraction(A).limit_denominator(12) - A) < 1e-12 else None
    revs = fr.denominator if fr else 3                             # one full closure, or 3 revolutions
    hmax = TAU*revs
    row = dict(A=name, value=A, rational=bool(fr), full_closure_after_revolutions=fr.denominator if fr else None,
               planar_cycles_per_revolution=abs(A), h_range=[0, hmax])
    for c, lab in ((0., 'x=0'), (.5, 'x=1/2')):
        cr = crossings(A, c, hmax)
        kinds = [closure_kind(x, A) for x in cr]
        row[lab] = dict(crossings=len(cr), crossings_at_any_closure=sum(k is not None for k in kinds),
                        at_half_revolution_h_in_pi_Z=sum(k == 'half' for k in kinds),
                        at_planar_cycle_closure_q_in_2pi_Z=sum(k == 'planar' for k in kinds),
                        mid_cycle=sum(k is None for k in kinds),
                        first_crossings_h=[round(x, 5) for x in cr[:12]],
                        first_crossings_q_over_2pi=[round(A*x/TAU, 4) for x in cr[:12]])
    # the fold point zeta = 1/2 (wp' = 0, an x = 0 point on the outer equator) reached at a planar closure?
    row['planar_closures_hit_x0_fold_point_1/2'] = bool(fr and fr.numerator % 2 == 0)
    row['user_slider_range'] = dict(h_max=H_USER, x0=len(crossings(A, 0., H_USER)), xhalf=len(crossings(A, .5, H_USER)),
                                    planar_cycles=math.floor(abs(A)*H_USER/TAU))
    results.append(row); print(name, {k: (row[k]['crossings'], row[k]['at_half_revolution_h_in_pi_Z'], row[k]['at_planar_cycle_closure_q_in_2pi_Z'], row[k]['mid_cycle']) for k in ('x=0', 'x=1/2')})

# fold point check: A even integer passes through zeta = 1/2 at h = pi
for A in (2, 4):
    a, b = model_ab(np.array([math.pi]), A); assert abs(wpp_mp(float(a[0]), float(b[0]))) < 1e-8
# the start / full-closure point is the pole O of wp'
a0, b0 = model_ab(np.array([TAU]), 3.); assert abs(wpp_np(a0 + 1e-4, b0)[0]) > 1e9

OUT = dict(C.attribution(), trajectory='Z = e(A+iB) + exp(pi + B sin(Ah)) exp(-iAh), h = S ln S/pi, lift q = Ah, v = h',
           teal='Re wp\'(a + b tau) = 0 (x = 0) and = 1/2 (x = 1/2) on the model elliptic torus',
           matching='a = h/2pi, model meridian u_m = -q, u_m = 2 atan(K tan pi b)',
           lattice_sum_relative_error=float(lat_err), results=results,
           facts=dict(start_point='h = q = 0 is the pole O of wp\' (a = b = 0): every teal level Re wp\' = c runs into O',
                      planar_cycle='Z(q) is 2pi-periodic in q: it closes each time Ah passes 2pi k, at h = 2pi k/A',
                      full_closure='point returns to start after A = p/r revolutions r (never if A irrational)',
                      fold_point='planar closures pass the x = 0 fold point zeta = 1/2 iff the numerator p of A is even',
                      meridians="Re wp' = 0 on the whole meridian circles h = 0 and h = pi (max |Re|/(1+|wp'|) = %.1e): x = 0 contains them" % mer,
                      equators="wp' is real on the outer and inner equators (max |Im|/(1+|wp'|) = %.1e)" % eq))
(ROOT/'data/closed_cycle_hypothesis.json').write_text(json.dumps(OUT, indent=1) + '\n', encoding='utf-8')

# ------------------------------------------------------------------ figures
ga = np.linspace(0, 1, 361); gb = np.linspace(0, 1, 361); GA, GB = np.meshgrid(ga, gb)
W = wpp_np(GA, GB); Wr = np.where(np.abs(W) > 300, np.nan, W.real)
fig, axs = plt.subplots(2, 2, figsize=(12, 11))
for ax, (name, A) in zip(axs.ravel(), (('3', 3.), ('5', 5.), ('2', 2.), ('3/2', 1.5))):
    ax.contour(GA, GB, Wr, levels=[0], colors=['#d98c00'], linewidths=1.6)
    ax.contour(GA, GB, Wr, levels=[.5], colors=['teal'], linewidths=1.6)
    fr = Fraction(A).limit_denominator(12); hmax = TAU*fr.denominator
    h = np.linspace(0, hmax, 20000); a, b = model_ab(h, A)
    br = np.nonzero((np.abs(np.diff(a)) > .5) | (np.abs(np.diff(b)) > .5))[0] + 1
    for seg_a, seg_b in zip(np.split(a, br), np.split(b, br)): ax.plot(seg_a, seg_b, color='tab:blue', lw=1.2)
    for c, col in ((0., '#d98c00'), (.5, 'teal')):
        cr = np.array(crossings(A, c, hmax)); ca, cb = model_ab(cr, A); ax.plot(ca, cb, 'o', color=col, ms=5, mec='k', mew=.5)
    hk = TAU*np.arange(0, abs(A)*fr.denominator + 1)/abs(A); ka, kb = model_ab(hk, A)
    ax.plot(ka, kb, 's', color='k', ms=6, label='planar cycle closes (q = 2πk)')
    ax.plot([0, 1, 0, 1], [0, 0, 1, 1], '*', color='red', ms=14, label='start / full closure = pole O')
    ax.plot(.5, 0, 'D', color='#d98c00', ms=8, mec='k', label='x = 0 fold point ζ = 1/2')
    ax.set_xlim(0, 1); ax.set_ylim(0, 1); ax.set_xlabel('a = h / 2π  (revolution)'); ax.set_ylabel('b  (meridian, from q)')
    ax.set_title(f'A = {name}: orange x = 0, teal x = 1/2, blue = Z trajectory'); ax.legend(fontsize=7, loc='upper right')
fig.tight_layout(); fig.text(.5, -.01, CREDIT, ha='center', fontsize=7, color='0.35')
fig.savefig(ROOT/'figures/fig11_closed_cycle_flat_torus.png', dpi=140, bbox_inches='tight'); plt.close(fig)

fig, axs = plt.subplots(1, 2, figsize=(14, 4.8), sharey=True); xs = np.arange(len(results))
for ax, lab, col in ((axs[0], 'x=0', '#d98c00'), (axs[1], 'x=1/2', 'teal')):
    hv = np.array([r[lab]['at_half_revolution_h_in_pi_Z'] for r in results])
    pl = np.array([r[lab]['at_planar_cycle_closure_q_in_2pi_Z'] for r in results])
    mc = np.array([r[lab]['mid_cycle'] for r in results])
    ax.bar(xs, hv, color='0.35', label='at a half revolution h = kπ (meridians v = 0, π)')
    ax.bar(xs, pl, bottom=hv, color='red', label='at a planar-cycle closure q = 2πk')
    ax.bar(xs, mc, bottom=hv + pl, color=col, alpha=.75, label='mid-cycle (no closure)')
    ax.set_xticks(xs, [f'A={r["A"]}' for r in results], rotation=35); ax.set_title(f'Crossings of teal {lab.replace("x=", "x = ")}')
    ax.legend(fontsize=8)
axs[0].set_ylabel('crossings in one full closure (3 revolutions if A irrational)')
fig.tight_layout(); fig.text(.5, -.03, CREDIT, ha='center', fontsize=7, color='0.35')
fig.savefig(ROOT/'figures/fig12_crossings_vs_closures.png', dpi=140, bbox_inches='tight'); plt.close(fig)
print(json.dumps(dict(lattice_err=lat_err), indent=1))
