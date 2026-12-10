# The Riemann closed-cycle hypothesis

**Author:** Shaimaa Said Soltan
**AI assistance:** Claude (Anthropic), for calculations, code and document preparation.
**License:** CC BY 4.0 (text), MIT (code).
**Cite:** Soltan, Shaimaa Said. (2026). *Unfolding and torus geometry.* GitHub.
https://github.com/shaimaasultan/Unfolding-and-torus-geometry

Script: `scripts/test_riemann_cycle_hypothesis.py`. Data: `data/riemann_cycle_hypothesis.json`.
Figures: `figures/fig13_riemann_cycle_part1.png`, `figures/fig14_riemann_cycle_parts2_3.png`.

## Where it comes from

`CLOSED_CYCLE_TEST.md` found three facts about the Z loop on the model torus:

1. it meets the teal lines **mid-cycle**, not at closures;
2. the number of meetings **grows with the winding A**, about two per tube turn;
3. the x = ½ crossings run **right beside** the x = 0 crossings, in pairs.

The question is which statement about zeta makes these true. The answer comes from replacing
the fixed winding A by **zeta's own phase**:

  θ(t) = π²e·h(t/2πe) − π/8 + 1/(48t) + …,  with the model's h(S) = S ln S/π,

whose winding rate θ′(t) ≈ ½ log(t/2π) grows with height. A **closure** is now the moment θ
passes a multiple of π, a *Gram point*. A meeting is a zero of Hardy's
Z(t) = e^(iθ)ζ(½ + it), where the cos part Z cos θ and the sin part Z sin θ meet at 0.

## The hypothesis

> **Riemann closed-cycle hypothesis.** Drive the loop with zeta's phase θ(t), and close a cycle
> each time θ passes kπ. Then:
> 1. **Mid-cycle.** Every zero falls strictly inside a cycle, never at a closure, with one zero
>    per cycle on average.
> 2. **The count follows the winding.** The number of zeros up to height T is the number of
>    completed half-turns: N(T) = θ(T)/π + 1 + S(T), with S(T) small next to θ(T)/π.
> 3. **The pairs collapse onto the fold.** The fold s → 1 − s̄ pairs a zero at ½ + δ + it with one
>    at ½ − δ + it. Every such pair is a single point, δ = 0, on the fold line x = ½.

Data used:
* all **649 zeros** with t ≤ 1000;
* two windows of **150 zeros** each, from n = 10 001 (t ≈ 9 900) and from n = 100 001
  (t ≈ 75 000).

## Part 1: mid-cycle, true on average

| | t ≤ 1000 | n ≈ 10⁴ | n ≈ 10⁵ |
|---|---|---|---|
| zeros at a closure | 0 | 0 | 0 |
| closest approach to a closure (in cycles) | 0.0019 | 0.011 | 0.006 |
| mean position in the cycle (0.5 = middle) | 0.494 | 0.526 | 0.485 |
| in the middle half of the cycle (0.5 if random) | 65% | 61% | 62% |
| cycles with exactly one zero | **93%** | **80%** | **75%** |
| cycles with no zero / two zeros | 3.4% / 3.4% | 10% / 10% | 12% / 13% |
| mean zeros per cycle | 1.000 | 1.000 | 1.007 |

* **No zero sits on a closure.** Zeros lean toward the middle of their cycle (Figure 13).
* **One per cycle is an average, not a rule.** "Exactly one" is Gram's law. It holds less often
  as t grows: 93%, then 80%, then 75%. It is known to fail in a positive proportion of cycles
  (Titchmarsh; Trudgian). An empty cycle is always balanced by a neighbour with two, so the mean
  stays 1.
* **The torus counterpart.** This is the zeta version of "the meetings are mid-cycle".
  * True form: one zero per cycle on average, placed mid-cycle.
  * False form: exactly one per cycle.

## Part 2: the count follows the winding, proven

* **Small remainder.** S(T) = N(T) − θ(T)/π − 1 stays within ±1.12 for T ≤ 1000. Its average is
  −0.002 (Figure 14, left).
* **Zeros per unit height match the winding rate** log(t/2π)/2π:
  * at t ≈ 10⁴: 1.1764 observed against 1.1724, a 0.3% difference;
  * at t ≈ 7.5·10⁴: 1.5004 against 1.4940, a 0.4% difference.
* **Proven.** This is the **Riemann–von Mangoldt formula**, with S(T) = O(log T). S(T) is unbounded
  (Selberg) but grows extremely slowly.
* **The torus counterpart.** This is the zeta version of "the count grows with A". The local
  winding plays the role of A: two meetings per full 2π turn of phase, that is one per π, plus a
  fixed boundary term (+1 here, −1 at the torus pole).

## Part 3: the pairs collapse, equivalent to RH

* **The pairing.** The zeta version of "x = ½ runs beside x = 0" is the fold pairing of zeros.
  Part 3 says every pair is one point on x = ½. That is exactly the **Riemann Hypothesis**.
* **How it is checked.** Compare N₀(T), the zeros found on x = ½ as sign changes of Z, with N(T),
  all zeros, from the argument principle. If they are equal, no pair is split.
* **Here.** They are equal at every T = 100, 200, …, 1000 (Figure 14, right).
* **Literature.** The same check (Turing's method) has verified RH for more than 10¹³ zeros
  (Gourdon 2004) and up to height 3·10¹² (Platt & Trudgian 2021). For all heights it is open:
  more than 40% of zeros are proven to lie on the line (Conrey 1989).
* **Parts 1 and 2 cannot force Part 3.** The counterexample ξ_c of REPORT.md has the same
  functional equation and the same phase θ, so the same Parts 1 and 2. Yet it has a split pair at
  x = 1.467 and x = −0.467, t = 14.820. In that box N = 2 but N₀ = 0. Phase and counting fix how
  many zeros there are, not where across the strip they sit.

## Verdict

| Part | Statement | Status |
|---|---|---|
| 1 | Zeros come mid-cycle, never at a closure θ = kπ | True in every case checked; the middle is preferred |
| 1′ | ... exactly one zero in every cycle | False (Gram's law fails: 7%, 20%, 25% of cycles) |
| 1″ | ... one zero per cycle on average | True (mean 1.000, 1.000, 1.007) |
| 2 | N(T) = θ(T)/π + 1 + S(T), the count follows the winding | **Proven** (Riemann–von Mangoldt) |
| 3 | Every mirror pair is a single point on x = ½ | **Equivalent to RH.** Checked here to T = 1000; open in general |
| 1+2 ⇒ 3 ? | Does phase and counting force the collapse? | **No.** The counterexample ξ_c satisfies 1 and 2 but not 3 |

The hypothesis that makes the torus facts true for Riemann:

> **Zeros come mid-cycle, one per half-turn of θ on average, and each sits on its own mirror
> image.**

The first two parts are what the model's folding phase h(S) already guarantees. The third part,
the collapse of every fold pair, is the Riemann Hypothesis itself. A proof would need an input
beyond the phase. For example, it would need a reason why N₀(T) = N(T) at every height, which is
the counting condition of REPORT.md.
