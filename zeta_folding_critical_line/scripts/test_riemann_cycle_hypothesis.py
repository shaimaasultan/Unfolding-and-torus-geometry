"""The Riemann closed-cycle hypothesis: the loop driven by zeta's own phase theta(t).

Author: Shaimaa Said Soltan
AI assistance: Claude (Anthropic), for calculations, code and document preparation.
License: code MIT; research content CC BY 4.0.
Cite: Soltan, Shaimaa Said. (2026). Unfolding and torus geometry. GitHub.
      https://github.com/shaimaasultan/Unfolding-and-torus-geometry

The three facts found on the model torus (CLOSED_CYCLE_TEST.md), restated for zeta with the
fixed winding A replaced by zeta's phase theta(t) = pi^2 e h(t/2 pi e) - pi/8 + ... (Soltan's h(S)),
and a "closure" = theta passes a multiple of pi (a Gram point):
  Part 1  zeros fall mid-cycle, one per cycle on average            (tested: Gram intervals)
  Part 2  the count follows the winding: N(T) = theta(T)/pi + 1 + S(T), S small   (Riemann-von Mangoldt)
  Part 3  each zero is its own mirror partner (x = 1/2)              (= the Riemann Hypothesis)
          tested here through N0(T) = N(T); the counterexample xi_c shows Parts 1-2 cannot force it.
Data: 649 zeros t <= 1000 (data/zeta_fold_results.json) plus two windows of 150 zeros from
mpmath.zetazero near n = 10^4 and n = 10^5. Writes data/riemann_cycle_hypothesis.json, figures/fig13, fig14.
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
CREDIT = ('Author: Shaimaa Said Soltan  |  after Soltan (2026), Unfolding and torus geometry, '
          'github.com/shaimaasultan/Unfolding-and-torus-geometry  |  AI assistance: Claude')
mp.mp.dps = 20
RES = json.loads((ROOT/'data/zeta_fold_results.json').read_text(encoding='utf-8'))
WIN = 150

# ------------------------------------------------------------------ zeros and their phases
windows = {'n = 1..649 (t <= 1000)': (1, np.array(RES['counting']['zeros']))}
for n0 in (10001, 100001):
    windows[f'n = {n0}..{n0 + WIN - 1}'] = (n0, np.array([float(mp.zetazero(n).imag) for n in range(n0, n0 + WIN)]))
    print('window', n0, 'done')

part1, part2 = {}, {}
phase = {}
for name, (n0, z) in windows.items():
    th = np.array([float(mp.siegeltheta(g)/mp.pi) for g in z])          # theta / pi at each zero
    assert np.all(np.diff(th) > 0)
    phase[name] = th
    f = th % 1                                                          # position inside its cycle
    k0, k1 = math.ceil(th[0]), math.floor(th[-1])                       # cycles [k, k+1) fully inside the window
    per = np.array([np.sum((th >= k) & (th < k + 1)) for k in range(k0, k1)])
    part1[name] = dict(zeros=len(z), t_range=[float(z[0]), float(z[-1])],
                       zeros_at_a_closure_within_1e_3=int(np.sum((f < 1e-3) | (f > 1 - 1e-3))),
                       min_distance_to_closure_in_cycles=float(np.min(np.minimum(f, 1 - f))),
                       mean_position_in_cycle=float(f.mean()), fraction_in_middle_half=float(np.mean((f > .25) & (f < .75))),
                       cycles=len(per), cycles_with={str(m): float(np.mean(per == m)) for m in range(4)},
                       mean_zeros_per_cycle=float(per.mean()))
    # Part 2: N(T) at T just above each zero is n; compare with theta(T)/pi + 1 (S(T) = remainder)
    n = np.arange(n0, n0 + len(z))
    S_at = n - .5 - th - 1                                              # S(gamma_n) with the mid-jump convention
    dens_obs = (len(z) - 1)/(z[-1] - z[0])
    tm = .5*(z[0] + z[-1]); dens_pred = math.log(tm/(2*math.pi))/(2*math.pi)
    part2[name] = dict(max_abs_S_at_zeros=float(np.max(np.abs(S_at))), mean_S_at_zeros=float(S_at.mean()),
                       zeros_per_unit_t_observed=dens_obs, winding_rate_log_t_over_2pi_over_2pi=dens_pred,
                       relative_difference=float(dens_obs/dens_pred - 1))
    print(name, part1[name]['cycles_with'], part2[name]['max_abs_S_at_zeros'])

# S(T) on a fine grid for the low window (step function between zeros)
z_low = windows['n = 1..649 (t <= 1000)'][1]
TT = np.linspace(10, 1000, 6000)
S_T = np.array([np.sum(z_low <= T) - float(mp.siegeltheta(T)/mp.pi) - 1 for T in TT])
part2['S(T) for 10 <= T <= 1000'] = dict(max_abs=float(np.max(np.abs(S_T))), mean=float(S_T.mean()))

# ------------------------------------------------------------------ Part 3: mirror pairs collapse = N0 = N
rows = RES['counting']['rows']
assert all(r['condition_holds'] for r in rows)
ce = RES['counterexample']
part3 = dict(statement='every zero is its own mirror partner under s -> 1 - conj(s): it lies on x = 1/2 (= RH)',
             checked_via='N0(T) (sign changes of Hardy Z on x = 1/2) = N(T) (argument principle, all zeros)',
             rows=[dict(T=r['T'], N=r['N_round'], N0=r['N0_sign_changes']) for r in rows],
             holds_up_to_T=max(r['T'] for r in rows),
             counterexample=dict(note='xi_c = xi - c g has the same fold symmetry and phase law, but a split pair',
                                 zero=ce['offline_zero'], mirror=ce['mirror_zero'],
                                 N_total_in_box=ce['N_rect_xic'], N0_on_line_in_box=ce['sign_changes_xic']))

OUT = dict(C.attribution(), hypothesis='Riemann closed-cycle hypothesis (see RIEMANN_CYCLE_HYPOTHESIS.md)',
           closure='theta(t) = k pi (Gram points); winding rate theta\'(t) ~ (1/2) log(t/2 pi)',
           part1_mid_cycle=part1, part2_count_follows_winding=part2, part3_pairs_collapse=part3)
(ROOT/'data/riemann_cycle_hypothesis.json').write_text(json.dumps(OUT, indent=1) + '\n', encoding='utf-8')

# ------------------------------------------------------------------ figures
cols = ['tab:blue', 'tab:green', 'tab:purple']
fig, axs = plt.subplots(1, 2, figsize=(13, 4.8))
for (name, th), col in zip(phase.items(), cols):
    axs[0].hist(th % 1, bins=np.linspace(0, 1, 21), density=True, histtype='step', lw=2, color=col, label=name)
axs[0].axhline(1, color='0.5', ls=':', lw=1); axs[0].axvline(.5, color='k', ls='--', lw=.8)
axs[0].set_xlabel('position of the zero inside its cycle  (θ/π mod 1;  0 and 1 = closures)'); axs[0].set_ylabel('density')
axs[0].set_title('Part 1: zeros sit mid-cycle, never at a closure'); axs[0].legend(fontsize=8)
w = .26
for i, ((name, d), col) in enumerate(zip(part1.items(), cols)):
    axs[1].bar(np.arange(4) + (i - 1)*w, [d['cycles_with'][str(m)] for m in range(4)], w, color=col, label=name)
axs[1].set_xticks(range(4), ['0 zeros', '1 zero', '2 zeros', '3 zeros']); axs[1].set_ylabel('fraction of cycles')
axs[1].set_title('Zeros per cycle: one on average, exactly one less often higher up'); axs[1].legend(fontsize=8)
fig.tight_layout(); fig.text(.5, -.02, CREDIT, ha='center', fontsize=7, color='0.35')
fig.savefig(ROOT/'figures/fig13_riemann_cycle_part1.png', dpi=150, bbox_inches='tight'); plt.close(fig)

fig, axs = plt.subplots(1, 2, figsize=(13, 4.8))
axs[0].plot(TT, S_T, color='tab:blue', lw=.8)
axs[0].axhline(0, color='k', lw=.6)
axs[0].set_xlabel('T'); axs[0].set_ylabel('S(T) = N(T) − θ(T)/π − 1')
axs[0].set_title(f'Part 2: count follows the winding (|S| ≤ {np.max(np.abs(S_T)):.2f} for T ≤ 1000)')
Ts = [r['T'] for r in rows]
axs[1].plot(Ts, [r['N_round'] for r in rows], 'o-', color='tab:red', label='N(T): all zeros (argument principle)')
axs[1].plot(Ts, [r['N0_sign_changes'] for r in rows], 'x--', color='k', ms=9, label='N₀(T): zeros on x = 1/2')
axs[1].set_xlabel('T'); axs[1].set_ylabel('count')
axs[1].set_title('Part 3 (= RH): N₀ = N, every pair collapsed on the fold'); axs[1].legend(fontsize=8)
axs[1].text(.04, .62, 'counterexample ξ_c (same fold, same phase law):\n'
                      f'pair split at x = {ce["offline_zero"][0]:.3f} and {ce["mirror_zero"][0]:.3f},\n'
                      f't = {ce["offline_zero"][1]:.3f}:  N = {ce["N_rect_xic"]:.0f}, N₀ = {ce["sign_changes_xic"]}',
            transform=axs[1].transAxes, fontsize=8, bbox=dict(fc='white', ec='0.7'))
fig.tight_layout(); fig.text(.5, -.02, CREDIT, ha='center', fontsize=7, color='0.35')
fig.savefig(ROOT/'figures/fig14_riemann_cycle_parts2_3.png', dpi=150, bbox_inches='tight'); plt.close(fig)
print(json.dumps(dict(part1=part1, part2=part2), indent=1))
