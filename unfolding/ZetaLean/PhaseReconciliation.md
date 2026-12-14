# Can the 2a-lattice reconcile the two signs?

**Yes for a change of representation. No for simultaneous cancellation and a nonzero value in the same scalar response.** A relative quarter-turn rewrites the spatial sum as a calibrated difference while preserving the original derivative weight exactly. The minus sign then adds the derivative contributions. To measure cancellation and keep the signal separately, retain two outputs.

## Which phase turns?

Use the matched finite-window example from [InteriorMoments](InteriorMoments.md), with $0<a<\pi/2$, $u=2ax-a$ and $L=m(m+1)>0$. Write
$$
C(u)=-\tfrac12\cos^2(Lu),\quad D(u)=\tfrac12\sin^2(Lu),\quad
F(u)=C(u)+D(u)=-\tfrac12\cos(2Lu).
$$
The first refinement at level 2 adds $\pi/2$ to u. Since L is even, this advances $Lu$ by an integer multiple of $\pi$. The squared profiles are unchanged. Instead a quarter-turn of $Lu$ needs
$$
\delta_u=\frac{\pi}{2L},\qquad \delta_x=\frac{\pi}{4aL}.
$$
This is the first node of refinement $2L$. At $a=\pi/3$, $m=5$, $L=30$, the required level is 60 and $\delta_x=1/40$. These are phase offsets, not new zero heights.

## The relative sign reversal

Shift the second trigonometric profile only, using its continuation while retaining the same integration limits. Define
$$
\widetilde D(u)=D(u+\delta_u)
=\tfrac12\cos^2(Lu)=-C(u)=\tfrac12-D(u).
$$
It follows that
$$
\boxed{F=C+D=C-\widetilde D+\tfrac12.}
$$
Without the constant, $C-\widetilde D$ has midpoint value $-1$, so the $+1/2$ matters. With it the entire spatial kernel agrees, including the original cell integrals and midpoint $-1/2$. No adjustment of the normalizing multiplier $N_a$ is required. The shift applies to the analytic trigonometric factors. Shifting a zero-extended window would change its support and is a different operation.

For $H_f(s)=\int_{-a}^a f'(u)e^{(1/2-s)u}\,du$, put $U=H_C$ and $V=H_D$. Since $C-D=-1/2$, $V=U$. Since $\widetilde D=-C$, $H_{\widetilde D}=-U$. Thus
$$
H_F=U+V=U-H_{\widetilde D}=2U.
$$
The multiplier in front of the second component has changed sign, and so has the component itself. Their product has the original sign. This equality is pointwise in s. Any known spectral contribution survives unchanged, including the previous limitations on convergence.

The derivative is $F'(u)=L\sin(2Lu)$. At $s=1/2+2Li$ the imaginary part of the weight is $-L\int_{-a}^a\sin^2(2Lu)\,du<0$ for positive a and L. Lean verifies nonvanishing when $\pi/(4L)\le a$, which includes the example. The frequency $2L$ is a test frequency, not a claimed zeta zero.

## Are there other compatible relative shifts?

Here is a written classification for this family. Allow any real relative shift h, coefficient b and constant c in
$$
F_{b,h,c}(u)=C(u)+bD(u+h)+c,\qquad \alpha=2Lh.
$$
Expanding the squares gives
$$
4F_{b,h,c}=b-1+4c-(1+b\cos\alpha)\cos(2Lu)
+b\sin\alpha\sin(2Lu).
$$
Each cell of length $\pi/m$ for $m\mid L$ spans an integer number of periods. Zero cell integral fixes $4c=1-b$. Evenness forces $b\sin\alpha=0$. After the constant term disappears, the midpoint value $-1/2$ fixes $b\cos\alpha=1$. Thus $b^2=1$. The only possibilities, modulo $\pi/L$ in h, are
$$
(b,h,c)=(1,0,0)\quad\text{or}\quad(-1,\pi/(2L),1/2).
$$
Both give the same F. In particular a relative shift with a real coefficient and constant recalibration cannot change the spectral response while keeping all three spatial conditions. This argument is specific to the matched squared sine and cosine profiles. It makes no assertion about arbitrary kernels or cancellation between distinct heights.

## What cancels and what survives?

| Combination | Spatial value | Derivative weight |
|---|---|---|
| Original $C+D$ | $F$ | $2U$ |
| Original $C-D$ | $-1/2$ | $0$ |
| Shifted $C+\widetilde D$ | $0$ | $0$ |
| Shifted and calibrated $C-\widetilde D+1/2$ | $F$ | $2U$ |

A common change of phase cannot separate two identical derivative profiles. Applying any same rule T to each derivative gives $T(C')+T(D')=2T(C')$. Reflection gives the same conclusion. For instance $D(-u)=D(u)$ and differentiating the reflected profile supplies the chain-rule factor $-1$ as well as the sign reversal of the odd derivative. Dropping that factor would change the calculation.

For a relative **spectral** phase $e^{i\theta}$, the scalar sum is $(1+e^{i\theta})U$. If $U\ne0$ it vanishes precisely for $e^{i\theta}=-1$. No nonzero information about U remains in that scalar. A separate observable can retain it:
$$
B=U-V=0,\qquad S=U+V=2U,\qquad
U=(S+B)/2,\quad V=(S-B)/2.
$$
This reversible pair of outputs preserves all the information. For matched inputs the balance output is zero for every s, so it cannot discriminate zeta zeros. This is an additional measurement scheme, not a derivation of the paper's scalar remainder. A nontrivial zero criterion still requires an independently justified relation between the measured spectral signal and the actual remainder.

## Checks

The [Lean source](ZetaLean.lean) includes **turn_lattice_step**, **first_step_even_harmonic**, **turnQ_identity**, **turn_preserves_profile**, **turn_plus_silent**, **turn_weight_neg**, **lockTotal_deriv**, **rephased_nonzero**, **common_phase_iff**, **two_outputs**, and **matched_outputs**. The cell result for F is **lock_cell_integral**. The shift proof works directly on the trigonometric profile and uses no infinite sums or zeta-zero assumptions.

The [numerical check](check_quarter_turn.py) uses 55-digit working precision, 81 phase samples and direct quadrature for levels 5 and 6. The original and rephased weights agree within $10^{-45}$ at the three probes below.

| Input s | Common total weight |
|---|---:|
| $1/2+60i$ | $-10\pi i$ |
| First numerical zeta zero, $1/2+14.1347251417i$ | $0.833361971147i$ approximately |
| $0.37+17i$ | $-0.072968775013-0.950447758285i$ approximately |

The second row uses an approximate zero as an input after fixing the normalization. The calculation tests one spectral weight, not the entire contour or zero sum.
