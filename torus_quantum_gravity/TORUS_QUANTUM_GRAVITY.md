# Torus quantum gravity: extending *Unfolding and torus geometry* to 2+1 gravity

**Author: Shaimaa Said Soltan**

**Summary of what is done for quantum gravity:** [QUANTUM_GRAVITY_SUMMARY.md](QUANTUM_GRAVITY_SUMMARY.md)

**Builds on:** Shaimaa Said Soltan, *Unfolding and torus geometry* (2026), Sections 17–21, https://github.com/shaimaasultan/Unfolding-and-torus-geometry
**AI assistance:** Anthropic Claude, for mathematical derivations, calculations, verification code, figures and document preparation (December 2026).
**Copyright and license:** © 2026 Shaimaa Said Soltan. Text, figures and GeoGebra construction: [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Scripts: MIT. See [How to cite](#how-to-cite).
**Code:** [`scripts/tqg_model.py`](scripts/tqg_model.py). It runs in about 3 minutes and passes **50/50 checks**, recorded in [`data/checks.json`](data/checks.json).

---

## 0. The idea in one paragraph

Section 18 of the note builds a **2+1-dimensional** history: a time-indexed stack of torus surfaces. It ends by saying what is missing: *"A physical evolution law for A, B, R, S, a matter model … remain to be supplied"* (§18.8). This dimension and topology are not a random choice. **2+1 gravity on a torus × time is the best-understood exactly solvable model of quantum gravity** (Witten 1988; Moncrief 1989; Carlip 1998). Solving it fills that gap:

1. Einstein's equations **determine** the torus evolution. Of the note's shape data, only one complex number is physical: the modulus τ, which Section 21 already computes from (R, B). Gravity moves τ along a **hyperbolic geodesic**, and the clock is **logarithmic** (ln t).
2. The author's **cone** endpoint is a **point mass** (deficit angle = 8πGm). The **sphere** endpoint needs a total deficit of 4π. The note found that torus → sphere passes through singular stages, and that is required: Geroch's theorem forbids smooth topology change.
3. With a negative cosmological constant, the **meridian/parallel** distinction becomes the difference between **a black hole (BTZ) and empty thermal AdS**. Both are solid tori.
4. **Quantum:** the wavefunction of the torus universe lives on the modular surface SL(2,ℤ)\ℍ. Its scattering matrix is built from the **Riemann zeta function**, and its resonances sit at the **zeta zeros**. This connects the model's gravity to the zeta-zero theme already in Section 21, by a different and exact route.

---

## 1. What can be done, and what cannot

| | Status | Notes |
|---|---|---|
| Classical gravity on the torus stack (Λ = 0, Λ < 0) | **Done and verified** | Exact vacuum solutions, checked symbolically (all Riemann components = 0) |
| Evolution law for the note's free functions R(t), B(t) | **Done**, for the gauge-invariant combination | Gravity fixes τ₂(R, B). The remaining shape freedom is unphysical (conformal gauge). |
| Matter | **Done for point particles** (= the note's cones) | Fields and strings coupled to gravity are not done |
| Quantum gravity of the torus universe | **Done in the standard reduced-phase-space quantization** | Operator-ordering ambiguity remains (as in the literature, §6.5) |
| Black holes, entropy | **Done for Λ < 0** (BTZ, Hawking–Page, Cardy) | Pure AdS₃ gravity may not be a complete consistent quantum theory (open problem) |
| **Quantum gravity in our 3+1-dimensional world** | **Cannot be done here, or by anyone yet** | 3+1 gravity has local gravitons, so the exact solvability is lost. The torus model can only provide a minisuperspace (T³ cosmology) sector; see §7. |
| Showing the torus model *is* a theory of everything, or predicts new 3+1 physics | **Cannot be claimed** | Nothing below proves it, and I won't say it does |
| Asking other AI models | **Not possible from this environment** | I have no channel to other models. I checked the key formulas against the primary literature instead (references). For publication, the right reviewers are human 2+1 gravity specialists. |

What these results are: the physics of 2+1 torus gravity is established literature. **The new contribution here is the explicit bridge** from the author's constructions (R, B, A, h(S), cones, spheres, meridian/parallel, zeta) to that physics, with every link computed and checked.

---

## 2. Dictionary: the torus model ↔ 2+1 gravity

| Author's object (section) | Gravity meaning | Check |
|---|---|---|
| Stack of torus slices, metric (18.14) | Spacetime T² × ℝ; slices are CMC (constant-mean-curvature) time slices | B1 |
| Shape controls R, B, r₀ | Only the **modulus** τ = i L/2π (§21, eq. 21.2) is physical. The rest is conformal gauge. | A1–A3 |
| Free laws R(t), B(t) | Fixed by Einstein: τ(t) is a hyperbolic geodesic, Im τ ∝ t | B2–B6, C1–C3 |
| Logarithmic phase h(S) = S ln S/π | The natural gravitational clock is σ = ln t (geodesic arclength in moduli space) | B3 |
| Integer windings (n, p), rational A = p/d returns (§17.1, §19) | Homology classes / closed geodesics; mixed by the modular group SL(2, ℤ) of large diffeomorphisms | §3.3 |
| Cone endpoint (§20) | Point particle, deficit δ = 8πGm | D1 |
| Sphere endpoint (§20) | Requires total deficit 4π (Gauss–Bonnet) or Λ > 0 | D2 |
| Torus ↔ sphere morph through singular stages (§20.8) | Topology change: forbidden smoothly (Geroch), possible only via singularities or quantum tunnelling | §4 |
| Meridian vs parallel (§20.6) | Which cycle is filled in: BTZ black hole vs thermal AdS | E1–E3 |
| Zeta zeros (§21) | Poles of the quantum torus-universe S-matrix | F4–F7 |

---

## 3. Classical gravity determines the torus

### 3.1 The physical content of a torus slice is τ

For the note's torus (eq. 17.1), $\rho(u)=r_0e^{B\sin u}$, $d(u)=R+\rho\cos u$, Section 21 builds the conformal coordinate
$$\xi(u)=\int_0^u\frac{\sqrt{E(s)}}{d(s)}ds,\qquad \tau=\frac{i\,\xi(2\pi)}{2\pi},\qquad ds^2=(2\pi d)^2|d\zeta|^2 .$$

In 2+1 vacuum gravity with Λ = 0, the constant-mean-curvature slices of a torus universe are **intrinsically flat** (Moncrief). The curved embedded shape in ℝ³ is therefore a conformal rescaling of the physical slice. Only τ and the total area carry gravitational information. This is consistent: the embedded torus has total Gaussian curvature exactly 0 (Gauss–Bonnet, χ = 0, check A3), so a flat metric exists in its conformal class.

* B = 0: $\operatorname{Im}\tau = r_0/\sqrt{R^2-r_0^2}$ (check A1).
* τ₂ decreases strictly with R for every B tested, so R ↔ τ₂ is one-to-one (A2).
* The note's Figure 8 torus (r₀ = 1, B = 0.55, R = 2.6) has **τ = 0.4935 i**.

### 3.2 Einstein's equations: the modulus moves on a hyperbolic geodesic

The general flat (vacuum) torus universe can be written, with x, y ∈ [0, 1),
$$ds^2=-dt^2+(a_1dx+a_2dy)^2+t^2(b_1dx+b_2dy)^2 .$$
All its Riemann components vanish (check B1, symbolic). Its modulus is
$$\tau(t)=\frac{a_2+i\,t\,b_2}{a_1+i\,t\,b_1},\qquad \text{Area}(t)=|a_1b_2-a_2b_1|\,t .$$

* τ(t) traces a **semicircle orthogonal to the real axis**, a geodesic of the hyperbolic (Poincaré) metric (B6). Its endpoints are a₂/a₁ at the Big Bang and b₂/b₁ at late times (B4, B5).
* It moves at **unit hyperbolic speed in ln t** (B3). The gravitational clock is logarithmic.
* This is exactly the flow of the Moncrief–Carlip reduced Hamiltonian in York time T = −1/t,
  $$H=\frac{\tau_2\,|p|}{|T|},$$
  checked by integrating Hamilton's equations (B2, error < 10⁻⁷).

**Figure:** [`figures/B_modulus_geodesic.png`](figures/B_modulus_geodesic.png). Left: the geodesic in the upper half-plane. Right: the same history in the moduli space, where it keeps bouncing between walls. Each bounce is a large diffeomorphism (an SL(2, ℤ) relabelling of the meridian and parallel).

### 3.3 The note's free radius law is now determined

A surface of revolution has a rectangular conformal structure (Re τ = 0), so its gravitational history is the vertical geodesic τ = iκt. Solving τ₂(R(t), B) = κt gives the **Einstein-determined radius law**. For B = 0 it is in closed form (C2):
$$\boxed{R(t)=r_0\sqrt{1+\frac{1}{\tau_2(t)^2}}}\qquad\text{(using the representative }\tau_2\le 1).$$
For B ≠ 0 it is solved numerically (C1). With B = 0.55, the regular-torus bound allows any τ₂ up to 724, so every moduli point can be embedded (C3).

**Figure:** [`figures/C_gravity_radius_law.png`](figures/C_gravity_radius_law.png).

**A new result: early and late tori have the same shape.** The S-transformation τ → −1/τ (swapping meridian and parallel) maps τ = iκt to τ = i/(κt). So a fat-tube torus and a thin-tube torus are the **same physical universe**. In the figure, t = 0.1 and t = 10 have identical shape (R = 11.57). The square torus at t = 1/κ is the self-dual turning point. What distinguishes the two is the area, which grows ∝ t; multiply the drawn shapes by √t for true size.

**Interactive version:** [`geogebra/geogebra_torus_gravity_drive_3D.ggb`](geogebra/geogebra_torus_gravity_drive_3D.ggb) adds **drive = 2 (gravity)** to the author's unified torus/sphere/cone file. The clock t_c becomes log-time ln t = t_c − 2π, and R is solved live from τ₂(R, B) by five Newton steps on GeoGebra integrals. Guide: [`geogebra/geogebra_torus_gravity_drive_README.txt`](geogebra/geogebra_torus_gravity_drive_README.txt). Generator checks: 2,121 pass, worst error 3·10⁻¹³. In GeoGebra itself the values match an independent solve to about 10⁻⁹.

The note's winding results also get a gravitational reading. A rational A = p/d gives a closed winding. In gravity these are the closed geodesics of the flat slice, one for each homology class (p, d). The modular group permutes them, which is why "which loop is the meridian" is not physical. Irrational A gives a dense orbit, matching §18.6.

---

## 4. Matter: cones are particles, the sphere is a closed universe

In 2+1 gravity a point mass m produces no force. Instead it cuts a wedge out of space, leaving a **cone** with deficit angle δ = 8πGm (Deser–Jackiw–'t Hooft). The note's exact cone endpoint $(x^2+y^2)/R_c^2=(1-z/H_c)^2$ unrolls to a sector with
$$\delta=2\pi\Big(1-\frac{R_c}{\sqrt{R_c^2+H_c^2}}\Big),\qquad Gm=\frac{\delta}{8\pi}.$$
For the note's defaults (R_c = 1.5, H_c = 2), **δ = 0.8π and Gm = 0.1** in units c = 1 (check D1).

For a closed flat-with-cones universe, Gauss–Bonnet requires Σδᵢ = 2πχ (D2):
* **torus** (χ = 0): no matter needed. Vacuum torus universes exist; that is §3.
* **sphere** (χ = 2): the deficits must total **4π**. A sphere universe needs matter (or Λ > 0, which gives de Sitter space).

So a **torus → sphere morph must create matter or a cosmological constant**. It also cannot be smooth: Geroch's theorem (1967) says the topology of compact spatial slices cannot change in a smooth Lorentzian spacetime without closed timelike curves. The note's own finding (§20.1, §20.8) that the morph passes through pinched, singular or non-injective stages is therefore **what gravity requires**, not a defect of the construction. Quantum mechanically, such transitions can still be discussed as tunnelling (Euclidean) amplitudes. That is beyond this note.

---

## 5. Negative cosmological constant: black holes are solid tori

With Λ = −1/ℓ², the Euclidean geometries whose boundary is a torus with modulus τ are **solid tori**. A solid torus fills in exactly one cycle of the boundary torus:

* filling the **spatial (parallel) circle** → **thermal AdS₃**, $\ln Z=\frac{c}{12}2\pi\tau_2$;
* filling the **time (meridian) circle** → the **BTZ black hole**, obtained by τ → −1/τ, $\ln Z=\frac{c}{12}\frac{2\pi}{\tau_2}$;

where c = 3ℓ/2G is the Brown–Henneaux central charge.

Checks:
* E1: the two contributions exchange dominance exactly at the **square torus τ = i**, i.e. β = 2πℓ. This is the Hawking–Page transition.
* E2: the black-hole entropy from thermodynamics equals the Bekenstein–Hawking area law, S = 2πr₊/4G.
* E3: it also equals the **Cardy formula** of a 2D CFT, the standard microscopic count of black-hole states.

**Figure:** [`figures/E_hawking_page.png`](figures/E_hawking_page.png).

The author's distinction "meridian vs parallel", and the inner-branch picture ") ( → )( → ()" where a circle closes off (§20.5), is the geometric heart of this transition. A black hole is the torus whose time circle shrinks to a point in the interior. The full Maloney–Witten partition function sums over all SL(2, ℤ) choices of which cycle is filled.

---

## 6. Quantum gravity of the torus universe

### 6.1 Wheeler–DeWitt equation

Quantizing the reduced Hamiltonian H = τ₂|p|/|T| gives Ĥ = |T|⁻¹ Δ₀^{1/2}, where
$$\Delta_0=-\tau_2^2\left(\partial_{\tau_1}^2+\partial_{\tau_2}^2\right)$$
is the hyperbolic Laplacian. In the logarithmic clock σ = ln t the Schrödinger equation is
$$i\,\partial_\sigma\Psi(\tau,\sigma)=\sqrt{\Delta_0}\;\Psi(\tau,\sigma).$$

Large diffeomorphisms are gauge symmetries, so Ψ must be invariant under SL(2, ℤ): Ψ(τ+1) = Ψ(−1/τ) = Ψ(τ). **The quantum torus universe is a quantum particle on the modular surface.**

### 6.2 Spectrum

The spectrum has three parts:
* the constant state;
* a **continuous spectrum** ω = √(¼ + r²), with eigenfunctions the Eisenstein series E(τ, ½ + ir);
* discrete **Maass cusp forms**, the "bound states" of the quantum torus universe. The first is at r ≈ 9.5337 (literature value, Hejhal; not recomputed here).

The script evaluates the completed Eisenstein series from its Fourier expansion. It checks that it is modular invariant to 10⁻³³ (F1, F2) and that it solves the Wheeler–DeWitt eigen-equation ΔE = s(1−s)E (F3).

### 6.3 The S-matrix of a torus universe is made of the Riemann zeta function

Near the cusp (Im τ → ∞: a torus degenerating into a long thin tube, the note's "horn/thin" limits), every eigenfunction looks like
$$E\big(\tau,\tfrac12+ir\big)\approx y^{1/2+ir}+\varphi\big(\tfrac12+ir\big)\,y^{1/2-ir},\qquad \varphi(s)=\frac{\xi(2s-1)}{\xi(2s)},\quad \xi(s)=\pi^{-s/2}\Gamma(s/2)\zeta(s).$$

Physically, a universe comes in from the Big-Bang cusp (t → 0), bounces off the self-dual region near τ = i, and leaves into the late-time cusp. φ is its **reflection amplitude**.

* **Unitarity:** |φ(½ + ir)| = 1 exactly (F4).
* **Resonances at the zeta zeros:** φ has poles exactly at s = ρ/2 for every nontrivial zeta zero ρ = ½ + iγ (F5, first 8 zeros, residual < 10⁻³⁰). In the energy variable these are **resonances at r = γ/2 + i/4**: r = 7.067, 10.511, 12.505, 15.212, 16.468, … (+ i/4).
* **Primes in the bounce:** the phase derivative splits exactly (F6) into a smooth part, from the Γ factor (geometry of the cusp), and an arithmetic part:
  $$\frac{d\arg\varphi}{dr}=\underbrace{2\ln\pi-2\,\mathrm{Re}\,\psi(\tfrac12+ir)}_{\text{geometry}}\;\underbrace{-\,4\,\mathrm{Re}\,\frac{\zeta'}{\zeta}(1+2ir)}_{=\,4\sum_n \Lambda(n)\,n^{-1}\cos(2r\ln n):\ \text{primes}}$$
* **Quantum bounce delay:** a wave packet (r ≈ 12) is evolved through the bounce. Its delay relative to the classical bounce at Im τ = 1 is **Δ(ln t) = 3.00**, matching the packet-averaged Wigner formula −⟨∂ arg φ/∂r⟩ / ⟨∂ω/∂r⟩ to within 1% (F7). The packet's energy spread matters because of the prime oscillations: at its central energy alone, the delay formula gives 1.96.

**Figure:** [`figures/F_quantum_scattering_zeta.png`](figures/F_quantum_scattering_zeta.png).

These facts about scattering on the modular surface are established mathematics (Selberg; Faddeev–Pavlov; Gutzwiller 1983). Reading them as the quantum dynamics of a 2+1 torus universe uses the standard Moncrief–Carlip quantization.

**Relation to the note's Section 21:** Section 21 reaches zeta values through the Weierstrass map ℘′. Here zeta enters through modular invariance of the gravitational wavefunction. These are **different constructions**. The result here neither proves nor uses anything about the Riemann hypothesis. If RH holds, all resonances lie exactly on Im r = ¼.

### 6.4 Why this counts as quantum gravity, and its limits

This is a complete, unitary, diffeomorphism-invariant quantization of spacetime geometry for this topology. That is the content of "2+1 quantum gravity is solvable". Pure 2+1 gravity has **no local gravitons**: all its degrees of freedom are global (τ, area). That is exactly why it is solvable, and why it is a model rather than a theory of our world.

### 6.5 Open choices (stated, not hidden)

* **Operator ordering** in Ĥ (τ₂ and p do not commute). Carlip notes several inequivalent choices, and different choices shift the spectrum.
* Whether Ψ must be strictly invariant or may transform with a phase (a character) under SL(2, ℤ).
* Using √Δ₀ (the reduced phase-space quantization) versus the Wheeler–DeWitt second-order equation.
* Eisenstein states are not normalizable. Physical states are wave packets, as used in F7.

---

## 7. Toward 3+1: what the torus model could and could not become

The natural 3+1 analogue replaces T² by the **3-torus T³**. Its vacuum cosmologies are Kasner universes, $ds^2=-dt^2+\sum_i t^{2p_i}dx_i^2$ with Σpᵢ = Σpᵢ² = 1 (checked Ricci-flat symbolically, G1–G3). The moduli space becomes SL(3, ℤ)\SL(3, ℝ)/SO(3), and the analogous quantum problem involves SL(3, ℤ) Eisenstein series. That is a well-defined **minisuperspace** extension.

It would **not** be full 3+1 quantum gravity. Gravitational waves (local degrees of freedom) do not fit in any finite family of tori, and the full theory is non-renormalizable. No geometric construction, this one included, currently solves that. The honest claim for the torus model is therefore:

> **The author's 2+1 torus stack, with its free functions fixed by Einstein's equations, is an exactly solvable quantum gravity model. Its classical histories are hyperbolic geodesics of the torus modulus, its matter is the author's cones, its black holes are the author's meridian-filled solid tori, and its quantum scattering is governed by the Riemann zeta function.**

### Suggested next steps

1. ~~Add the Einstein-determined R(t) as a "gravity drive" mode in the GeoGebra unified file.~~ Done: `geogebra/geogebra_torus_gravity_drive_3D.ggb`. A follow-up could draw sheared tori, so that Re τ ≠ 0 geodesics can be shown too.
2. Torus with N cones: compute how point masses deform the moduli dynamics (2+1 gravity with particles is still solvable via holonomies).
3. Λ > 0 sphere slices (de Sitter) to complete the torus/sphere/cone triangle gravitationally.
4. The T³ minisuperspace (SL(3, ℤ)) version of §6.
6. **Done, the 3+1 torus stack:** [GOWDY_TORUS_STACK.md](GOWDY_TORUS_STACK.md) stacks the author's tori along a third spatial direction into a 3-torus universe (polarized Gowdy T³). It carries real gravitational waves, solves Einstein's equations exactly (18/18 checks), contains the 2+1 model as its uniform case, and has unitary quantum dynamics. It also carries the author's ℘′ quadrant colouring on every layer (§6 there). The unpolarized stack (§7 there) adds the second wave polarization: it twists the layers (Re τ ≠ 0) and makes the four colours unequal, by up to 13% of a layer's area. Gluing the stack's top layer to its bottom by the author's meridian ↔ parallel swap (§8 there) gives a flat quarter-turn 3-space. Its gravitational waves have half-integer wave numbers, and of the hyperbolic-plane symmetries only the rotation about the square torus τ = i survives. The Dehn-twist (Nil) and golden-map (Sol) gluings (§9 there) complete the set. In the Nil stack the torus shape bounces, β → −2−β, the basic step of BKL dynamics; the Sol stack has static layers along the golden geodesic. Your colouring obeys Y_top = (cτ+d)³·Y_bottom across every gluing. Finally, nesting the author's tori with R² − r² = 1 gives exactly the stereographic picture of S³ (§10 there). This yields a closed universe that runs from big bang to big crunch, made of two solid tori glued by the author's swap, with the square torus τ = i in the middle at all times and unitary quantum waves. The author's rotation factor (1+i)^S/e^{S/π} acts on that S³ as a Hopf-rotation symmetry (§10.1 there). With the growth removed, a 1:1 turn combined with τ → τ+1 cannot use 45° steps, because SL(2,ℤ) has no order-8 turn. The quarter turn plus τ+1 instead gives a smooth hexagonal torus stack (§10.2 there, 20/20 checks): the glue is a 60° turn of the hexagonal torus, with third-integer Bessel waves and one conserved rotation charge. §13 there states the general result: the SL(2,ℤ) gluing sets the topology, the allowed rotations, the wave spectrum and the one conserved charge, and polarized quantum evolution is unitary. It also states the conjecture that the quantum theory splits into one sector per gluing class, and lists the limits. §10.3 there quantises the hexagonal sector: with the rescaled field √t·w the evolution is unitary (Σ|β|² = 0.094), the naive variables are not, and the gluing constraint makes the rotation charge come in multiples of 3. §9.1 there quantises the Nil sector through its bounce: unitary with the rescaled field (β_n ~ 1/n, Σ‖β‖² = 0.32), not unitary in the naive variables. There the constraint lets the waves carry net momentum, balanced by the Nil charge A ∈ 2πℤ. §9.2 there quantises the Sol sector: it is unitary, and the golden twist gives one graviton polarisation a mass 2 ln φ/π. With that, linearised quantum evolution is unitary in every gluing class built. §7.1 there takes the unpolarized waves to first nonlinear order: the second polarisation is quantised on a wavy background, where the waves act as a potential V = 1/(4t²) + P_θ² − P_t² that mixes modes. The evolution stays unitary (rows of β fall like n⁻²). §7.2 adds the one-loop backreaction: its only divergence is a single local logarithm, removed by one counterterm, for Hadamard states. The corrected background is finite. §8.1 repeats both on the 90° (meridian ↔ parallel swap) stack: the second polarisation becomes a Möbius field with no zero mode, the evolution is unitary, and the renormalised source flips sign across the glue, so renormalisation respects the quarter turn. §10.4 does the same on the 60° hexagonal stack, glued by the author's normalised turn (1/√2 ± i/√2)^S at S = 4/3. There no polarized background fits, so both polarisations are quantised on a nonlinear background. The evolution is unitary (β ~ 1/k), the one-loop counterterm is local and turns with the glue, and the + and − handednesses agree to 10⁻⁹. The unnormalised (1+i)^S, or any shrink factor such as e^{−S/π}, makes the gluing a spiral and is not allowed. §13.5 unifies the rotated stacks under the author's turn rule. A turn of (1/√2 ± i/√2)^S acts on the layer shape as e^{∓iπS/2}, so the waves sit at k ∈ ℤ ∓ S/4. The closing turns S ∈ {0, 4/3, 2, 8/3, 4} give three layer-shape quantum theories (k ∈ ℤ, ℤ ± ⅓, ℤ + ½), all unitary and one-loop renormalisable. §8.2 runs the 90° stack fully unpolarized (unitary, β ~ 1/k, counterterm flipping sign with the glue). The author's ratio form ((1+i)^{π/S})/((1−i)^{π/S}) = e^{iπ²/(2S)} is the same turn rule with the growth cancelled automatically; in it the closing turns fall at S = 3π/2, π, 3π/4 and π/2. §9.3 adds the stretch (Sol) glues: with λ = e^{S/π}, the author's size factor, every 2cosh(S/π) ∈ ℤ closes (infinitely many universes); traces 3 and 4 are quantised fully unpolarized, unitary and one-loop renormalisable. §9.4 does the same for the Dehn-twist (Nil) glues τ → τ + m (m = 1, 2), so every kind of SL(2, ℤ) glue (turn, shear, stretch) is now quantised fully unpolarized at one loop. §13.6 tabulates the full classification. §13.7 takes on higher loops: the one-loop counterterm is, for every glue, the same shift of the layer area t → t + (ħ/2π) ln(N/μ) (the sigma-model Ricci-flow renormalisation of the shape space, verified to 10⁻³); the O(ħ²) propagator around the uniform 60°/90° stacks is renormalised by the same counterterm (to 5·10⁻⁶); and by SL(2, ℝ) symmetry all higher counterterms are area renormalisations that respect every glue (an argument, not a loop-by-loop calculation). All unpolarized runs (§8.2, §9.3, §10.4) impose the momentum constraint K = 0; the first 60°/90° runs did not and were corrected. §13.8 there lists what is done and not done for quantum gravity. §13.9 quantises the zero modes and the momentum constraint: K = P_lift + c·J exactly, with c set by the author's turn (−S/4), size factor (S/π²) or shear (m/2π), so the glue charge comes in units of 1/|c| (multiples of 3 at 60°, π²/S for a stretch). The zero modes are exact solutions of the quantum evolution, K = 0 is first-class, and it is preserved at one loop up to a 1/N truncation effect. §13.10 maps the author's GeoGebra torus → sphere → cone sliders onto the layer shape: m and η are the stretch (Im τ), the cone end is the cusp with deficit 0.8π (Gm = 0.1), and the shear needs one extra parameter, a twist k with τ → τ + k. §13.11 puts that twist into the quantum stack, starting from the author's GeoGebra layer shapes. The physics depends only on k/Im τ, the twist in units of the layer height. Evolution is unitary for k = 1, 2, 3 and for start shapes towards the sphere and towards the cone. Graviton pair creation grows with k/Im τ, from 0.43 to 2.39. §13.12 adds the twist to the square (swap), hexagonal and stretch stacks. On the square stack the twisted glue has trace k: k = ±1 gives the hexagonal stack of §10.2, k = ±2 the Nil shear, and |k| ≥ 3 the stretches; it is symmetric in k ↔ −k. §13.13 takes the first step beyond the two symmetries: waves running along each torus, labelled by the author's windings (p, d) with A = p/d. The full linearised Einstein equations are derived with no symmetry assumed. Each wave has two gravitons, the glue reshuffles the waves, and the evolution is unitary over the whole 3D lattice of waves (10/11 checks). §13.14 places the author's B as the up–down wave along the torus. In the shear and stretch stacks the waves along the torus are trapped: Landau levels for the shear, levels set by the golden norm for the stretch (12/12 checks, with a vacuum built for the whole trap). §13.15 gives the gravity time law for B, B(T) = c_J J₀(4K T^{1/4}) + c_Y Y₀(4K T^{1/4}), and adds it to the author's GeoGebra file as the `gravityB` switch. §13.16 does the same for A: a rational A = p/d picks the wave sin(d u − p v) along the author's path, with K_A² = 4π²(d²/Im τ + p² Im τ). It appears in the GeoGebra file as a ripple on the torus (6/6 checks for both laws). The glue T^k·G has trace tr G + k·c, so the twist moves a stack through the whole classification: the hexagonal turn becomes the 90° and 120° turns, a shear, and the stretches of trace 3, 4, 5, …. Every sector reached with |trace| ≤ 6 is quantised fully unpolarized and passes all checks (new runs: trace 5 and 6). The zero-mode and constraint quantisation of §13.9 passes 26/26.
5. Expert review by 2+1-gravity specialists before any publication claim.

---

## 8. Reproduce

```powershell
python -m pip install numpy scipy sympy mpmath matplotlib
python scripts/tqg_model.py
```
Output: `figures/*.png` and `data/checks.json` (50 named checks with value, target, tolerance).
```powershell
python scripts/create_gravity_drive_geogebra.py
```
Output: `geogebra/geogebra_torus_gravity_drive_3D.ggb` (reads the author's file from `geogebra/source/`, which it does not modify).

## References

* E. Witten, "2+1 dimensional gravity as an exactly soluble system", Nucl. Phys. B311 (1988) 46.
* V. Moncrief, "Reduction of the Einstein equations in 2+1 dimensions to a Hamiltonian system over Teichmüller space", J. Math. Phys. 30 (1989) 2907.
* S. Carlip, *Quantum Gravity in 2+1 Dimensions*, Cambridge University Press (1998); [arXiv:gr-qc/9209011](https://arxiv.org/abs/gr-qc/9209011); [arXiv:gr-qc/9807087](https://arxiv.org/abs/gr-qc/9807087); review [arXiv:gr-qc/9503051](https://arxiv.org/abs/gr-qc/9503051).
* V. Moncrief, [arXiv:gr-qc/9707032](https://arxiv.org/abs/gr-qc/9707032) (self-adjoint √Laplacian Hamiltonian).
* S. Deser, R. Jackiw, G. 't Hooft, "Three-dimensional Einstein gravity: dynamics of flat space", Ann. Phys. 152 (1984) 220.
* R. Geroch, "Topology in general relativity", J. Math. Phys. 8 (1967) 782.
* M. Bañados, C. Teitelboim, J. Zanelli, "The black hole in three-dimensional spacetime", PRL 69 (1992) 1849.
* A. Maloney, E. Witten, "Quantum gravity partition functions in three dimensions", JHEP 02 (2010) 029, [arXiv:0712.0155](https://arxiv.org/abs/0712.0155).
* L. D. Faddeev, B. S. Pavlov, "Scattering theory and automorphic functions" (1972); M. C. Gutzwiller, "Stochastic behavior in quantum scattering", Physica D 7 (1983) 341.
* D. Zagier, "Eisenstein series and the Riemann zeta function" (1981), for the Fourier expansion used in F1–F3.

## How to cite

Please cite this extension as:

> Soltan, Shaimaa Said. (2026). *Torus quantum gravity: extending Unfolding and torus geometry to 2+1 gravity*. GitHub. https://github.com/shaimaasultan/Unfolding-and-torus-geometry

and the underlying work as:

> Soltan, Shaimaa Said. (2026). *Unfolding and torus geometry*. GitHub. https://github.com/shaimaasultan/Unfolding-and-torus-geometry

```bibtex
@misc{soltan2026torusqg,
  author = {Soltan, Shaimaa Said},
  title = {Torus quantum gravity: extending Unfolding and torus geometry to 2+1 gravity},
  year = {2026},
  howpublished = {GitHub repository},
  url = {https://github.com/shaimaasultan/Unfolding-and-torus-geometry},
  note = {AI assistance: Anthropic Claude. Research content: CC BY 4.0; software: MIT}
}
@misc{soltan2026unfolding,
  author = {Soltan, Shaimaa Said},
  title = {Unfolding and torus geometry},
  year = {2026},
  howpublished = {GitHub repository},
  url = {https://github.com/shaimaasultan/Unfolding-and-torus-geometry},
  note = {Research content: CC BY 4.0; software: MIT}
}
```

For a particular result, also cite the section of this document (for example §6.3) and the check names in `data/checks.json`. The physics results attributed to other authors in the References keep their original attribution. The contribution of this work is their connection to the author's torus model.

