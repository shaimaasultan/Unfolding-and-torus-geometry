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
