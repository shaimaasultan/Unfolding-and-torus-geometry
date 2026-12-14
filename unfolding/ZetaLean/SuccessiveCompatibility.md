# What successive cycle compatibility forces

There are two comparisons in a refinement. Subdividing by $m$ and then by $n$ describes a path to level $mn$. Comparing the total responses at levels $m$ and $m+1$ asks whether the answer is independent of the subdivision. The first comparison is automatic for equal pieces. The second has real consequences for the composition of amplitudes.

**Result.** Agreement of the multiplicative totals at every pair of consecutive levels starting at $m=2$ suffices for both composition laws under the regularity assumptions below. Preserving the response of the centered spatial difference on a quadratic profile fixes the scaling of the clock. The original signed spatial cell equations by themselves do not impose these two requirements.

## 1. The physical and angular grids

In $u=2ax-a$, the physical step $1/(2am)$ gives a phase step $1/m$. For the angular cycle convention write the displacement from the midpoint as

$$
d_{i,m}=\frac{i\pi}{2am}.
$$

For $m,n>0$ the same step subdivides and the old nodes embed exactly,

$$
d_{i,m}/n=d_{i,mn},\qquad d_{in,mn}=d_{i,m}.
$$

For instance, a half-cycle split into thirds has spacing $\pi/6$ in phase coordinates. Level 6 contains the nodes of both levels 2 and 3. For general $m,n$, $mn$ is a common refinement, and the smallest common denominator is $\operatorname{lcm}(m,n)$. They coincide for successive integers. See `phase_grid_shift`, `nested_nodes` and `embedded_node` in the [Lean source](ZetaLean.lean).

## 2. Which compatibility equation is informative?

Given a scalar multiplier $F$ on a parameter $z$, model the total of $m$ identical pieces by

$$
(B_mF)(z)=F(z/m)^m.
$$

The use of a product assumes that each piece acts by scalar multiplication. It does not yet assume a law for arbitrary unequal pieces. Direct substitution gives

$$
B_m(B_nF)(z)=\left(F(z/(mn))^n\right)^m=B_{mn}F(z).
$$

Lean proves `fold_mn` for every such function. For example, $F(t)=1/(1+t^2)$ obeys this identity but $F(2)=1/5$ and $F(1)^2=1/4$. This is `fold_path_insufficient`.

Now consider the [signed cell calculation](SignedCells.md). Its two integrals $p,q$ satisfy $p+q=0$. For a nonzero row, $p\ne0$, ask whether weighting each part by the corresponding refinement total preserves cancellation,

$$
p(B_mF)(z)+q(B_{m+1}F)(z)=0.
$$

Because $q=-p$, the extra equation is **equivalent** to

$$
(B_mF)(z)=(B_{m+1}F)(z). \tag{A}
$$

This is the content of `row_transfer_iff`. The formal definition allows any nonzero balanced row because the row magnitude cancels. A zero row cannot constrain the totals. For the counterexample above, at $z=2$ the totals for $m=2,3$ are $1/4$ and $(9/13)^3$, so the row $(1,-1)$ loses cancellation. See `spatial_without_transfer`. An additional proof that the actual weighted integrals satisfy this transfer would be needed to infer (A) from the paper's spatial formulas. The earlier [determinant analysis](DeterminantTransfer.md) explains the related difficulty.

## 3. Why the first refinement at two suffices

Assume (A) at every parameter in the domain and every integer $m\ge2$. The following calculation recovers level 1 without assuming the comparison between levels 1 and 2.

| Parameter | Equal levels | Consequence |
|---|---|---|
| $2z$ | $2,3,4$ | $F(z)^2=(F(z/2)^2)^2$ |
| $3z$ | $3,4,5,6$ | $F(z)^3=(F(z/2)^2)^3$ |

Put $A=F(z)$ and $B=F(z/2)^2$. If $A=0$, then $B^2=0$. Otherwise divide the common cubes by the common nonzero squares. Either way $A=B$, also over the complex numbers. Thus $B_1F=B_2F$. Chaining the consecutive comparisons now gives

$$
F(z)=F(z/m)^m \qquad(m\ge1).
$$

The square and cube calculation needs comparisons through level 6 at the two displayed parameters. The conclusion for all $m$ uses the remaining adjacent comparisons too. The Lean results are `first_from_two`, `time_from_two`, `spectral_from_two` and `adjacent_fixed`.

## 4. Composition of time steps

Let $E$ be a continuous real multiplier on $[0,\infty)$ with $E(0)=1$. For a common step $u\ge0$, the previous result gives $E(ru)=E(u)^r$ for every nonnegative integer $r$. Therefore

$$
E((r+l)u)=E(ru)E(lu).
$$

For arbitrary $t,v\ge0$, set $u=1/N$, $r=\lfloor Nt\rfloor$ and $l=\lfloor Nv\rfloor$. Taking limits by continuity proves

$$
\boxed{E(t+v)=E(t)E(v).}
$$

This uses no derivative or positivity assumption on $E$. Positivity enters later in identifying the heat rates. See `integer_blocks` and `time_from_adjacent`.

## 5. Composition of spectral shifts

At fixed positive scale let $W(0)=1$ and suppose $W$ has complex derivative $d$ at zero. Equal subdivisions give $W(z)=W(z/N)^N$. Since

$$
N\big(W(z/N)-1\big)\longrightarrow zd,
$$

the exponential limit yields $W(z)=e^{zd}$. In particular,

$$
\boxed{W(s+t)=W(s)W(t).}
$$

The derivative is important because continuity on the complex plane only controls each real ray separately. Combining this result with real $d$ and the pointwise reflection $W(s)W(1-s)=\sqrt{x}$ gives $W(s)/x=x^{s/2-1}$. See `spectral_from_adjacent` and `mellin_from_rows`. As in [the uniqueness proof](RefinementUniqueness.md), the scale measure is $dx/x$.

## 6. Quadratic scaling of the clock

The identity $C(mn)=C(m)C(n)$ admits both $C(m)=m$ and $C(m)=m^2$. To distinguish them, use the symmetric three-sample generator from the previous proof. Test its unscaled second difference on the squared phase coordinate,

$$
D_h(u^2)=(u-h)^2-2u^2+(u+h)^2=2h^2.
$$

Require the clock multiplier to preserve this nonzero response on a refinement,

$$
C(m)D_{h/m}(u^2)=D_h(u^2).
$$

For $h\ne0$ the condition is equivalent to $C(m)=m^2$. The lattice theorem uses the actual increment $1/m$ of $2ax-a$. Replacing the unit step by $\pi$ leaves the ratio unchanged. In particular,

$$
C(2)C(3)=4\cdot9=36=C(6).
$$

The refined step duration for a fixed total time is $1/m^2$ of the original duration. Equivalently the multiplier restoring the coarse response is $m^2$. This is an exact calculation on the quadratic test profile. It does not assert that the full discrete operator at finite mesh is identical on every function. See `square_response`, `clock_from_cells`, `lattice_clock`, `clock_mn` and `linear_clock_also_composes`.

## 7. What reaches the heat-cycle criterion?

The combined theorem `damping_from_rows` takes positive continuous time multipliers, unit initial amplitudes, damping of the first mode, the static zero mode, transferred rows from level two onward, quadratic test calibration and reciprocal trace symmetry. It also assumes that the clock measured on the spatial grid acts on the modes by $E_{mk}(1)=E_k(C(m))$ for $m\ne0$. This identification of the two measurements is separate from the calculation of $C(m)$. Under those hypotheses it proves

$$
E_k(t)=e^{-\pi k^2t}.
$$

Together with `mellin_from_rows`, these results recover the inputs to the [heat-cycle zero criterion](HeatCycles.md). Multiplicative subdivision, transfer of the signed row, the quadratic test calibration and the mode-clock identification still need justification if the proposed starting assumptions are only spatial cell cancellation and the $mn$ identity. These proofs concern the critical-line test and do not rule out zeros elsewhere.
