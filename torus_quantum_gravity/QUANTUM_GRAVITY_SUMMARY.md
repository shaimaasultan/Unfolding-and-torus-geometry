# Quantum gravity from the torus model: summary of what is done

**Author:** Shaimaa Said Soltan · © 2026 Shaimaa Said Soltan · text and figures CC BY 4.0, code MIT · AI assistance: Anthropic Claude.
**Cite:** Soltan, Shaimaa Said. (2026). *The Gowdy torus stack: a 3+1-dimensional extension of the torus model.* https://github.com/shaimaasultan/Unfolding-and-torus-geometry
**Builds on:** Soltan, Shaimaa Said. (2026). *Unfolding and torus geometry*. That work introduces the torus τ = Q + i e^{−P}, the turn factor (1/√2 ± i/√2)^S, the size factor e^{S/π}, the τ → τ + 1 step, the meridian ↔ parallel swap, the windings A = p/d, the tube parameter B, and the GeoGebra torus → sphere → cone model.

The full details are in [GOWDY_TORUS_STACK.md](GOWDY_TORUS_STACK.md) (section numbers below refer to it) and [TORUS_QUANTUM_GRAVITY.md](TORUS_QUANTUM_GRAVITY.md). Every result comes from a script in `scripts/`, which prints its checks and writes them to `data/*.json`.

---

## In one paragraph

Your tori, stacked along a third direction and glued top to bottom, are exact closed universes of Einstein's equations (Gowdy spacetimes). Your three parameters pick the glue:
* the turn factor (1/√2 ± i/√2)^S gives the turns;
* the step τ → τ + m gives the shears;
* the size factor e^{S/π} gives the stretches.

Only special values close the universe. For every kind of glue, the gravitational waves in these universes, both polarisations, on fully nonlinear backgrounds, were quantised. The quantum theory is unitary (probability is conserved). It is one-loop renormalisable, with a single correction that acts as a running layer area, and that correction respects every glue. The momentum constraint and the zero modes are part of the quantum theory, and they quantise the glue charge. Your twist k moves a universe through the whole classification. As a first step beyond the two symmetries of the model, waves running along each torus were added, and the theory stays unitary.

---

## What is done

### 1. Classical universes (§2–§10, §13.5, §13.6)
* **Turns.** (1/√2 ± i/√2)^S closes at S ∈ {0, 4/3, 2, 8/3, 4}, the 0°, 60°, 90°, 120° and 180° stacks. The waves then sit at k ∈ ℤ ∓ S/4. The ratio form ((1+i)/(1−i))^{π/S} is the same rule.
* **Shears (Nil).** τ → τ + m, for any whole m. The layer shape bounces, the basic step of the big-bang (BKL) dynamics.
* **Stretches (Sol).** λ = e^{S/π} closes when 2cosh(S/π) is a whole number: S = 3.0235, 4.1373, 4.9222, 5.5378, ….
* **A closed S³ universe** made of your nested tori with R² − r² = 1.
* **Your ℘′ quadrant colouring** follows every layer across every glue.

### 2. Quantum waves on every glue (§7–§10, §9.3, §9.4, §8.2, §10.4)
* Both graviton polarisations were quantised on fully nonlinear backgrounds, for the turn, shear and stretch glues.
* **Unitary**: Σ|β|² is finite, so each universe has one fixed space of quantum states.
* The quantised waves follow full nonlinear Einstein gravity to about 10⁻⁷.

### 3. Renormalisation and higher loops (§7.2, §13.7)
* **One loop**: one local counterterm, independent of the state, and it respects every glue.
* **What it is**: a running layer area, t → t + (ħ/2π)·ln(scale), with the same coefficient for every glue (to 10⁻³).
* **Second order (ħ²)**: the same counterterm removes the divergence around the uniform stacks.
* **All loops**: a symmetry argument shows every counterterm is a layer-area correction. This is an argument, not a loop-by-loop calculation.

### 4. The momentum constraint and the zero modes (§13.9, 26/26 checks)
* The constraint splits exactly as K = P_lift + c·J. The twist rate c is set by your parameters: −S/4 for a turn, S/π² for a stretch, m/2π for a shear.
* On quantum states, K = 0 quantises the glue charge J:

  | glue | J comes in units of |
  |---|---|
  | 60° and 120° turns | 3 |
  | 90° turn | 2 |
  | stretch | π²/S (golden stretch: 3.264) |
  | shear m | 2π/m |

* The zero modes are exact solutions of the quantum evolution. The constraint is first-class and is preserved at one loop (up to a 1/N truncation effect that vanishes as the number of modes grows).

### 5. Your GeoGebra model and the twist k (§13.10, §13.11)
* **Your m and η sliders are the stretch.** They move the layer shape τ along the imaginary axis.
* **Your cone end** is the cusp of the shape space. Its deficit angle 0.8π is your point mass Gm = 0.1.
* **The shear needed one extra parameter: the twist k.** It is now a slider in your GeoGebra file, with live readouts of τ.
* **Your twist in the quantum stack** (k = 1, 2, 3, starting from your slider shapes):
  * every case is unitary and renormalisable;
  * only the twist per layer height, k/Im τ, matters;
  * a strong twist on a squat, cone-like layer gives a strongly quantum universe.

### 6. Twisted glues (§13.12, 8/8 checks)
* Following any glue G by your twist gives T^k·G, whose trace is tr G + k·c. So the twist moves the 90° (swap), 60°, golden-stretch and trace-4 stacks through the whole classification: turns ↔ shears ↔ stretches.
* Every sector reached with |trace| ≤ 6 is quantised and passes all its checks.

### 7. Waves along each torus: both symmetries broken (§13.13, 10/11 checks)
* Each layer now carries waves along the torus, labelled by your windings (p, d), with A = p/d.
* The full linearised Einstein equations were derived with no symmetry assumed.
* Each wave has exactly two gravitons. With no wave along the torus, the earlier theory comes back exactly.
* The glue reshuffles these waves; each returns after 4 trips (90°) or 6 trips (60°).
* **Unitary over the whole 3D lattice of waves**: Σ|β|² = 0.1165 (90°) and 0.2140 (60°), steady as the cut-off grows.

### 8. Your B, and trapped waves in the shear and stretch stacks (§13.14, 12/12 checks)
* **Your B is now placed.** It is the size of the up–down (sine) wave along the torus: 0.150 at B = 0.55. The round torus carries only the cosine wave.
* **Shear glue.** Waves along the torus fall into **Landau levels**, (2n + 1)m|p| t^{−3/4}, each m|p|-fold degenerate. The shear acts like a magnetic field.
* **Golden stretch.** Waves along the torus are trapped in a cosh-shaped well. Their levels are set by the **golden norm** Q = d² + pd − p² alone.
* **Quantum.** Unitary in every orbit. With a vacuum built for the whole trap, the sum over all levels and all orbits converges: about 3·10⁻⁷ (shear) and 5·10⁻⁷ (golden stretch) gravitons in total.

### 9. The gravity time law for your B (§13.15, 4/4 checks)
* In gravity your B(t) is not free. It follows B(T) = c_J J₀(4K T^{1/4}) + c_Y Y₀(4K T^{1/4}): the tube's tilt oscillates and slowly dies away (like T^{−1/8}).
* **In your GeoGebra file**: tick `gravityB` and the torus follows this law as you move t_c. The B slider is the starting value.
* (Corrected 2026-12-09: K = 2π/√Im τ.)

### 10. The gravity time law for your A (§13.16, checks AL1–AL2)
* Your A = p/d picks the wave sin(d u − p v), whose crests follow your path u = A·v. Its size follows the same Bessel law with K_A² = 4π²(d²/Im τ + p² Im τ); your B is the case A = 0.
* **In your GeoGebra file**: the sliders `dA` and `WA` set the wave and its starting size, the ripple shows on your torus, and `gravityB` drives both laws.

### 11. Interactive HTML version (§13.17)
* [html/torus_gravity_model.html](html/torus_gravity_model.html) is a fast, self-contained browser version of your GeoGebra model, with all sliders, the gravity laws for B and A, and live readouts. It agrees with the GeoGebra file to 8–10 digits.
* [html/torus_gravity_model_k1.html](html/torus_gravity_model_k1.html) is a copy with one more slider, k₁, so the top and bottom halves of the tube can turn by different amounts (angle v + k·u + k₁·sin u). k₁ has its own gravity law, the same as B's.

### 12. What dA does, and the gallery (§13.18)
* |p| counts the lobes around the hole, d the lobes around the tube, and A = p/d is the slope of the crests. When p and d share a factor n, the wave is the n-th harmonic of the reduced fraction (5/5 is the 5th harmonic of 1/1). So dA chooses which harmonic of the path the torus carries.
* 18 screenshots from GeoGebra and the HTML model are in [figures/screenshots/](figures/screenshots/).

### 13. Back-reaction: the waves push the layers (§13.19, 10/10 checks)
* The layer shape τ now answers back, at the consistent second order. Each wave pushes τ towards the cusp 1/A: the B wave makes Im τ grow, and a wave with A = p/d shears Re τ towards 1/A and squashes Im τ. The push obeys the glues and never switches off (the shape drifts like T^{1/4}).
* At your default sliders the A = 9 wave halves Im τ and moves Re τ to 0.087, towards 1/9, by t_c = 4π. The frozen-layer laws hold to 10% only for B ≲ 0.087 and WA ≲ 0.024.
* **λ is a Pythagorean sum** (your suggestion λ ~ A² + B²): λ ≈ C′·(T^{1/4} − 1)/Im τ · [B² + (d·WA)² + (A·d·WA·Im τ)²], with no cross term. C′ = 27.3 at t_c = 4π, tending to 25.7, once the area clock is included (§13.21); it was first 32.1.
* **With your c** (time ct): λ ∝ √c, so C = 32.1·√c. The waves oscillate c^{1/4} faster, and the balance angle between B and A does not change (51.1° at your defaults).
* The phase of the universe's wave function is e^{iπλ}, where λ is the Hamiltonian-constraint function. It grows like T^{1/4}, not like your H(t) = S ln S/π. H(t) stays the angle of your tracked point.

### 14. The balanced stack (§13.20, 5/5 checks)
* Your balance B = ρ cos θ, A_eff = ρ sin θ, with θ the stack angle itself: B-rich and A-rich layers alternate around the stack, and λ is the same on every layer to within 6.6% over t_c = 0…4π. The balance dips (19% at T ≈ 120), then restores itself late on.
* It also exposed a missing piece. The waves' energy along the layers bends the layer area, so the area is not exactly the clock. The two λ equations differ by exactly that term (about 6% here). This is now resolved in §13.21.

### 15. The area clock: step 1 of H = 0 (§13.21, 8/8 checks)
* Your B and A waves also bend the layer area: R = T + r, with r_TT − r_θθ = ½cK²T^{−1/2}⟨P²⟩. The equations are derived from Einstein's equations and checked symbolically.
* With it, the two λ equations agree (the 6% gap closes to 10⁻¹³), and the classical constraint system is consistent.
* The corrected λ is still a Pythagorean sum. Its prefactor is 27.3 at t_c = 4π, tending to 25.7 late; the earlier 32.1 was 15–20% too large.
* At your default sliders the area runs 6.9 times ahead of the clock by t_c = 4π, beyond second order. It stays within 10% for B ≲ 0.066, WA ≲ 0.018.

---

## What is not done yet

1. **Not yet full gravity.** The waves along the torus are only at linear order, around the uniform stack. The fully nonlinear theory without symmetries is not done.
2. **Time and the Hamiltonian constraint.** The clock is the layer area, chosen classically. The momentum constraint is quantised; the Hamiltonian constraint is not.
3. **Perturbative only.** There are no superpositions of different universes and no topology change.
4. **Higher loops are partial.** The two-loop coefficient and the ħ² correction on non-uniform stacks are not computed.
5. **The big bang (t → 0) is not reached.** All runs cover t = 1 to 10.
6. **No matter and no observations.** There are no matter fields, and nothing has been compared with experiment.
7. **Back-reaction is only partly done.** The back-reaction on the area clock is now done (§13.21). The next step towards H = 0 is the quantum equation for the clock and the layer shape (step 2). It is done at second order, with a self-consistent run (§13.19). Still missing: λ's feedback on the waves, the fully nonlinear theory, and back-reaction inside the shear and stretch glues (§13.14 still uses frozen layers).
8. **Not peer-reviewed.**

---

## Status of the checks

| part | script | checks |
|---|---|---|
| zero modes and constraint | `gowdy_zero_modes_constraint.py` | 26/26 |
| your GeoGebra parameters | `gowdy_geogebra_parameters.py` | 10/10 |
| twist k, starting from your shapes (5 runs) | `gowdy_stretch_unpolarized_quantum.py --nil k --tau0 Y` | 20/20 each |
| stretch, trace 5 and 6 | `gowdy_stretch_unpolarized_quantum.py --trace 5 / 6` | 20/20 each |
| twisted glues | `gowdy_twisted_glues.py` | 8/8 |
| waves along each torus | `gowdy_waves_along_torus.py` | 10/11 (WT10 superseded by §13.14) |
| your B, shear and stretch waves | `gowdy_waves_glues.py` | 12/12 |
| the gravity time laws for B and A | `gowdy_B_time_law.py` | 6/6 |
| back-reaction of the layers | `gowdy_layer_backreaction.py` | 10/10 |
| the balanced stack | `gowdy_balanced_stack.py` | 5/5 |
| the area clock (step 1 of H = 0) | `gowdy_area_clock.py` | 8/8 |
| higher loops | `gowdy_higher_loops.py` | 11/11 |
| earlier stacks (60°, 90°, shear, stretch) | `gowdy_*_quantum.py` | 20/20 each |

The commands to rerun everything are in §12 of [GOWDY_TORUS_STACK.md](GOWDY_TORUS_STACK.md).
