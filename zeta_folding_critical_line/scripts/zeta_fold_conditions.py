"""Folding conditions for Riemann-zeta zeros to land on x = 1/2.

Author: Shaimaa Said Soltan
AI assistance: Claude (Anthropic), for calculations, code and document preparation.
License: code MIT; research content CC BY 4.0.
Cite: Soltan, Shaimaa Said. (2026). Unfolding and torus geometry. GitHub.
      https://github.com/shaimaasultan/Unfolding-and-torus-geometry

Runs every check in REPORT.md and writes data/*.json and figures/*.png.
Nothing in the original research folder (_repo/unfolding) is read for writing
or modified; the elliptic check below re-implements the needed formulas.

Usage:  python scripts/zeta_fold_conditions.py        (about 3-6 minutes)
"""
from pathlib import Path
import json, time, math
import numpy as np
import mpmath as mp
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import zeta_fold_core as C

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT/'data'; FIG = ROOT/'figures'
DATA.mkdir(exist_ok=True); FIG.mkdir(exist_ok=True)
mp.mp.dps = 25
RESULTS = dict(attribution=C.attribution())
CREDIT = ('Author: Shaimaa Said Soltan  |  after Soltan (2026), Unfolding and torus geometry, '
          'github.com/shaimaasultan/Unfolding-and-torus-geometry  |  AI assistance: Claude')
T_MAX = 1000.0


def save(fig, name):
    fig.text(.5, .005, CREDIT, ha='center', va='bottom', fontsize=6.5, color='0.35')
    fig.savefig(FIG/name, dpi=150, bbox_inches='tight'); plt.close(fig)


def log(msg):
    print(f'[{time.strftime("%H:%M:%S")}] {msg}', flush=True)


# ===================================================================== A. elliptic x = 0
def check_elliptic_x0():
    """Section 17.3 of the model: the zeros of Y = wp'(zeta) sit at the fixed points of the fold."""
    mp.mp.dps = 40
    t = mp.power(2, -mp.mpf(1)/4); q = mp.exp(-mp.pi*t)
    th2, th3, th4 = [mp.jtheta(j, 0, q)**4 for j in (2, 3, 4)]
    e1 = mp.pi**2*(th3 + th4)/3; e2 = mp.pi**2*(th2 - th4)/3; e3 = -mp.pi**2*(th2 + th3)/3
    d = mp.sqrt(e1 - e3); m = (e2 - e3)/(e1 - e3)

    def wp_prime(z):
        s = mp.ellipfun('sn', d*z, m); c = mp.ellipfun('cn', d*z, m); n = mp.ellipfun('dn', d*z, m)
        return -2*d**3*c*n/s**3
    tau = 1j*t
    half = {'1/2': mp.mpf(1)/2, 'tau/2': tau/2, '(1+tau)/2': (1 + tau)/2}
    zeros = {k: float(abs(wp_prime(v))) for k, v in half.items()}
    # Y is real on the fixed circle b = 0 (conjugation fold) and changes sign at a = 1/2
    a = [mp.mpf(k)/40 for k in range(1, 40)]
    Y = [wp_prime(x) for x in a]
    max_imag = float(max(abs(y.imag) for y in Y))
    signs = [int(mp.sign(y.real)) for y in Y]
    flips = [float((a[i] + a[i+1])/2) for i in range(len(a)-1) if signs[i] != signs[i+1]]
    mp.mp.dps = 25
    out = dict(half_period_abs_wp_prime=zeros, max_imag_on_fixed_circle=max_imag,
               sign_flip_locations_on_fixed_circle=flips,
               statement='wp prime is odd (fold zeta->-zeta) and real on the conjugation-fixed circle; '
                         'its three zeros are exactly the three non-zero fixed points of the fold (half-periods), '
                         'and the pole of order 3 at O allows no others.')
    assert all(v < 1e-30 for v in zeros.values()) and max_imag < 1e-30 and len(flips) == 1
    return out


# ===================================================================== B. folding dictionary
def check_dictionary():
    out = {}
    # theta(t) against Soltan's h(S): theta = pi^2 e h(t/(2 pi e)) - pi/8 + O(1/t)
    rows = []
    for t in (10, 20, 50, 100, 1000, 10000):
        th = float(mp.siegeltheta(t)); hf = float(C.theta_from_h(t))
        rows.append(dict(t=t, theta=th, from_h=hf, diff=th - hf, times_48t=(th - hf)*48*t))
    out['theta_vs_h'] = rows
    # Gram (synchronisation) points: theta(g_n) = n pi  <=>  pi e h(S) = n + 1/8, S = g_n/(2 pi e)
    g = [float(mp.grampoint(n)) for n in range(0, 6)]
    out['gram_points'] = [dict(n=n, g=gn, pi_e_h=float(np.pi*np.e*C.h_soltan(gn/(2*np.pi*np.e)))) for n, gn in enumerate(g)]
    # folding-circle decomposition at sigma > 1 (absolute convergence) and the fold equation
    s = mp.mpc(2, 30)
    direct = mp.nsum(lambda n: mp.power(n, -2)*mp.expj(-30*mp.log(n)), [1, mp.inf])
    out['dirichlet_circles_check'] = float(abs(direct - mp.zeta(s)))
    s = mp.mpc(.3, 40)
    out['fold_equation_check'] = float(abs(mp.zeta(s) - C.chi(s)*mp.zeta(1 - s)))
    # unfolding: e^{i theta} zeta(1/2+it) is real
    ts = np.linspace(.5, 200, 150)
    out['max_imag_unfolded'] = max(float(abs((mp.expj(mp.siegeltheta(t))*mp.zeta(mp.mpc(.5, t))).imag)) for t in ts)
    assert out['dirichlet_circles_check'] < 1e-15 and out['fold_equation_check'] < 1e-15
    assert out['max_imag_unfolded'] < 1e-15
    return out


# ===================================================================== C. Level-1 fold
def check_level1():
    """zeta ~ 1 + chi(s): the first fold.  |chi| = 1 forces x = 1/2."""
    sig = np.linspace(0, 1, 201); ts = np.linspace(6.5, 2000, 4000)
    S, T = np.meshgrid(sig, ts)
    L = C.log_abs_chi_np(S, T)
    off = np.abs(S - .5) > 1e-9
    ok = np.all(np.sign(L[off]) == -np.sign(S[off] - .5))
    # smallest t where log|chi| has the opposite sign to (sigma-1/2) across (0,1): scan with mpmath
    t_star = None
    for t in np.arange(1.0, 8.0, .01):
        good = all((mp.log(abs(C.chi(mp.mpc(x, t)))) < 0) == (x > .5) for x in (0.02, .1, .3, .45, .55, .7, .9, .98))
        if good and t_star is None: t_star = float(t)
        if not good: t_star = None
    # Level-1 zeros: chi(1/2+it) = -1  <=>  theta(t) = (k+1/2) pi
    rows = []
    for n in range(1, 31):
        gam = float(mp.zetazero(n).imag)
        k = n - 2                                  # theta(gamma_n)/pi is close to n - 3/2
        t1 = float(mp.findroot(lambda t: mp.siegeltheta(t) - (k + mp.mpf(1)/2)*mp.pi, gam))
        rows.append(dict(n=n, gamma=gam, level1=t1, diff=gam - t1, theta_over_pi=float(mp.siegeltheta(gam)/mp.pi)))
    return dict(chi_modulus_sign_rule_holds_on_grid=bool(ok), grid='sigma 0..1 (201) x t 6.5..2000 (4000)',
                t_star_monotone_from=t_star, level1_zeros=rows)


# ===================================================================== D. counting condition
def argument_principle_N(T):
    """N(T) = theta(T)/pi + 1 + S(T), with S(T) = arg zeta(1/2+iT)/pi by continuous variation
    along 2 -> 2+iT -> 1/2+iT.  Independent of where the zeros are."""
    sig = np.linspace(2, .5, 1500)
    vals = [mp.zeta(mp.mpc(x, T)) for x in sig]
    ang = np.unwrap([float(mp.arg(v)) for v in vals])        # starts in (-pi/2, pi/2): Re zeta(2+it) > 0
    S = ang[-1]/np.pi
    return float(mp.siegeltheta(T)/mp.pi + 1 + S)


def check_counting():
    t = np.arange(10.0, T_MAX + 1e-9, 0.002)
    z = C.Z_np(t)
    idx = np.nonzero(np.sign(z[:-1]) != np.sign(z[1:]))[0]
    confirmed = []
    for i in idx:                         # confirm every bracket with the exact (mpmath) Z
        a, b = t[i], t[i+1]
        za, zb = mp.siegelz(a), mp.siegelz(b)
        if mp.sign(za) != mp.sign(zb):
            confirmed.append(float(mp.findroot(mp.siegelz, (a, b), solver='anderson')))
        else:                             # widen once if the fast formula was off
            a2, b2 = a - .05, b + .05
            if mp.sign(mp.siegelz(a2)) != mp.sign(mp.siegelz(b2)):
                confirmed.append(float(mp.findroot(mp.siegelz, (a2, b2), solver='anderson')))
    confirmed = np.array(sorted(set(np.round(confirmed, 9))))
    rows = []
    for T in np.arange(100, T_MAX + 1, 100):
        T = float(T)
        while np.min(np.abs(confirmed - T)) < .05: T += .1
        NT = argument_principle_N(T)
        N0 = int(np.sum(confirmed <= T))
        rows.append(dict(T=T, N_argument_principle=NT, N_round=int(round(NT)), N0_sign_changes=N0,
                         condition_holds=bool(abs(NT - N0) < 1e-3)))
        log(f'   counting T={T:.1f}: N(T)={NT:.6f}  N0(T)={N0}')
    # Gram (synchronisation) law: (-1)^n Z(g_n) > 0
    viol = []; n = 0
    while True:
        g = float(mp.grampoint(n))
        if g > T_MAX: break
        if (-1)**n*mp.siegelz(g) <= 0: viol.append(dict(n=n, g=g))
        n += 1
    return dict(zeros=confirmed.tolist(), rows=rows, n_gram=n, gram_law_violations=viol)


# ===================================================================== E. fold well & curvature
def check_fold_well():
    sig = np.round(np.arange(.55, 1.51, .05), 2); ts = np.arange(.25, 100.01, .25)
    minval = (np.inf, None)
    for x in sig:
        for t in ts:
            v = float(mp.re(C.dlog_xi(mp.mpc(x, t))))
            if v < minval[0]: minval = (v, (float(x), float(t)))
    return dict(grid=f'sigma {sig[0]}..{sig[-1]} step .05, t .25..100 step .25', points=int(len(sig)*len(ts)),
                min_Re_dlog_xi=minval[0], at=minval[1], holds=bool(minval[0] > 0))


def check_curvature(zeros):
    """kappa(t) = d^2/dx^2 log|xi| at x=1/2 = -(log|Xi|)'' > 0  (Laguerre inequality)."""
    t = np.arange(10.0, T_MAX, 0.001)
    z = C.Z_np(t); dt = t[1] - t[0]
    z1 = np.gradient(z, dt); z2 = np.gradient(z1, dt)
    keep = np.abs(z) > 1e-3
    kappa = -C.log_g_dd(t) - (z2*z - z1*z1)/(z*z)
    kk = np.where(keep, kappa, np.inf)
    # per lobe (between consecutive zeros): minimum curvature
    lobes = []
    zs = np.array(zeros)
    for a, b in zip(zs[:-1], zs[1:]):
        m = (t > a) & (t < b)
        j = np.argmin(kk[m]); lobes.append((float(kk[m][j]), float(t[m][j])))
    # every lobe whose fast minimum is small is re-evaluated exactly (the fast Riemann-Siegel
    # formula jumps where N = floor(sqrt(t/2pi)) changes, t = 2 pi N^2)
    worst = sorted(l for l in lobes if l[0] < 1.0)
    confirm = [dict(t=w[1], kappa_fast=w[0], kappa_exact=float(C.fold_curvature_mp(w[1]))) for w in worst]
    return dict(min_kappa_fast=float(min(l[0] for l in lobes)), lobes=len(lobes),
                lobes_rechecked_exactly=len(confirm), min_kappa_exact_rechecked=min(c['kappa_exact'] for c in confirm),
                worst_lobes_exact=confirm, holds=bool(all(c['kappa_exact'] > 0 for c in confirm)),
                sample=dict(t=t[::500].tolist(), kappa=np.clip(kk[::500], -5, 50).tolist()))


# ===================================================================== F. Level-N radius balance
def check_radius_balance():
    """zeta ~ A_N(s) + chi(s) A_N(1-s).  Zero needs |A_N(s)| = |chi(s)||A_N(1-s)|.
    F(x) = log|A_N(x+it)| - log|A_N(1-x+it)| - log|chi(x+it)| is odd about x=1/2;
    'radius balance only at x=1/2' means F has the single root x=1/2 in (0,1)."""
    xs = np.linspace(0.0, 1.0, 101); ts = np.arange(10.0, T_MAX, 0.05)
    extra = []
    for t in ts:
        N = max(1, int(math.floor(math.sqrt(t/C.TWO_PI))))
        sd = C.partial_sum(xs + 1j*t, N); sf = C.partial_sum((1 - xs) + 1j*t, N)
        F = np.log(np.abs(sd)) - np.log(np.abs(sf)) - C.log_abs_chi_np(xs, np.full_like(xs, t))
        if np.any(F[xs < .5 - 1e-9] >= 0) or np.any(F[xs > .5 + 1e-9] <= 0):
            extra.append(float(t))       # balance |direct| = |folded| somewhere off x = 1/2
    frac = 1 - len(extra)/len(ts)
    # compare to actual off-line zeros: none exist below T_MAX (counting condition), so any extra
    # balance points are balance without phase match.
    return dict(heights_scanned=int(len(ts)), heights_with_offline_balance=len(extra),
                fraction_single_balance=frac, first_offline_balance_heights=extra[:20])


# ===================================================================== G. collision counterexample
def check_counterexample():
    """xi_c(s) = xi(s) - c g(s), g(s) = exp(-beta((s-1/2)^2 + t0^2)^2): same two folds, but the
    negative lobe of Xi between gamma_1 and gamma_2 is lifted above zero."""
    g1, g2 = float(mp.zetazero(1).imag), float(mp.zetazero(2).imag)
    t0 = float(mp.findroot(lambda u: mp.diff(C.Xi, u), (g1 + .3, g2 - .3), solver='anderson'))
    m1 = float(C.Xi(t0)); assert g1 < t0 < g2 and m1 < 0      # m1 < 0: negative lobe
    tc = 17.0; beta = 1/(40*tc**2); c = 2*m1                  # bump centre/width chosen so that
    xi = C.xi                                                 # only this lobe is lifted above 0

    def g(s): return mp.exp(-beta*((s - .5)**2 + tc**2)**2)

    def xic(s): return xi(s) - c*g(s)
    # off-line zeros (symmetric pair under the fold): multi-start search
    z = None
    for x0 in (.6, .7, .8, .9, 1.0, 1.2):
        for dt in (0, -1, 1, -2, 2):
            try:
                cand = mp.findroot(xic, mp.mpc(x0, t0 + dt))
            except Exception:
                continue
            if abs(cand.real - .5) > 1e-6 and 10 < cand.imag < 24:
                z = cand; break
        if z is not None: break
    if z.real < .5: z = 1 - mp.conj(z)
    z_mirror = 1 - mp.conj(z)
    # counts in the rectangle [-1,2] x [10, 24]: argument principle vs sign changes on the line
    def count(f):
        pts = ([mp.mpc(2, y) for y in np.linspace(10, 24, 400)] + [mp.mpc(x, 24) for x in np.linspace(2, -1, 300)] +
               [mp.mpc(-1, y) for y in np.linspace(24, 10, 400)] + [mp.mpc(x, 10) for x in np.linspace(-1, 2, 300)])
        a = np.unwrap([float(mp.arg(f(p))) for p in pts] + [float(mp.arg(f(pts[0])))])
        return (a[-1] - a[0])/(2*np.pi)
    ts = np.linspace(10, 24, 2001)
    def sign_changes(f):
        v = [float(mp.re(f(mp.mpc(.5, u)))) for u in ts]
        return int(np.sum(np.sign(v[:-1]) != np.sign(v[1:])))
    kap = float(-mp.diff(lambda u: mp.log(abs(mp.re(xic(mp.mpc(.5, u))))), t0, 2))
    kap_xi = float(C.fold_curvature_mp(t0))
    prof_x = np.linspace(-.5, 1.5, 161)
    prof = dict(x=prof_x.tolist(),
                xi=[float(mp.log(abs(xi(mp.mpc(x, z.imag))))) for x in prof_x],
                xic=[float(mp.log(abs(xic(mp.mpc(x, z.imag))))) for x in prof_x])
    return dict(t0=t0, Xi_t0=m1, bump_centre=tc, beta=beta, c=c, offline_zero=[float(z.real), float(z.imag)],
                mirror_zero=[float(z_mirror.real), float(z_mirror.imag)],
                residual=float(abs(xic(z))), residual_mirror=float(abs(xic(z_mirror))),
                N_rect_xi=count(xi), N_rect_xic=count(xic),
                sign_changes_xi=sign_changes(xi), sign_changes_xic=sign_changes(xic),
                kappa_t0_xi=kap_xi, kappa_t0_xic=kap, profile=prof)


# ===================================================================== figures
def figures(R):
    # 1. folding circles and the unfolded line ------------------------------------------
    gam = R['counting']['zeros']
    t = 236.5242296658162                         # gamma_100, N = 6 circles on each side
    N = int(math.floor(math.sqrt(t/C.TWO_PI)))
    fig, axs = plt.subplots(1, 2, figsize=(12, 5.6))
    for ax, x in zip(axs, (.5, .75)):
        s = mp.mpc(x, t); ch = C.chi(s)
        d = np.concatenate([[0], np.cumsum([complex(mp.power(n, -s)) for n in range(1, N + 1)])])
        f = np.concatenate([[0], np.cumsum([complex(ch*mp.power(n, -(1 - s))) for n in range(1, N + 1)])])
        for k in range(1, N + 1):
            r = abs(d[k] - d[k-1])
            th = np.linspace(0, 2*np.pi, 80)
            ax.plot(d[k-1].real + r*np.cos(th), d[k-1].imag + r*np.sin(th), color='tab:blue', lw=.4, alpha=.35)
            r2 = abs(f[k] - f[k-1])
            ax.plot(f[k-1].real + r2*np.cos(th), f[k-1].imag + r2*np.sin(th), color='tab:orange', lw=.4, alpha=.35)
        ax.plot(d.real, d.imag, 'o-', color='tab:blue', ms=3, label=r'direct circles $n^{-s}$  (radius $n^{-x}$)')
        ax.plot(f.real, f.imag, 's-', color='tab:orange', ms=3, label=r'folded circles $\chi(s)\,n^{-(1-s)}$  (radius $|\chi|n^{x-1}$)')
        ax.plot(-f.real, -f.imag, ':', color='tab:orange', lw=1, label='folded chain reflected through 0')
        ax.axhline(0, color='0.7', lw=.5); ax.axvline(0, color='0.7', lw=.5); ax.set_aspect('equal')
        ax.set_title(f'x = {x},  t = {t:.4f} ($\\gamma_{{100}}$),  N = {N}\n'
                     f'|direct end| = {abs(d[-1]):.3f},  |folded end| = {abs(f[-1]):.3f}')
        ax.legend(fontsize=7, loc='lower left')
    fig.suptitle('Level-N folding: a zero needs the direct and folded circle chains to end at opposite points.\n'
                 'On x = 1/2 the radii match automatically; off the line |chi| rescales one chain.', fontsize=10, y=1.04)
    save(fig, 'fig1_folding_circles_level_N.png')

    # 2. unfolded value: zeros are the x = 0 crossings ---------------------------------
    tt = np.linspace(10, 60, 3000)
    zz = C.Z_np(tt)
    fig, axs = plt.subplots(2, 1, figsize=(11, 7))
    zc = [complex(mp.zeta(mp.mpc(.5, u))) for u in tt[::3]]
    axs[0].plot([z.real for z in zc], [z.imag for z in zc], lw=.7)
    axs[0].plot(0, 0, 'ko'); axs[0].set_aspect('equal'); axs[0].set_title(r'Folded image: $\zeta(1/2+it)$, $10\leq t\leq 60$ (rotating phase $e^{-i\theta(t)}$)')
    axs[1].plot(tt, zz, color='tab:green', lw=1, label=r'unfolded $Z(t)=e^{i\theta(t)}\zeta(1/2+it)$ (real)')
    axs[1].axhline(0, color='k', lw=.6)
    zz0 = [g for g in gam if g < 60]
    axs[1].plot(zz0, np.zeros(len(zz0)), 'o', color='crimson', ms=4, label='zeros = crossings of 0')
    gp = [float(mp.grampoint(n)) for n in range(0, 20)]
    gp = [g for g in gp if 10 < g < 60]
    axs[1].plot(gp, np.zeros(len(gp)), '|', color='tab:purple', ms=14, label=r'synchronisation (Gram) points $\theta=n\pi$')
    axs[1].legend(fontsize=8); axs[1].set_xlabel('t')
    fig.tight_layout(); save(fig, 'fig2_unfolded_zeros_at_x0.png')

    # 3. counting condition ------------------------------------------------------------
    rows = R['counting']['rows']; zs = np.array(gam)
    fig, ax = plt.subplots(figsize=(10, 5))
    TT = np.linspace(10, T_MAX, 4000)
    ax.step(TT, [np.sum(zs <= u) for u in TT], where='post', label=r'$N_0(T)$: x = 0 crossings of the unfolded line')
    ax.plot(TT, C.theta_np(TT)/np.pi + 1, '--', label=r'smooth winding $\theta(T)/\pi+1$')
    ax.plot([r['T'] for r in rows], [r['N_argument_principle'] for r in rows], 'ko', label=r'$N(T)$ by argument principle (all zeros in strip)')
    ax.set_xlabel('T'); ax.set_ylabel('count'); ax.legend(); ax.set_title('Counting condition  $N_0(T)=N(T)$: every zero up to T lies on x = 1/2')
    save(fig, 'fig3_counting_condition.png')

    # 4. fold well profiles ------------------------------------------------------------
    ce = R['counterexample']
    fig, axs = plt.subplots(1, 2, figsize=(12, 4.8))
    xs = np.linspace(-.5, 1.5, 161)
    for u, lab in ((zs[0], r'$t=\gamma_1$ (zero)'), ((zs[0]+zs[1])/2, 'between zeros'), (zs[1], r'$t=\gamma_2$'), (50.0, 't = 50')):
        axs[0].plot(xs, [float(mp.log(abs(C.xi(mp.mpc(x, u))))) for x in xs], label=lab)
    axs[0].axvline(.5, color='k', lw=.6); axs[0].set_xlabel('x'); axs[0].set_ylabel(r'$\log|\xi(x+it)|$')
    axs[0].set_title('zeta: single well, bottom on the fold x = 1/2'); axs[0].legend(fontsize=8)
    p = ce['profile']
    axs[1].plot(p['x'], p['xi'], label=r'$\xi$')
    axs[1].plot(p['x'], p['xic'], label=r'$\xi_c=\xi-c\,g$ (same folds)')
    axs[1].axvline(.5, color='k', lw=.6)
    for zx in (ce['offline_zero'][0], ce['mirror_zero'][0]): axs[1].axvline(zx, color='crimson', ls=':')
    axs[1].set_title(f"collision counterexample at t = {ce['offline_zero'][1]:.3f}: double well,\n"
                     f"zeros at x = {ce['mirror_zero'][0]:.4f} and {ce['offline_zero'][0]:.4f}")
    axs[1].set_xlabel('x'); axs[1].legend(fontsize=8)
    fig.tight_layout(); save(fig, 'fig4_fold_well.png')

    # 5. fold curvature ----------------------------------------------------------------
    fig, ax = plt.subplots(figsize=(11, 4.2))
    tk = np.linspace(10, 80, 7001); zk = C.Z_np(tk); dt = tk[1]-tk[0]
    z1 = np.gradient(zk, dt); z2 = np.gradient(z1, dt)
    kap = -C.log_g_dd(tk) - (z2*zk - z1*z1)/(zk*zk)
    ax.semilogy(tk, np.clip(kap, 1e-3, 1e4), lw=.8, label=r'$\kappa(t)=\partial_x^2\log|\xi|$ at $x=1/2$')
    ax.set_title(r'Fold curvature stays positive: the fold line is the bottom of the $|\xi|$ well (Laguerre inequality)')
    ax.set_xlabel('t'); ax.legend(); save(fig, 'fig5_fold_curvature.png')

    # 6. elliptic analogy: x = 0 for wp' ------------------------------------------------
    fig, ax = plt.subplots(figsize=(7, 3.6))
    ax.text(.02, .95, 'Model (Section 17.3)                          zeta', fontsize=10, weight='bold', va='top', transform=ax.transAxes)
    lines = [('fold  ζ → −ζ ,  Y = ℘′ odd', 'fold  s → 1−s ,  ξ even about 1/2'),
             ('conjugation: real lattice', 'conjugation: real Dirichlet coefficients'),
             ('fixed circle: Y real', 'fixed line x = 1/2: ξ real (Z(t))'),
             ('zero at half-period ζ=1/2, Re Y = 0', 'zeros = 0-crossings of Z(t)'),
             ('pole order 3 ⇒ 3 zeros, all fixed pts', 'N(T) zeros ⇒ need N₀(T) = N(T)')]
    for i, (a, b) in enumerate(lines):
        ax.text(.02, .78 - .15*i, a, fontsize=9, transform=ax.transAxes)
        ax.text(.53, .78 - .15*i, b, fontsize=9, transform=ax.transAxes)
    ax.axis('off'); save(fig, 'fig6_dictionary.png')


# ===================================================================== main
if __name__ == '__main__':
    log('A. elliptic model x = 0 zeros'); RESULTS['elliptic_x0'] = check_elliptic_x0()
    log('B. folding dictionary'); RESULTS['dictionary'] = check_dictionary()
    log('C. level-1 fold'); RESULTS['level1'] = check_level1()
    log('D. counting condition up to T = %g' % T_MAX); RESULTS['counting'] = check_counting()
    log('E1. fold well Re xi\'/xi > 0'); RESULTS['fold_well'] = check_fold_well()
    log('E2. fold curvature'); RESULTS['curvature'] = check_curvature(RESULTS['counting']['zeros'])
    log('F. radius balance'); RESULTS['radius_balance'] = check_radius_balance()
    log('G. collision counterexample'); RESULTS['counterexample'] = check_counterexample()
    (DATA/'zeta_fold_results.json').write_text(json.dumps(RESULTS, indent=1) + '\n', encoding='utf-8')
    log('figures'); figures(RESULTS)
    summary = {k: v for k, v in RESULTS.items() if k != 'attribution'}
    summary['counting'] = {k: v for k, v in RESULTS['counting'].items() if k != 'zeros'}
    summary['curvature'] = {k: v for k, v in RESULTS['curvature'].items() if k != 'sample'}
    summary['counterexample'] = {k: v for k, v in RESULTS['counterexample'].items() if k != 'profile'}
    summary['level1'] = dict(RESULTS['level1'], level1_zeros=RESULTS['level1']['level1_zeros'][:8])
    print(json.dumps(summary, indent=1))
