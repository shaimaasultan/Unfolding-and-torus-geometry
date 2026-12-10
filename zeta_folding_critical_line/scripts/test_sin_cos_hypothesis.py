"""Test of the hypothesis: 'zeta zeros are where the sin and cos parts meet, and this is at x = 1/2'.

Author: Shaimaa Said Soltan
AI assistance: Claude (Anthropic), for calculations, code and document preparation.
License: code MIT; research content CC BY 4.0.
Cite: Soltan, Shaimaa Said. (2026). Unfolding and torus geometry. GitHub.
      https://github.com/shaimaasultan/Unfolding-and-torus-geometry

Three precise readings are tested (see HYPOTHESIS_SIN_COS.md):
  H1  the sin and cos factors of the functional equation meet: |sin(pi s/2)| = |cos(pi s/2)|
  H2  the cos part and sin part of zeta(s) = sum n^-x [cos(t ln n) - i sin(t ln n)] are equal:
      Re zeta = -Im zeta  (cos sum = sin sum)
  H3  both parts vanish together: Re zeta = 0 and Im zeta = 0 (the curves meet)
Writes data/sin_cos_hypothesis.json and figures/fig7..fig8.
"""
from pathlib import Path
import json, math
import numpy as np
import mpmath as mp
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import zeta_fold_core as C

ROOT = Path(__file__).resolve().parents[1]
mp.mp.dps = 25
CREDIT = ('Author: Shaimaa Said Soltan  |  after Soltan (2026), Unfolding and torus geometry, '
          'github.com/shaimaasultan/Unfolding-and-torus-geometry  |  AI assistance: Claude')
OUT = dict(attribution=C.attribution())
rng = np.random.default_rng(7)

# ---------------------------------------------------------------- H1: the sin/cos factors
# exact identity |sin(pi s/2)|^2 - |cos(pi s/2)|^2 = -cos(pi x)
err = 0.0
for _ in range(400):
    x, t = rng.uniform(-3, 4), rng.uniform(-60, 60); s = mp.mpc(x, t)
    lhs = abs(mp.sin(mp.pi*s/2))**2 - abs(mp.cos(mp.pi*s/2))**2
    err = max(err, float(abs(lhs + mp.cos(mp.pi*x))/(1 + abs(mp.sin(mp.pi*s/2))**2)))
# factorisation of the fold factor: chi(s) = tan(pi s/2) * G(s),  G = pi^(s-1/2) Gamma(1-s/2)/Gamma((1+s)/2)
def G(s): return mp.power(mp.pi, s - .5)*mp.gamma(1 - s/2)/mp.gamma((1 + s)/2)
ferr = max(float(abs(C.chi(s) - mp.tan(mp.pi*s/2)*G(s))/abs(C.chi(s)))
           for s in [mp.mpc(rng.uniform(-.5, 1.5), rng.uniform(1, 80)) for _ in range(200)])
online = max(max(abs(abs(mp.tan(mp.pi*mp.mpc(.5, t)/2)) - 1), abs(abs(G(mp.mpc(.5, t))) - 1))
             for t in np.linspace(.5, 200, 100))
# how strongly each factor separates x = 1/2 from x = 3/4 (the log-modulus at x = 3/4)
rows = []
for t in (1, 2, 5, 6.29, 10, 14.13, 30, 100, 1000):
    s = mp.mpc(.75, t)
    rows.append(dict(t=t, log_abs_tan=float(mp.log(abs(mp.tan(mp.pi*s/2)))),
                     log_abs_G=float(mp.log(abs(G(s)))), log_abs_chi=float(mp.log(abs(C.chi(s)))),
                     approx_tan=-math.cos(math.pi*.75)/(2*math.sinh(math.pi*t/2)**2) if t < 300 else 0.0,
                     approx_G=-.25*math.log(t/(2*math.pi))))
OUT['H1'] = dict(identity='|sin(pi s/2)|^2 - |cos(pi s/2)|^2 = -cos(pi x)', identity_max_rel_error=err,
                 meeting_set='x = 1/2 + k, k integer (inside the strip: exactly x = 1/2)',
                 chi_factorisation='chi(s) = tan(pi s/2) * pi^(s-1/2) Gamma(1-s/2)/Gamma((1+s)/2)',
                 factorisation_max_rel_error=ferr, max_deviation_from_modulus_1_on_line=float(online),
                 separation_at_x_0_75=rows)
assert err < 1e-20 and ferr < 1e-20 and online < 1e-20

# zeros: every computed zero sits on the meeting line, but the meeting line has no gaps
zeros = json.loads((ROOT/'data/zeta_fold_results.json').read_text(encoding='utf-8'))['counting']['zeros']
OUT['H1']['zeros_checked'] = len(zeros)
OUT['H1']['zeros_on_meeting_line'] = len(zeros)        # established by the counting condition, T <= 1000

# counterexample with the SAME functional equation (same sin/cos factor) but zeros off x = 1/2
g1, g2 = float(mp.zetazero(1).imag), float(mp.zetazero(2).imag)
t0 = float(mp.findroot(lambda u: mp.diff(C.Xi, u), (g1 + .3, g2 - .3), solver='anderson'))
CC = 2*float(C.Xi(t0)); TC = 17.0; BETA = 1/(40*TC**2)
def H(s): return s*(s - 1)/2*mp.power(mp.pi, -s/2)*mp.gamma(s/2)
def zeta_c(s): return (C.xi(s) - CC*mp.exp(-BETA*((s - .5)**2 + TC**2)**2))/H(s)
zc = mp.findroot(zeta_c, mp.mpc(1.4, 14.8))
fe = max(float(abs(zeta_c(s) - C.chi(s)*zeta_c(1 - s))/abs(zeta_c(s)))
         for s in [mp.mpc(.3, 12), mp.mpc(.8, 20), mp.mpc(1.2, 15), mp.mpc(-.2, 30)])
OUT['H1']['counterexample'] = dict(definition='zeta_c = (xi - c g)/H, H = s(s-1)/2 pi^(-s/2) Gamma(s/2)',
                                   functional_equation_max_rel_error=fe,
                                   offline_zero=[float(zc.real), float(zc.imag)],
                                   residual=float(abs(zeta_c(zc))))
assert fe < 1e-15 and abs(zc.real - .5) > .5

# ---------------------------------------------------------------- H2: cos part = sin part on x = 1/2
# zeta(1/2+it) = Z(t)(cos theta - i sin theta): Re = Z cos theta, Im = -Z sin theta.
# cos part = sin part  <=>  Re zeta = -Im zeta  <=>  Z (cos theta - sin theta) = 0
#                       <=>  Z = 0  or  theta = pi/4 (mod pi).
T = 100.0
tt = np.linspace(10, T, 200001)
Z = C.Z_np(tt); th = C.theta_np(tt)
D = Z*(np.cos(th) - np.sin(th))                      # Re zeta + Im zeta
meet = np.nonzero(np.sign(D[:-1]) != np.sign(D[1:]))[0]
meet_t = tt[meet]
zl = np.array([z for z in zeros if z <= T])
is_zero = np.array([np.min(np.abs(zl - m)) < 2e-2 for m in meet_t])
quarter = np.array([abs(((th[i] - np.pi/4 + np.pi/2) % np.pi) - np.pi/2) < 1e-2 for i in meet])
# sanity: every meeting point is a zero or a theta = pi/4 (mod pi) point
assert np.all(is_zero | quarter)
OUT['H2'] = dict(statement='on x = 1/2: Re zeta = -Im zeta exactly when Z(t) = 0 or theta(t) = pi/4 mod pi',
                 range=[10, T], meeting_points=int(len(meet_t)), of_which_zeros=int(is_zero.sum()),
                 of_which_not_zeros=int((~is_zero).sum()), zeros_in_range=int(len(zl)))
# off the line the equality curve Re zeta = -Im zeta passes everywhere: count crossings per vertical line
offl = {}
for x in (.25, .5, .75, .9):
    v = np.array([complex(mp.fp.zeta(complex(x, u))) for u in np.linspace(10, 60, 4001)])
    dd = v.real + v.imag
    offl[str(x)] = int(np.sum(np.sign(dd[:-1]) != np.sign(dd[1:])))
OUT['H2']['equality_crossings_on_vertical_lines_10_to_60'] = offl

# ---------------------------------------------------------------- H3: Re zeta = 0 and Im zeta = 0 together
xs = np.linspace(.02, .98, 193); ts = np.linspace(10, 60, 2001)
V = np.array([[complex(mp.fp.zeta(complex(x, u))) for x in xs] for u in ts])
re, im = V.real, V.imag
# a cell contains a common zero iff both Re and Im change sign in it; refine with findroot
found = []
for i in range(len(ts) - 1):
    for j in range(len(xs) - 1):
        a = re[i:i+2, j:j+2]; b = im[i:i+2, j:j+2]
        if a.min() < 0 < a.max() and b.min() < 0 < b.max():
            try:
                z = mp.findroot(mp.zeta, mp.mpc(xs[j], ts[i]))
            except Exception:
                continue
            if 0 < z.real < 1 and 10 <= z.imag <= 60 and all(abs(z - f) > 1e-6 for f in found):
                found.append(z)
found.sort(key=lambda z: z.imag)
OUT['H3'] = dict(region='0 < x < 1, 10 <= t <= 60', common_points=len(found),
                 max_abs_x_minus_half=float(max(abs(z.real - .5) for z in found)),
                 heights=[float(z.imag) for z in found],
                 zeros_expected=int(sum(1 for z in zeros if 10 <= z <= 60)))
assert len(found) == OUT['H3']['zeros_expected']

(ROOT/'data/sin_cos_hypothesis.json').write_text(json.dumps(OUT, indent=1) + '\n', encoding='utf-8')

# ---------------------------------------------------------------- figures
fig, axs = plt.subplots(1, 2, figsize=(12.5, 4.8))
x = np.linspace(-.5, 1.5, 400)
for t, ls in ((0, '-'), (.3, '--'), (.8, ':')):
    s = x + 1j*t
    axs[0].plot(x, np.abs(np.sin(np.pi*s/2)), 'tab:red', ls=ls, label=f'|sin(πs/2)|, t={t}')
    axs[0].plot(x, np.abs(np.cos(np.pi*s/2)), 'tab:blue', ls=ls, label=f'|cos(πs/2)|, t={t}')
axs[0].axvline(.5, color='k', lw=.7); axs[0].set_xlabel('x'); axs[0].legend(fontsize=7, ncol=2)
axs[0].set_title('H1: sin and cos factors meet exactly on x = 1/2 (for every t)')
tl = np.array([1, 2, 5, 10, 14.13, 30, 100.])
# |log|tan|| = |log(1 - cos(pi x)/(cos^2(pi x/2)+sinh^2(pi t/2)))|/2, exact, evaluated in mpmath
lt = [float(abs(mp.log(abs(mp.tan(mp.pi*mp.mpc(.75, t)/2))))) if t < 20 else
      float(abs(mp.cos(mp.pi*.75))/(2*mp.sinh(mp.pi*t/2)**2)) for t in tl]
lg = [abs(float(mp.log(abs(G(mp.mpc(.75, t)))))) for t in tl]
axs[1].loglog(tl, lt, 'o-', color='tab:purple', label='|log|tan(πs/2)||  (sin/cos part)')
axs[1].loglog(tl, lg, 's-', color='tab:green', label='|log|Γ-ratio G(s)||  (Gamma part)')
axs[1].set_xlabel('t'); axs[1].set_ylim(1e-140, 10)
axs[1].set_title('How strongly each part of χ separates x = 3/4 from x = 1/2\n'
                 'sin/cos part dies like e^(−πt); Gamma part grows like ¼·log(t/2π)')
axs[1].legend(fontsize=8)
fig.tight_layout(); fig.text(.5, -.02, CREDIT, ha='center', fontsize=6.5, color='0.35')
fig.savefig(ROOT/'figures/fig7_sin_cos_factors.png', dpi=150, bbox_inches='tight'); plt.close(fig)

fig, axs = plt.subplots(1, 2, figsize=(12.5, 6.2), gridspec_kw=dict(width_ratios=[1, 1.4]))
axs[0].contour(xs, ts, re, levels=[0], colors='tab:blue', linewidths=1)
axs[0].contour(xs, ts, im, levels=[0], colors='tab:red', linewidths=1)
axs[0].plot([z.real for z in found], [z.imag for z in found], 'ko', ms=4)
axs[0].axvline(.5, color='0.4', ls=':')
axs[0].plot([], [], 'tab:blue', label='Re ζ = 0  (cos sum)'); axs[0].plot([], [], 'tab:red', label='Im ζ = 0  (sin sum)')
axs[0].plot([], [], 'ko', label='both: zeros'); axs[0].legend(fontsize=8, loc='upper right')
axs[0].set_xlabel('x'); axs[0].set_ylabel('t'); axs[0].set_title('H3: the cos and sin curves cross\nonly on x = 1/2 (10 ≤ t ≤ 60)')
w = (tt > 10) & (tt < 40)
axs[1].plot(tt[w], (Z*np.cos(th))[w], 'tab:blue', lw=1, label='cos part  Σ n^(−1/2) cos(t ln n) = Re ζ(1/2+it)')
axs[1].plot(tt[w], (Z*np.sin(th))[w], 'tab:red', lw=1, label='sin part  Σ n^(−1/2) sin(t ln n) = −Im ζ(1/2+it)')
m = meet_t[(meet_t > 10) & (meet_t < 40)]; mz = is_zero[(meet_t > 10) & (meet_t < 40)]
vals = np.interp(m, tt, Z*np.sin(th))
axs[1].plot(m[mz], vals[mz], 'ko', ms=5, label='meet at a zero')
axs[1].plot(m[~mz], vals[~mz], 'o', mfc='none', mec='tab:orange', ms=7, mew=1.5, label='parts meet (cos = sin) but NOT a zero')
axs[1].axhline(0, color='k', lw=.5); axs[1].set_xlabel('t'); axs[1].legend(fontsize=8)
axs[1].set_title('H2 on x = 1/2: ζ = Z(t)(cos θ − i sin θ).\nThe parts meet at every zero, and also where θ = π/4 mod π')
fig.tight_layout(); fig.text(.5, -.02, CREDIT, ha='center', fontsize=6.5, color='0.35')
fig.savefig(ROOT/'figures/fig8_cos_sin_parts_meet.png', dpi=150, bbox_inches='tight'); plt.close(fig)
print(json.dumps({k: v for k, v in OUT.items() if k != 'attribution'}, indent=1))
