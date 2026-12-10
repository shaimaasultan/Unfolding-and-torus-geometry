"""Test: do the model torus's meridian (cos) and parallel (sin) parts meet on the teal
x = 1/2 contour at the zeta zeros, with a rhythm of pi, 2pi or 3pi?

Author: Shaimaa Said Soltan
AI assistance: Claude (Anthropic), for calculations, code and document preparation.
License: code MIT; research content CC BY 4.0.
Cite: Soltan, Shaimaa Said. (2026). Unfolding and torus geometry. GitHub.
      https://github.com/shaimaasultan/Unfolding-and-torus-geometry

Model (Soltan, Sections 17.3, 21.5-21.7; re-implemented here, the research folder is only read):
  circular-tube torus r0 = 1, R = sqrt(1+sqrt 2), tau = i 2^(-1/4), Y = wp'(zeta), zeta = a + b tau.
  parallel (revolution) angle  v = 2 pi a                 -> the 'sin' part  sin v
  meridian (tube) angle        u = 2 atan(K tan(pi b))     -> the 'cos' part  cos u,  K = sqrt((R+1)/(R-1))
  torus point P = ((R + cos u) cos v, (R + cos u) sin v, sin u)
  teal x = 1/2 contour: wp'(zeta(T)) = 1/2 + iT  (the six fitted zeros Z1-Z6 lie on its branch 2).

The contour is followed CONTINUOUSLY (no reduction mod the lattice), so u and v are
unwrapped angles and their total turning can be measured.
Writes data/meridian_parallel_hypothesis.json and figures/fig9, fig10.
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
MODEL_DATA = Path(r'C:\Gravity\_repo\unfolding\data')          # read only
CREDIT = ('Author: Shaimaa Said Soltan  |  after Soltan (2026), Unfolding and torus geometry, '
          'github.com/shaimaasultan/Unfolding-and-torus-geometry  |  AI assistance: Claude')
mp.mp.dps = 30

# ---------------------------------------------------------------- the model's elliptic torus
tI = mp.power(2, -mp.mpf(1)/4); R = mp.sqrt(1 + mp.sqrt(2)); K = mp.sqrt((R + 1)/(R - 1))
q = mp.exp(-mp.pi*tI); th2, th3, th4 = [mp.jtheta(j, 0, q)**4 for j in (2, 3, 4)]
e1 = mp.pi**2*(th3 + th4)/3; e2 = mp.pi**2*(th2 - th4)/3; e3 = -mp.pi**2*(th2 + th3)/3
g2 = -4*(e1*e2 + e1*e3 + e2*e3); d = mp.sqrt(e1 - e3); m = (e2 - e3)/(e1 - e3)


def wp(z):
    s = mp.ellipfun('sn', d*z, m); c = mp.ellipfun('cn', d*z, m); n = mp.ellipfun('dn', d*z, m)
    return e3 + (e1 - e3)/s**2, -2*d**3*c*n/s**3


def angles(z):
    a = float(z.real); b = float(z.imag/tI)
    u = 2*math.atan2(float(K)*math.sin(math.pi*b), math.cos(math.pi*b))   # continuous in b
    return a, b, u, 2*math.pi*a


# ---------------------------------------------------------------- continuation along the contour
contours = json.loads((MODEL_DATA/'torus_zeta_contours.json').read_text(encoding='utf-8'))
start = [r for r in contours['branches'][contours['highlighted_branch'] - 1] if abs(r['T']) < 1e-12][0]
z = mp.mpc(start['a'], start['b']*tI)
zeros = json.loads((ROOT/'data/zeta_fold_results.json').read_text(encoding='utf-8'))['counting']['zeros']
grid = np.concatenate([np.arange(0, 60, .02), np.arange(60, 1000, .25), np.geomspace(1000, 1e6, 600)])
grid = np.unique(np.concatenate([grid, np.array(zeros)]))
rows = []
T_prev = 0.0
for T in grid:
    Y = mp.mpc(.5, T)
    if T > 0:                                     # predictor: dz/dT = i / wp''(z),  wp'' = 6 wp^2 - g2/2
        x, _ = wp(z); z = z + 1j*(T - T_prev)/(6*x*x - g2/2)
    for _ in range(30):                           # Newton on wp'(z) = Y
        x, y = wp(z); step = (y - Y)/(6*x*x - g2/2); z -= step
        if abs(step) < mp.mpf(10)**-25: break
    x, y = wp(z); assert abs(y - Y) < 1e-18*(1 + abs(Y))
    a, b, u, v = angles(z)
    rows.append((float(T), a, b, u, v)); T_prev = T
A = np.array(rows); Ts, As, Bs, Us, Vs = A.T
Us = np.unwrap(Us)                                # continuous meridian angle
# sanity: reproduce the model's fitted zeros Z1..Z6 (mod the lattice) and the far end of the branch
pre = json.loads((MODEL_DATA/'torus_zeta_zero_preimages.json').read_text(encoding='utf-8'))['records']
match = []
for r in pre:
    i = int(np.argmin(np.abs(Ts - float(r['zero_imag']))))
    da = (As[i] - float(r['a']) + .5) % 1 - .5; db = (Bs[i] - float(r['b']) + .5) % 1 - .5
    match.append(max(abs(da), abs(db)))
assert max(match) < 1e-9
end = contours['branches'][contours['highlighted_branch'] - 1][-1]
assert abs((As[-1] - end['a'] + .5) % 1 - .5) < 1e-8 and abs((Bs[-1] - end['b'] + .5) % 1 - .5) < 1e-8

# ---------------------------------------------------------------- the meeting tests
def crossings(f, Tv):
    s = np.sign(f); i = np.nonzero(s[:-1]*s[1:] < 0)[0]
    return [float(Tv[k] - f[k]*(Tv[k+1] - Tv[k])/(f[k+1] - f[k])) for k in i]


Phi = Us - Vs                                     # meridian minus parallel angle (unwrapped)
tests = {}
for k, name in ((1, 'u - v in pi Z (frequency pi)'), (2, 'u - v in 2pi Z (frequency 2pi)'), (3, 'u - v in 3pi Z (frequency 3pi)')):
    P = k*math.pi
    f = np.sin(math.pi*Phi/P)                     # zero exactly when Phi is a multiple of P
    tests[f'angles_meet_{k}pi'] = crossings(f, Ts)
tests['cos_u_equals_sin_v'] = crossings(np.cos(Us) - np.sin(Vs), Ts)
tests['u_plus_v_in_pi_Z'] = crossings(np.sin(Us + Vs), Ts)

zs = np.array(zeros)
summary = {}
for key, pts in tests.items():
    pts = np.array(pts); pos = pts[pts > 0]
    near = [float(np.min(np.abs(zs - p))) for p in pos] if len(pos) else []
    summary[key] = dict(meetings_T_gt_0=len(pos), meeting_heights=[round(p, 6) for p in pos[:20]],
                        meetings_within_0_05_of_a_zero=int(sum(n < .05 for n in near)),
                        zeros_up_to_1000=len(zs))

# values at the zeros: are the zeros at meetings?
at = np.array([np.interp(g, Ts, Phi) for g in zs])
cu = np.array([np.cos(np.interp(g, Ts, Us)) for g in zs]); sv = np.array([np.sin(np.interp(g, Ts, Vs)) for g in zs])
total = dict(u_start=float(Us[0]), u_end=float(Us[-1]), v_start=float(Vs[0]), v_end=float(Vs[-1]),
             meridian_turns=float((Us[-1] - Us[0])/(2*math.pi)), parallel_turns=float((Vs[-1] - Vs[0])/(2*math.pi)),
             u_minus_v_at_T0=float(Phi[0]), u_minus_v_at_1e6=float(Phi[-1]))
zero_vals = dict(phi_over_pi_first10=[round(float(p/np.pi), 4) for p in at[:10]],
                 phi_over_pi_range_over_649_zeros=[float(at.min()/np.pi), float(at.max()/np.pi)],
                 cos_u_minus_sin_v_first10=[round(float(a - b), 4) for a, b in zip(cu[:10], sv[:10])],
                 min_abs_cos_u_minus_sin_v_over_649_zeros=float(np.min(np.abs(cu - sv))))

# ---------------------------------------------------------------- zeta's own torus phase (comparison)
th = np.array([float(mp.siegeltheta(g)) for g in zs])
dth = np.diff(th)/np.pi
hist_near = {str(k): float(np.mean(np.abs(dth - k) < .1)) for k in (1, 2, 3)}
theta_part = dict(description='parallel phase theta(t) (= pi^2 e h(t/2 pi e) - pi/8) between consecutive zeros, in units of pi',
                  mean=float(dth.mean()), std=float(dth.std()), min=float(dth.min()), max=float(dth.max()),
                  fraction_within_0_1_of=hist_near,
                  theta_at_zero_over_pi_mod_1_mean=float(np.mean((th/np.pi) % 1)),
                  theta_at_zero_over_pi_mod_1_std=float(np.std((th/np.pi) % 1)))

OUT = dict(C.attribution(), model='tau = i 2^(-1/4), R = sqrt(1+sqrt2), circular tube; branch 2 of Re wp\' = 1/2',
           fold_point_T0=dict(a=float(As[0]), b=float(Bs[0]), u=float(Us[0]), v=float(Vs[0]),
                              note='Y = 1/2 is real: conjugation fold fixed point on the inner equator (b = 1/2)'),
           continuation=dict(samples=len(Ts), T_max=float(Ts[-1]), fitted_Z1_Z6_reproduced_to=float(max(match))),
           total_turning=total, meeting_tests=summary, values_at_zeros=zero_vals, zeta_theta_phase=theta_part)
(ROOT/'data/meridian_parallel_hypothesis.json').write_text(json.dumps(OUT, indent=1) + '\n', encoding='utf-8')

# ---------------------------------------------------------------- figures
fig, axs = plt.subplots(1, 2, figsize=(13, 5))
w = Ts <= 100
axs[0].plot(Ts[w], Us[w]/np.pi, color='tab:blue', label='meridian angle u / π  (cos part)')
axs[0].plot(Ts[w], Vs[w]/np.pi, color='tab:red', label='parallel angle v / π  (sin part)')
axs[0].plot(Ts[w], Phi[w]/np.pi, color='k', lw=1, label='(u − v) / π')
for g in zs[zs <= 100]: axs[0].axvline(g, color='0.8', lw=.6, zorder=0)
axs[0].set_xlabel('T  (point 1/2 + iT on the teal x = 1/2 contour)'); axs[0].set_ylabel('angle / π')
axs[0].set_title('Teal x = 1/2 contour: torus angles vs T (grey lines: zeta zeros)'); axs[0].legend(fontsize=8)
axs[1].semilogx(Ts[1:], Us[1:]/np.pi, color='tab:blue', label='u / π')
axs[1].semilogx(Ts[1:], Vs[1:]/np.pi, color='tab:red', label='v / π')
axs[1].semilogx(Ts[1:], Phi[1:]/np.pi, color='k', lw=1, label='(u − v) / π')
axs[1].set_xlabel('T (log scale, to 10^6)'); axs[1].set_title('The angles settle towards the pole: finite total turning')
axs[1].legend(fontsize=8)
fig.tight_layout(); fig.text(.5, -.02, CREDIT, ha='center', fontsize=6.5, color='0.35')
fig.savefig(ROOT/'figures/fig9_meridian_parallel_on_teal_half.png', dpi=150, bbox_inches='tight'); plt.close(fig)

fig, ax = plt.subplots(figsize=(8, 4.5))
ax.hist(dth, bins=np.arange(0, 3.01, .05), color='tab:green', alpha=.8)
for k in (1, 2, 3): ax.axvline(k, color='k', ls=':', lw=.8)
ax.set_xlabel('Δθ / π between consecutive zeta zeros (649 zeros, t ≤ 1000)')
ax.set_ylabel('count'); ax.set_title(f'Zeta\'s own parallel phase: mean step = {dth.mean():.3f}π, '
                                     f'but no clustering at π, 2π, 3π')
fig.tight_layout(); fig.text(.5, -.03, CREDIT, ha='center', fontsize=6.5, color='0.35')
fig.savefig(ROOT/'figures/fig10_theta_steps_between_zeros.png', dpi=150, bbox_inches='tight'); plt.close(fig)
print(json.dumps({k: v for k, v in OUT.items() if k not in ('author', 'ai_assistance', 'license', 'citation')}, indent=1))
