# Figure 1 and the variable cotangent kernel

The supplied pages 10–12 use the zeta functional equation and Euler reflection. Both identities are independent of RH. Here $\Gamma_{\rm E}$ is Euler's gamma function, distinct from the lattice height $\Gamma(a)$.

## Reading the final division on page 12

Set $v=\pi s/2$. Wherever the displayed factors are finite and the divisions are defined, Equation (4) simplifies by

$$
2^s2^{1-s}\pi^s\pi^{-s}/2=1,\qquad \tan v\cot v=1.
$$

Euler's identity $e^{i\pi s}-\cos(\pi s)=i\sin(\pi s)$ introduces no extra constraint. The added $0i$ terms vanish. Page 12 multiplies by $\cot v\cot(\pi/2-v)$, which equals 1. Thus the functional equation is compatible with the kernel, and the same identity holds for every regular input. See **figure_one_pair**.

In the last fraction the denominator is

$$
2^s\pi^s\frac{\zeta(1-s)}{\Gamma_{\rm E}(s)\cos v}=2\zeta(s).
$$

At a nontrivial zero both numerator and denominator vanish. One can simplify away from the zero and extend the constant, but pointwise division there is invalid. The undivided equation at the zero is $0=0$. See **fe_zero_obstruction**. In particular the endpoint normalization from the other calculation cannot be used at this scale, since **half_pi_no_weight** gives zero weight.

## A scaled representation using the actual functional equation

Write $F(z)=2(2\pi)^{-z}\Gamma_{\rm E}(z)\zeta(z)$. Mathlib's functional equation at z and at $1-z$ gives

$$
\zeta(1-z)=F(z)\cos(\pi z/2),\qquad
\zeta(z)=F(1-z)\sin(\pi z/2).
$$

Define $N(z)=\zeta(1-z)F(1-z)$ and $D(z)=\zeta(z)F(z)$. Then $N$ and $D$ have the same multiplier $F(z)F(1-z)$ times cosine and sine respectively. Put

$$
z=\frac{2as}{\pi},\qquad w=\frac{2a(1-s)}{\pi}.
$$

Applying the two equations separately at z and w yields

$$
\boxed{K_a(s)D(z)D(w)=N(z)N(w)},\qquad
K_a(s)=\cot(as)\cot(a(1-s)).
$$

The Lean proof **variable_pair_fe** uses **fe_cosine**, **fe_sine** and **scaled_cot_fe**. For each scaled argument and its reflection it excludes 1 and nonpositive integers, and requires nonzero sine at both kernel angles. The boxed equality does not divide by any zeta value. The ratio recovers the kernel when $D(z)D(w)\ne0$. Its common factors cancel, so it gives no independent zero-location constraint.

## First refinement

The scaled arguments sum to $2a/\pi$, hence they are functional-equation reflections of each other only at $a=\pi/2$. At $s=1/2+(4j+1)\pi/(4a)$ they are

$$
z=a/\pi+(4j+1)/2,\qquad w=a/\pi-(4j+1)/2.
$$

Their difference is an odd integer. Their angles differ by $\pi/2$ modulo $\pi$, so the cotangents multiply to $-1$ wherever both are defined. At $a=\pi/2,j=0$ the inputs become 1 and 0. The raw product is singular there. Holding $a=\pi/2$ fixed gives the constant extension $+1$ in s, while following the moving quarter-turn as a varies gives $-1$. The two paths differ.

The scaled arguments need not be zeros even when s is a zero. This representation therefore leaves the [tail cancellation equation](QuarterCancellation.md) to be established from the actual remainder. See [Lean source](ZetaLean.lean).
## Where the framework evaluates zeros

Figure 1 motivates the bare cotangent pair from the functional equation. In the preceding calculation the symbol $K_a$ denotes only that bare pair. In the notation of §§4–5 of the JMR paper the same pair is $D_a$. The scaled quotient above is a representation of $D_a$ and is unnecessary for evaluating zeros.

Definition 1 (pp. 17–18) uses a function $N_a(x)$ fixed independently of the zeros. It sets

$$
K_a(x)=N_a(x)D_a(x),\qquad K_a(1-x)=K_a(x),\qquad
N_a(1/2)=-\frac{1}{2\cot^2(a/2)}.
$$

This gives $K_a(1/2)=-1/2$ when the midpoint cotangent is finite and nonzero. The text on p. 19 also mentions a positive sign. Here we use Definition 1. Since $D_a$ is symmetric, the multiplier must agree at reflected regular points where $D_a$ is nonzero. At the first refinement $x_\pm=1/2\pm\pi/(4a)$, the earlier result now reads $K_a(x_\pm)=-N_a(x_\pm)$ where defined. This requires an extension if the samples lie outside the window. The midpoint value alone does not specify either sample.

In §5.1, equations (5.1)–(5.3), the zero-sensitive object is the transform $A_a$, with spectral weight written here as $H_a(s)$ to distinguish it from the spatial kernel. The paper's proposed test (Corollary 2) is

$$
A_a(1/2)=0\quad\Longleftrightarrow\quad\zeta(1/2+i\gamma(a))=0.
$$

This equivalence remains to be proved for a specified transform. In particular, Lemma 13 on p. 21 imposes $H_a(1-s)=-H_a(s)$ and $H_a(1/2)=-1/2$ on the same function. Substitution forces $H_a(1/2)=0$. A candidate revision keeps the nonzero calibration on the spatial kernel alone and derives the spectral symmetry separately. That requires a specific map from the spatial kernel to the spectral weight and a justification of the chosen transform (p. 20 uses $x^{-s}$ and (5.1) uses $e^{isx}$). No such map or zero test follows from Figure 1 alone.

The follow-up [2a-lattice derivative calculation](PhaseDerivative.md) constructs one candidate spectral weight, checks its reflection law against the logarithmic derivative of xi, and tests the compatibility of (5.7) with reflected values.
