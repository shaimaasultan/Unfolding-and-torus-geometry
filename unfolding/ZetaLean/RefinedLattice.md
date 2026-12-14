# From refined cycles to a test of the actual remainder

The aim is to decide which symmetry assumptions follow from the completed zeta function independently of RH. The symbol M denotes the proposed explicit-formula remainder for one fixed parameter a, distinct from the Dirichlet eta product. Write $P_M(t)=(M(1/2+t)-M(1/2-t))/2$.

## Five-step research plan

1. **Justify the complete remainder.** Start with $\xi(s)=s(s-1)\pi^{-s/2}\Gamma_E(s/2)\zeta(s)/2$ and $K_a(s)=\cot(as)\cot(a(1-s))$. The proposed transform integrates $K_a(s)(\xi'/\xi)(s)e^{isx}$ over a vertical line with factor $1/(2\pi i)$. A valid derivation of $A_a=Z_a+M$ must specify convergence or regularization and account for all poles. The [bare contour issue](Theorem5Cycles.md) persists. The verified [endpoint calculation](EndpointResidues.md) is local.
2. **Project the remainder directly.** Subtract the two reflected evaluations at $1/2\pm t$ and divide by two. A spectral wave becomes $i e^{is/2}\sin(st)$. Take this difference under the integral only with appropriate integrability hypotheses. This step does not require a single frequency.
3. **Test the harmonic equation.** For a twice differentiable odd projection calculate $Q_a(t)=P_M''(t)+4a^2P_M(t)$. Vanishing everywhere is the homogeneous oscillator equation. Vanishing at isolated samples gives only a discrete condition. Nonzero values require a different model. The [joint rigidity result](CompleteCancellation.md) limits the global oscillator assumption.
4. **Refine the sample grid.** For $n\in\mathbb Z$ and positive integer $m$, let $t_{n,m}=n\pi/(2am)$. Hold a and M fixed. If $P_M$ is continuous and zero at every refined point, it vanishes everywhere. The proof and the test of this hypothesis follow below.
5. **Establish spectral uniqueness.** Evenness of $A_a$ implies $P_M=-P_{Z_a}$. To conclude RH from $P_{Z_a}=0$ one still needs to exclude collective cancellation by off-line contributions, including the pairs $1/2\pm\beta+i\gamma$. A proof needs control of convergence, spectral weights and uniqueness of the resulting transform.

## Proof of the refinement theorem

Fix $a>0$. The union of the refined lattices is exactly

$$
D_a=\left\{\frac{n\pi}{2am}:n\in\mathbb Z,\ m\in\mathbb N,\ m>0\right\}
=\frac{\pi}{2a}\mathbb Q.
$$

For any real $t$ choose rationals tending to $2at/\pi$. Multiplication by $\pi/(2a)$ produces a sequence in $D_a$ tending to t. Hence two continuous functions agreeing on those samples agree everywhere. Lean's **refinement_unique** proves this for any Hausdorff target, including real and complex values.

For continuous $P_M$, applying uniqueness to $P_M$ and zero proves

$$
\boxed{(\forall n\in\mathbb Z,\ \forall m\in\mathbb N_{>0},\ P_M(t_{n,m})=0)
\iff P_M\equiv0.}
$$

Here n ranges over all integers including negative indices and zero. Only m must be positive. For continuous M this is equivalent to $M(1-x)=M(x)$ for every real x. If $M(-x)=M(x)$ is also known, the same condition is equivalent to **period one**, $M(x+1)=M(x)$, by composing the two reflections. These are the Lean results **refined_iff_global**, **refined_iff_reflection** and **refined_iff_period**.

In the endpoint model with nonzero common weight, **refined_other_terms** says precisely that the rest of the normalized remainder must supply $\sin(a/2)\sin(au)$ at every real u. Given a symmetric transform and an additive decomposition into the zero sum and M, **refined_zero_sum** gives the equivalent requirement that the entire odd zero sum vanish.

## Why the scaled cycles alone are insufficient

For a fixed mode $P_M(t)=B\sin(2at)$ the unrefined cycle phases $nk\pi$ yield zero for all integers n and k. The refinement instead gives

$$
P_M(t_{n,m})=B\sin(n\pi/m),\qquad
P_M(t_{1,2})=B.
$$

Thus cancellation on all refinements is equivalent to $B=0$ in this model. In particular $M(x)=\cos(2ax)$ has projection $-\sin(a)\sin(2at)$ and passes every original cycle test but fails at the first refinement for $0<a<\pi$. This example fits the real series shape with a smooth origin-even tail as shown in [the earlier example](CompleteCancellation.md). It makes no claim about the actual zeta tail.

If the frequency is changed to $2am$ at each level, the phase at the sample becomes $n\pi$. This evaluates a different function at each level, so the density argument no longer applies. Likewise, if the paper only supplies a function on a bounded window, the argument can establish equality only within the domain on which samples and continuity are available.

## Projection and oscillator checks

With $W_s(x)=e^{isx}$, the exact pointwise identity is

$$
\frac{W_s(1/2+t)-W_s(1/2-t)}2=i e^{is/2}\sin(st).
$$

For a spectral map $z(v)$ and weight $H(v)$ on a measure space, integrating the identity gives the odd projection of the transform provided the two weighted reflected waves are integrable. The Lean theorem **integral_projection** requires both hypotheses explicitly. It does not grant convergence to the bare contour.

For $P(t)=B\sin(wt)$, **mode_residual** calculates

$$
P''(t)+4a^2P(t)=(4a^2-w^2)P(t).
$$

This is a test on one mode. Applying the test to an infinite sum or integral needs justification of differentiation under the sum or integral.

## A consequence for Theorem 14 H3 without a frequency assumption

Suppose the same function M supplies the odd part and the continuous integrand E in the paper's condition

$$
\int_0^{s/2} E(v)\,dv=P_M(s/2),\qquad 0\le s\le1.
$$

If the refined cancellations hold and $P_M$ is continuous, the right side vanishes. Setting $s=2t$ gives a primitive identically zero for $0\le t\le1/2$. The fundamental theorem of calculus yields $E(t)=0$ on the interior, and continuity includes both endpoints.

When $E(t)=(M(1/2+t)+M(1/2-t))/2$, this forces $M(1/2)=0$. In fact both parts vanish across the tested window, so M vanishes on $[0,1]$. A nonzero midpoint value for this same M is incompatible with H3 and all refinements together. A value of 1 for a separate normalized harmonic component does not imply that the full remainder has value 1. Check this distinction before combining hypotheses. The Lean theorems are **refinement_H3** and **nonzero_midpoint_blocks_refinements**.

## Scope for the actual zeta function

The dense-grid theorem is an equivalence. It eliminates the ambiguity of invisible oscillations on a single grid, but it supplies no zeros on the new grids. The original cycle conditions do not establish these extra samples. A proof for the actual remainder would need a justified transform and an independent derivation of the refined samples or the corresponding period. Even then the zero-sum uniqueness step remains open.

See [the Lean source](ZetaLean.lean) and [the model limitations](CompleteCancellation.md).
