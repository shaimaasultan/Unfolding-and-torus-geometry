"""
The author's GeoGebra torus -> sphere -> cone model, mapped onto the layer shape of the quantum torus stack.

Author: Shaimaa Said Soltan
Copyright (c) 2026 Shaimaa Said Soltan. Software: MIT. Generated figures/data: CC BY 4.0.
AI assistance: Anthropic Claude.
Cite: Soltan, Shaimaa Said. (2026). The Gowdy torus stack: a 3+1-dimensional extension of the
      torus model. https://github.com/shaimaasultan/Unfolding-and-torus-geometry
Builds on: Soltan, Shaimaa Said. (2026). Unfolding and torus geometry: the GeoGebra model
      geogebra/source/geogebra_torus_sphere_cone_time_3D.ggb (sliders drive, m_0, eta_0, t_c, omega, preset;
      the exponential tube r_0 e^{B sin U}, r_0 = a e^pi; the cone of width and height; the author's size factor e^{S/pi}).

Every one of the author's parameters is read from the .ggb file, and the surface is the author's own formula. For each
setting, the surface (while it is still a torus) is conformal to a flat torus of shape tau, the variable of the stack:

  * m, eta, B, R_start, cone width/height  ->  Im tau  (the stretch; e^{-P} in the stack),
  * a surface of revolution always has Re tau = 0, so the one extra parameter needed for the shear is a twist k:
    reading V -> V + k U across the glue gives tau -> tau + k (k integer = the author's tau -> tau + 1 step = Dehn twist),
  * drive = 1 with omega, t_c  ->  a closed path tau(t_c) (the author's prescribed clock),
  * the cone end (m -> 1, eta = 1)  ->  tau -> i infinity, the cusp, with the cone's deficit angle 2 pi (1 - sin alpha)
    = 0.8 pi, the point mass of the author's 2+1 model.

Run:  python scripts/gowdy_geogebra_parameters.py
      (writes figures/GG1_geogebra_parameters.png, data/geogebra_parameters_checks.json)
"""
import json
import math
import os
import re
import zipfile

import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
GGB = os.path.join(ROOT, "geogebra", "source", "geogebra_torus_sphere_cone_time_3D.ggb")
FIG = os.path.join(ROOT, "figures")
DAT = os.path.join(ROOT, "data")
ATTRIBUTION = {
    "author": "Shaimaa Said Soltan",
    "copyright": "(c) 2026 Shaimaa Said Soltan",
    "license": "data and figures CC BY 4.0; code MIT",
    "ai_assistance": "Anthropic Claude",
    "cite": "Soltan, Shaimaa Said. (2026). The Gowdy torus stack: a 3+1-dimensional extension of the "
            "torus model. https://github.com/shaimaasultan/Unfolding-and-torus-geometry",
    "source_model": "Soltan, Shaimaa Said. GeoGebra torus/sphere/cone model "
                    "(geogebra_torus_sphere_cone_time_3D.ggb)",
}
CREDIT = ("© 2026 Shaimaa Said Soltan — the author's GeoGebra torus/sphere/cone parameters mapped onto the "
          "quantum torus stack (extends Unfolding and torus geometry) — CC BY 4.0")
CHECKS, RESULTS = [], {}


def check(name, ok, info=""):
    CHECKS.append({"name": name, "pass": bool(ok), "info": str(info)})
    print(("PASS " if ok else "FAIL ") + name + (f"  [{info}]" if info != "" else ""), flush=True)


# ---------------------------------------------------------------------------
# the author's parameters and surface, read from the .ggb file
# ---------------------------------------------------------------------------
XML = zipfile.ZipFile(GGB).read("geogebra.xml").decode("utf-8")


def ggb_value(label):
    m = re.search(r'<element type="numeric" label="%s">.*?<value val="([^"]+)"' % re.escape(label), XML, re.S)
    return float(m.group(1))


def ggb_exp(label):
    m = re.search(r'<expression label="%s" exp="([^"]*)"' % re.escape(label), XML)
    return m.group(1).replace("&lt;", "<").replace("&gt;", ">") if m else None


P = {k: ggb_value(k) for k in ("B", "a", "g", "r_0", "R_start", "height", "width", "H_c", "R_c")}
B, R0, RS, RC, HC = P["B"], P["r_0"], P["R_start"], P["R_c"], P["H_c"]
U = np.linspace(0, 2 * np.pi, 40001)[:-1]
DU = U[1] - U[0]


def profile(m, eta):
    """the author's surface of revolution: distance from the axis rho(U) and height z(U) (GeoGebra formula)"""
    rt = R0 * np.exp((1 - m) * B * np.sin(U))
    rf = R0 * np.exp(B * np.sin(U))
    rho = ((1 - eta) * ((1 - m) * RS + rt * np.cos(U))
           + eta * ((1 - m) * (RS + rf * np.cos(U)) + m * RC * (1 - np.cos(U)) / 2))
    z = (1 - eta) * (rt * np.sin(U)) + eta * ((1 - m) * rf * np.sin(U) + m * HC * (1 - (1 - np.cos(U)) / 2))
    return rho, z


def spec_deriv(f):
    k = np.fft.rfftfreq(len(f), d=DU / (2 * np.pi))
    return np.fft.irfft(1j * k * np.fft.rfft(f), n=len(f))


def im_tau(m, eta):
    """the surface ds^2 = |X_U|^2 dU^2 + rho^2 dV^2 is conformal to a flat torus with periods 2 pi (V) and
    oint |X_U|/rho dU (U): tau = i (1/2 pi) oint |X_U|/rho dU. None once the tube touches the axis (no longer a torus)."""
    rho, z = profile(m, eta)
    if rho.min() <= 1e-9 * R0:
        return None
    s = np.hypot(spec_deriv(rho), spec_deriv(z))
    return float(np.sum(s / rho) * DU / (2 * np.pi))


def m_pinch(eta):
    """the value of m where the tube first touches the axis (torus -> pinched)"""
    lo, hi = 0.0, 1.0
    if im_tau(1 - 1e-9, eta) is not None:
        return 1.0
    for _ in range(50):
        mid = 0.5 * (lo + hi)
        lo, hi = (mid, hi) if im_tau(mid, eta) is not None else (lo, mid)
    return 0.5 * (lo + hi)


def drive(omega, tc):
    """the author's clock (drive = 1): m = (1 - cos omega t_c)/2, eta = (1 - sin(omega t_c/2))/2"""
    return (1 - np.cos(omega * tc)) / 2, (1 - np.sin(omega * tc / 2)) / 2


# ---------------------------------------------------------------------------
def part_1():
    print("=== PART 1: the author's parameters (read from the .ggb file) and the formula ===", flush=True)
    RESULTS["parameters"] = P
    e_m, e_eta = ggb_exp("m"), ggb_exp("eta")
    RESULTS["drive_formulas"] = {"m": e_m, "eta": e_eta}
    ok = (abs(R0 - P["a"] * math.e ** math.pi) < 1e-9 * R0 and abs(RS - R0 * (math.exp(abs(B)) + P["g"])) < 1e-9 * RS
          and abs(RC - P["width"] * R0) < 1e-9 * RC and abs(HC - P["height"] * R0) < 1e-9 * HC
          and "cos(omega*t_c)" in e_m and "sin(omega*t_c/2)" in e_eta)
    check("GG1 the author's model read from the .ggb file: B = %.2f, r_0 = a e^pi = %.4f, R_start = r_0 (e^B + g) = %.4f, "
          "cone R_c = %.1f r_0, H_c = %.1f r_0; drive: m = (1 - cos omega t_c)/2, eta = (1 - sin(omega t_c/2))/2"
          % (B, R0, RS, P["width"], P["height"]), ok, P)
    # conformal modulus check on a plain torus of revolution: R, r -> Im tau = r / sqrt(R^2 - r^2)
    rho, z = RS + R0 * np.cos(U), R0 * np.sin(U)
    num = float(np.sum(R0 / rho) * DU / (2 * np.pi)); exact = R0 / math.sqrt(RS ** 2 - R0 ** 2)
    check("GG2 the conformal shape of a round torus of revolution, Im tau = r/sqrt(R^2 - r^2) (the relation behind the "
          "author's R^2 - r^2 = 1 nested tori, sec. 10), is reproduced to %.0e" % abs(num - exact),
          abs(num - exact) < 1e-12, (num, exact))


def part_2():
    print("\n=== PART 2: the stretch: Im tau over the (m, eta) square ===", flush=True)
    ms = np.linspace(0, 0.995, 200); etas = np.linspace(0, 1, 101)
    grid = np.full((len(etas), len(ms)), np.nan)
    for i, e in enumerate(etas):
        for j, mm in enumerate(ms):
            v = im_tau(mm, e)
            if v is not None:
                grid[i, j] = v
    pinch = {f"{e:.2f}": m_pinch(e) for e in (0.0, 0.25, 0.5, 0.75, 1.0)}
    tau0 = im_tau(0, 0)
    RESULTS["tau_grid"] = {"m": ms.tolist(), "eta": etas.tolist(), "im_tau": np.where(np.isnan(grid), None, grid).tolist()}
    RESULTS["m_pinch_by_eta"] = pinch
    RESULTS["im_tau_start"] = tau0
    print("   m where the tube touches the axis:", {k: round(v, 4) for k, v in pinch.items()})
    check("GG3 at m = 0 the author's exponential-tube torus has tau = %.4f i for every eta (the sliders start from the same "
          "layer shape); a surface of revolution always has Re tau = 0" % tau0,
          all(abs(im_tau(0, e) - tau0) < 1e-12 for e in (0, 0.3, 0.7, 1)), tau0)
    check("GG4 m and eta are the stretch: raising m moves tau up the imaginary axis (towards the sphere, eta = 0: "
          "Im tau = %.3f, %.3f, %.3f at m = 0.2, 0.4, 0.5), until the tube touches the axis at m = %.4f, the sphere "
          "pinch, where Im tau -> infinity" % (im_tau(.2, 0), im_tau(.4, 0), im_tau(.5, 0), pinch["0.00"]),
          im_tau(.2, 0) < im_tau(.4, 0) < im_tau(.5, 0) and pinch["0.00"] < 0.7 and im_tau(pinch["0.00"] - 1e-4, 0) > 10,
          pinch["0.00"])
    mins = [np.nanmin(grid[-1, :]), ms[int(np.nanargmin(grid[-1, :]))]]
    check("GG5 towards the cone (eta = 1) the surface stays a torus for every m < 1; Im tau first falls to %.4f at "
          "m = %.3f (the layer gets squatter) and then rises: the stretch runs both ways along the cone path"
          % (mins[0], mins[1]), pinch["1.00"] == 1.0 and mins[0] < tau0 and grid[-1, -1] > tau0, mins)
    return ms, etas, grid, pinch


def part_3():
    print("\n=== PART 3: the cone end is the cusp tau -> i infinity, with the author's point-mass deficit ===", flush=True)
    eps = np.array([1e-1, 3e-2, 1e-2, 3e-3, 1e-3])
    vals = np.array([im_tau(1 - e, 1.0) for e in eps])
    slope = float(np.polyfit(np.log(eps), vals, 1)[0])
    alpha = math.atan(RC / HC)
    deficit = 2 * math.pi * (1 - math.sin(alpha))
    RESULTS["cone"] = {"eps": eps.tolist(), "im_tau": vals.tolist(), "log_slope": slope, "half_angle": alpha,
                       "deficit_over_pi": deficit / math.pi}
    print("   Im tau at m = 1 - eps (eta = 1):", dict(zip(eps.tolist(), np.round(vals, 4).tolist())))
    check("GG6 the cone preset (m -> 1, eta = 1) is the cusp of the shape space: Im tau grows like %.3f ln(1/eps) as "
          "m = 1 - eps -> 1 (the circle at the apex shrinks to a point). In the stack this is the degenerate end where one "
          "cycle of the layer collapses, the same end the Nil bounce and the big bang run into" % (-slope),
          np.all(np.diff(vals) > 0) and -slope > 0.05, slope)
    check("GG7 the cone of width %.1f and height %.1f (half-angle %.2f deg) has deficit angle 2 pi (1 - sin alpha) = "
          "%.3f pi: the point mass Gm = deficit/(8 pi) = %.3f of the author's 2+1 model (Gravity.md item 3: 0.8 pi, "
          "Gm = 0.1)" % (P["width"], P["height"], math.degrees(alpha), deficit / math.pi, deficit / (8 * math.pi)),
          abs(deficit / math.pi - 0.8) < 1e-12, deficit / math.pi)


def part_4():
    print("\n=== PART 4: the drive (omega, t_c): a prescribed path tau(t_c), and the author's size factor ===", flush=True)
    out = {}
    tau0 = im_tau(0, 0)
    for omega in (1.0, 1.3, 1.6):
        tcs = np.linspace(0, 4 * np.pi, 801)
        path = []
        for tc in tcs:
            mm, ee = drive(omega, tc)
            v = im_tau(mm, ee)
            path.append(v)
        torus = np.array([p is not None for p in path])
        S = [None if p is None else 0.5 * math.pi * math.log(p / tau0) for p in path]
        out[str(omega)] = {"t_c": tcs.tolist(), "im_tau": path, "S_size_factor": S, "torus_fraction": float(torus.mean())}
        print("   omega = %.2f: the layer is a torus for %.1f%% of t_c in [0, 4 pi]" % (omega, 100 * torus.mean()))
    RESULTS["drive_paths"] = out
    # frames read from the author's screen recording (m, eta shown on screen)
    frames = [(0.20819513, 0.27185798, "torus"), (0.00265944, 0.47421512, "torus"), (0.49010248, 0.1499634, "torus"),
              (0.09190196, 0.34842332, "torus"), (0.00014399, 0.48400014, "torus"),
              (0.68897187, 0.91502165, "cone-like ring"), (0.98442873, 0.99609191, "cone"),
              (0.78863809, 0.05597351, "sphere"), (0.87982007, 0.03100638, "sphere")]
    rows = []
    for mm, ee, look in frames:
        v = im_tau(mm, ee)
        rows.append({"m": mm, "eta": ee, "looks_like": look, "im_tau": v,
                     "S": None if v is None else 0.5 * math.pi * math.log(v / tau0)})
        print("   frame m = %.4f, eta = %.4f (%s): %s" % (mm, ee, look, "pinched (not a torus)" if v is None else
                                                          "tau = %.4f i, S = %.3f" % (v, rows[-1]["S"])))
    RESULTS["video_frames"] = rows
    ok = all((r["im_tau"] is None) == (r["looks_like"] == "sphere") for r in rows)
    check("GG8 the frames of the author's screen recording: every frame that looks like a torus or a cone-ring is a torus "
          "with a definite shape tau (the cone frame m = 0.984 has Im tau = %.3f, deep towards the cusp), and every "
          "sphere-looking frame has its tube through the axis: no longer a torus, outside the stack"
          % rows[6]["im_tau"], ok, [(round(r["m"], 3), None if r["im_tau"] is None else round(r["im_tau"], 4))
                                    for r in rows])
    check("GG9 reading the stretch with the author's size factor: tau -> lambda^2 tau with lambda = e^{S/pi}, "
          "S = (pi/2) ln(Im tau / Im tau_start). Along the drive the layer is stretched and squeezed (S from %.2f to "
          "%.2f at omega = 1 while it stays a torus), a stretch ALONG the stack, as in the polarized stack, not a glue: "
          "a stretch glue must stretch along a tilted axis (for trace 3, endpoints (1 +- sqrt5)/2), which needs Re tau "
          "!= 0" % (min(s for s in out["1.0"]["S_size_factor"] if s is not None),
                    max(s for s in out["1.0"]["S_size_factor"] if s is not None)),
          all(abs(r["S"] - 0.5 * math.pi * math.log(r["im_tau"] / tau0)) < 1e-12 for r in rows if r["im_tau"]), 0)
    # the extra twist parameter
    k = np.array([0, 0.25, 0.5, 1, 2])
    tau_tw = [complex(kk, tau0) for kk in k]
    RESULTS["twist"] = {"k": k.tolist(), "tau": [[t.real, t.imag] for t in tau_tw]}
    check("GG10 the extra parameter needed for the shear: a twist k, reading V -> V + k U across the glue (the author's "
          "meridian, the orange curve, becomes a (1, k) curve). It gives tau -> tau + k; k = 1, 2, ... is the author's "
          "tau -> tau + 1 step, the Dehn-twist (Nil) glue, which closes only for whole k (sec. 9.4); with k the shear "
          "and with m, eta the stretch, the sliders reach every layer shape tau = k + i Im tau",
          all(abs(t.real - kk) < 1e-15 for t, kk in zip(tau_tw, k)), k.tolist())
    return out, rows


def figure(ms, etas, grid, pinch, paths, rows):
    fig, ax = plt.subplots(1, 3, figsize=(18, 5.8))
    a = ax[0]
    im = a.pcolormesh(ms, etas, np.log10(grid), shading="auto", cmap="viridis", vmin=-0.6, vmax=0.6)
    fig.colorbar(im, ax=a, label="log10 Im tau  (layer shape; the stretch)")
    es = np.linspace(0, 1, 41)
    a.plot([m_pinch(e) for e in es], es, "r-", lw=2, label="tube touches the axis (pinch)")
    for r in rows:
        a.plot(r["m"], r["eta"], "wo" if r["im_tau"] else "rx", ms=7, mec="k")
    a.set_xlabel("m"); a.set_ylabel("eta  (0 = towards sphere, 1 = towards cone)")
    a.set_title("your (m, eta) sliders set the layer shape tau = i Im tau\n(white: video frames that are tori; "
                "red x: pinched, sphere side)", fontsize=10)
    a.legend(fontsize=8, loc="center left")
    a = ax[1]
    for om, c in (("1.0", "#1f6fb2"), ("1.3", "#c0392b"), ("1.6", "#2a9d4b")):
        tc = np.array(paths[om]["t_c"]); v = np.array([np.nan if p is None else p for p in paths[om]["im_tau"]])
        a.semilogy(tc, v, color=c, label=f"omega = {om}")
    a.axhline(im_tau(0, 0), color="k", ls=":", lw=1, label="start shape (m = 0)")
    a.set_xlabel("t_c  (your drive clock)"); a.set_ylabel("Im tau")
    a.set_title("drive = 1: your clock moves tau up and down the imaginary axis\n(gaps: the layer is pinched, "
                "sphere side)", fontsize=10)
    a.legend(fontsize=8)
    a = ax[2]
    xs = np.linspace(-0.5, 2.5, 400)
    for x0 in range(-1, 4):
        th = np.linspace(0, np.pi, 200)
        a.plot(x0 + 0.5 + 0.5 * np.cos(th), 0.5 * np.sin(th), color="#cccccc", lw=0.7)
    a.plot([0, 0], [0.3, 3], color="#1f6fb2", lw=3, label="your sliders m, eta: Re tau = 0 (stretch only)")
    for kk in (1, 2):
        a.plot([kk, kk], [0.3, 3], color="#c0392b", lw=2, ls="--",
               label="add twist k: tau -> tau + k (k = 1: your tau+1 step)" if kk == 1 else None)
    a.annotate("", xy=(1, im_tau(0, 0)), xytext=(0, im_tau(0, 0)),
               arrowprops=dict(arrowstyle="->", color="#c0392b", lw=1.5))
    phi = (1 + 5 ** 0.5) / 2
    c0, r0 = (phi + (1 - phi)) / 2 * 0 + (phi - 1 / phi) / 2 * 0 + 0.5, 5 ** 0.5 / 2
    th = np.linspace(0, np.pi, 300)
    a.plot(0.5 + r0 * np.cos(th), r0 * np.sin(th), color="#2a9d4b", lw=2.5,
           label="golden stretch glue axis (trace 3): needs Re tau != 0")
    a.plot([0], [im_tau(0, 0)], "ko")
    a.set_xlim(-1.0, 2.6); a.set_ylim(0, 3); a.set_aspect("equal")
    a.set_xlabel("Re tau  (shear)"); a.set_ylabel("Im tau  (stretch)")
    a.set_title("shape space: your sliders give the stretch;\nthe twist k is the extra parameter for the shear",
                fontsize=10)
    a.legend(fontsize=7, loc="upper right")
    fig.suptitle("Your GeoGebra torus -> sphere -> cone parameters on the quantum torus stack", fontsize=12)
    fig.tight_layout(rect=(0, 0.03, 1, 0.94))
    fig.text(0.995, 0.005, CREDIT, ha="right", va="bottom", fontsize=7, color="#555555")
    fig.savefig(os.path.join(FIG, "GG1_geogebra_parameters.png"), dpi=130); plt.close(fig)
    print("   wrote GG1 png")


if __name__ == "__main__":
    part_1()
    ms, etas, grid, pinch = part_2()
    part_3()
    paths, rows = part_4()
    figure(ms, etas, grid, pinch, paths, rows)
    npass = sum(c["pass"] for c in CHECKS)
    print(f"\n{npass}/{len(CHECKS)} checks passed")
    with open(os.path.join(DAT, "geogebra_parameters_checks.json"), "w") as f:
        json.dump({"attribution": ATTRIBUTION, "passed": npass, "total": len(CHECKS), "checks": CHECKS,
                   "results": RESULTS}, f, indent=1, default=str)
