# From the half-coordinate integral to the midpoint and height

This note compares Shaimaa Said Soltan’s [A Kernel-Lattice Criterion Equivalent to the Riemann Hypothesis](C:/Zeta_Functional_Theta/FinalVersion-JMR-V18N2.pdf) with [Unfolding and torus geometry](C:/unfolding/output/pdf/Unfolding_and_Torus_Geometry.pdf), §17.14, pp. 35–36. Page numbers below refer to the supplied 62-page JMR PDF. The construction below is a choice of harmonic model. The printed theorems are discussed individually, without treating their RH claims as axioms.

## 1. Fixing the scale in the screenshot

The screenshot is from the proof of Theorem 14, p. 43. With the amplitudes from Theorem 13 retained, write $E(u)=A\cos(\lambda u)$, $O(u)=B\sin(\lambda u)$, $\lambda>0$. Then

$$
\mathcal D(s)=\int_0^{s/2} E(u)\,du-O(s/2)
=(A/\lambda-B)\sin(\lambda s/2).
$$

Cancellation on an interval of positive length forces $B=A/\lambda$. For that choice it holds everywhere. In particular, the expression with both amplitudes set to one does not cancel identically unless $\lambda=1$. The half-coordinate matters.

Use $0<a<\pi$. To reproduce the phase $ax$ of the cotangent at the upper endpoint $x/2$, choose $\lambda_a=2a$, $A=2a$, $B=1$. The paper does not derive this frequency for the full zeta remainder. The variable $x$ below is an input to the model. Setting it equal to the real part of a spectral zero requires a separate argument.

$$
I_a(x)=\int_0^{x/2}2a\cos(2au)\,du=\sin(ax).
$$

## 2. Reflection supplies a second equation

Compare the integrated sine and its cosine at the reflected arguments. Define

$$
R_a(x)=I_a(x)\cos(a(1-x))-\cos(ax)I_a(1-x)
      =\sin(a(2x-1)).
$$

For $0<x<1$, $|a(2x-1)|<\pi$. Consequently $R_a(x)=0$ exactly when $x=1/2$. This uniqueness holds for the full principal interval $0<a<\pi$. It is a claim about the reflected expression, distinct from the full square-root kernel.

In the centered coordinate $t=x-1/2$, the same expression becomes $R_a(1/2+t)=\sin(2at)=O(t)$. Thus $I_a(s)=R_a(1/2+s/2)$ for every real $s$. **The cancellation identity holds everywhere. The reflected function itself has just one zero in the window.** Those are different conditions.

## 3. Recovering the height from the same integral

For $0<x<1$ the integral is positive. Its scaled logarithmic derivative is

$$
q_a(x)=\frac{I_a'(x)}{aI_a(x)}=\frac{\cos(ax)}{I_a(x)}=\cot(ax).
$$

In particular $R_a(x)=I_a(x)I_a(1-x)[q_a(1-x)-q_a(x)]$. At the unique balanced point,

$$
\boxed{\Gamma(a)=q_a(1/2)^2+q_a(1/2)}.
$$

The integral value alone also suffices since $\cos(a/2)>0$. With $b=I_a(1/2)$ one has $q_a(1/2)=\sqrt{1-b^2}/b$. For example $a=\pi/2$ gives $b=1/\sqrt2$, $q=1$ and $\Gamma=2$. For the first height in Figure 7, $a\approx0.589696164585552$ gives $\Gamma\approx14.1347251417347$. Both examples satisfy the same midpoint equation.

For every $y>0$, let $a=a(y)$ be Theorem 11’s principal inverse. Lean proves, for $0<x<1$,

$$
[R_a(x)=0\ \land\ q_a(x)(q_a(x)+1)=y]\iff x=1/2.
$$

When $0<a\le\pi/2$ the full kernel $\Phi$ in torus equation (17.36) vanishes exactly when $R_a(x)=0$. For $a>\pi/2$ the second factor of $\Phi$ can vanish separately. The reflected test avoids that additional root.

## 4. Interaction with the lattice

On the centered lattice $t_n=n/(2a)$ the odd model and its half-coordinate have different samples,

$$
O(t_n)=R_a(1/2+t_n)=\sin n,\qquad
O(t_n/2)=I_a(t_n)=\sin(n/2).
$$

The first sample is nonzero in both cases. Theorem 14's H3 holds for all inputs here, yet the odd mode does not vanish on the lattice. The sample is taken in the real extension of the harmonic model and can lie outside the unit window. Theorem 14(B) also prints $n/a$, where the same odd mode gives $\sin(2n)$. The two grids must be distinguished. To use offset $r\in[0,1)$ for the centered grid take the fractional part of $a$ and reindex by its integer part.

This is a counterexample to deriving odd vanishing from the harmonic and cancellation conditions alone. It is not a counterexample about the actual explicit-formula remainder or zeta. For comparison, if $\lambda=2\pi a$ the centered samples of the corresponding sine all vanish even though the function is nonzero between samples.

## 5. Interaction of all numbered theorems

| JMR theorem | Role and check |
|---|---|
| 1, p. 6 | The half-coordinate integral fixes an amplitude ratio. With matched amplitudes it cannot select a unique endpoint. Reflection gives a separate midpoint equation. |
| 2, p. 7 | The dual identity integrates sine to a cosine difference. In this scale $\int_0^s 2a\sin(2au)\,du=1-\cos(2as)$. Using the same two amplitudes for both unscaled cancellation rules requires extra care. |
| 3, p. 8 | Integer and fractional parts give the offset reindexing above. They impose no spectral restriction. |
| 4, pp. 24–25 | A symmetry point of a kernel does not force each zero to be fixed. The displayed gamma reflection comparison also fails at $s=1/4$, where the two absolute values give $\pi\sqrt2$ and $1+\pi$. |
| 5, p. 27 | Equation (4.8) contains $\cos(2nax)$, frequency $a$ terms and a remaining tail. Our $2a$ is the first frequency of that cosine series. Isolating it does not dispose of other modes. |
| 6, p. 28 | Odd projection is half the reflected difference. Evenness of a sum alone permits cancellation between its summands’ odd parts. |
| 7, p. 29 | The proposed zero detection needs a proof that no combination of off-line contributions is invisible on the chosen grid. The single-mode calculation checks only that mode. |
| 8, p. 34 | The explicit identity contains a remainder. The decomposition by itself does not control its odd part. |
| 9, p. 34 | The calibration and parity must be established on the same grid. Changing the denominator changes which modes are visible. |
| 10, p. 35 | Equal reflected cotangents are exactly the vanishing of $R_a$ on the principal interval. For the full residual use the proven range in torus §17.13. |
| 11, pp. 37–38 | The positive midpoint ratio gives the height and its unique inverse. Every positive height is represented. |
| 12, pp. 38–40 | The oscillator supplies sine and cosine at a fixed frequency. Parity and normalization determine their roles. |
| 13, p. 41 | H1 and H2 select an even cosine and an odd sine. Their two amplitudes must be retained. |
| 14, pp. 42–43 | H3 links those amplitudes. The example in §4 separates H3 from vanishing of the sampled odd component. |
| 15, p. 44 | Repeats the full locking claim. The factor $S+A-1$ in torus (17.36) must be controlled. See the extra root at $a=2$ on torus p. 34. |
| 16, pp. 55–56 | A discrete lattice has no finite accumulation point. Analyticity alone cannot extend zero samples to all inputs, as $\sin(2\pi at)$ demonstrates. The constant $-1/2$ also needs an independent calibration, since at $a=\pi/2$ and $n=1$ the printed $-\cot(n)\cot(a-n)$ equals $-1$. |
| 17, pp. 58–59 | Odd channel indices give real part $1/2$ and allow height approximation. Approximating a target does not prove that zeta vanishes there. |

## 6. What the zeta condition adds

Let $C(y)-iD(y)=(1-2^{1-s})\zeta(s)$ at $s=1/2+iy$, as in the Python product. These are separate from the harmonic amplitudes and the explicit-formula remainder. For $a=a(y)$, $y>0$, Lean proves

$$
[R_a(x)=0\land C(\Gamma(a))=D(\Gamma(a))=0]
\iff [x=1/2\land\zeta(1/2+iy)=0].
$$

To infer the midpoint from a zero at an arbitrary real coordinate one still needs

$$
\zeta(x+iy)=0\Longrightarrow R_{a(y)}(x)=0.
$$

Since the reflected test has exactly the midpoint root, this implication is the critical-line conclusion for positive heights in the strip. The calibration does not establish it. A concrete point to investigate is whether the full remainder in Theorem 5 obeys the oscillator assumed in Theorem 14. Applying $\partial_x^2+4a^2$ to a finite truncation multiplies its $n$th cosine coefficient by $4a^2(1-n^2)$. Only the first mode is automatically killed. Passing to an infinite series requires regularity and a proof of cancellation with the other terms.

## Verification scope

[ZetaLean.lean](ZetaLean.lean) proves the definite integral, reflected identity and uniqueness, ratio formula, height recovery, equivalence to the restricted full kernel, centered samples, cancellation without odd vanishing, and the joint critical-line test. The table is a mathematical review, not a Lean formalization of all 17 theorems. The ratio is defined using cosine divided by the integral. Its logarithmic derivative interpretation follows by ordinary differentiation.
