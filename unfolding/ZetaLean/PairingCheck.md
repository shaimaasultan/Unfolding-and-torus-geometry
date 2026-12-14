# Can symmetric k-sum pairs supply the missing tail identity?

Sources reviewed in C:/MATH_e

- [E and Catastrophic Cancellation](C:/MATH_e/E%20and%20Catastrophic%20Cancellation.pdf), especially pp. 7–8, 12, 27 and 52.
- [Symmetry Locks, Oscillatory Residues, and Kernel–Lattice Cancellation in k‑Sum Structures - Copy](C:/MATH_e/Symmetry%20Locks,%20Oscillatory%20Residues,%20and%20Kernel–Lattice%20Cancellation%20in%20k‑Sum%20Structures%20-%20Copy.pdf), the requested five-page outline, pp. 2–5. The longer version in the same directory was also consulted for context, especially pp. 51–55.

## The exact target

The [Theorem 5 reduction](Theorem5Cycles.md) leaves the condition $R_a(1/2+u)=R_a(1/2-u)$ at $u=j\pi/a$. Here $R_a$ is the contour tail. The k-sum pairs have exactly these arguments when the center is $1/2$ and the distance is $u$. The identity $(1/2+u)+(1/2-u)=1$ fixes their sum. It gives no equality of their images under an arbitrary function.

## What happens to a single oscillation?

For real $\lambda$ write $F(x)=e^{-(1/2+i\lambda)x}$. Its modulus is $e^{-x/2}$, and

$$
\frac{F(1/2+u)}{F(1/2-u)}=e^{-u}e^{-2i\lambda u}.
$$

This ratio equals one only at $u=0$. At $\lambda=2a$ and $u=j\pi/a$ the phase ratio is one, but the amplitude ratio is $e^{-u}$. This argument applies to a single wave. A complete spectral sum can have cancellations between different terms.

There is a valid weighted equality. Set $G(x)=e^{x/2}F(x)$. Then

$$
G(1/2+u)-G(1/2-u)=-2i e^{-i\lambda/2}\sin(\lambda u).
$$

It vanishes at the same cycle points when $\lambda=2a$. To use this for the original tail one would have to derive such a representation for the tail itself, justify the frequency support and convergence, and account for the weight. Multiplication by $e^{x/2}$ changes the equality being tested.

## Compatibility of the two equations on page 4

Let $z=(1/2+i\lambda)x$. Sections 5.3 and 6.1 print

$$
S+K e^z=0,\qquad S=e^{-z}.
$$

If these hold simultaneously, multiplying the first equation by $e^{-z}$ gives $S^2+K=0$. Since a finite exponential is nonzero, real $S$ forces $K=-S^2<0$. In particular the second equation cannot hold with the exact $S=0$ in §7.1. If §6.1 is a separate model choice it cannot replace §5.3 without an additional hypothesis.

For the bare cotangent product with real a and $s=1/2+i\lambda$, $1-s=\bar s$. Hence, wherever defined,

$$
K_a(s)=\cot(as)\cot(a(1-s))=|\cot(as)|^2\ge0.
$$

This rules out the simultaneous equations for that kernel and a real residue. It makes no claim about kernels with an additional sign or complex factor. This is a compatibility check on a proposed bridge, not a disproof of the tail identity.

## Floating-point check

Page 8 distinguishes floating-point projection from real equality. With binary64 exponentials and left-to-right evaluation in Python, the example on p. 7 gives

| k | Spacing near exp(k) | (exp(7) − exp(k)) + exp(k) |
|---|---:|---:|
| 35 | 0.25 | 1096.75 |
| 45 | 4096 | 0 |

At 80 decimal digits both expressions give approximately 1096.6331584284585993, consistent with the exact value $e^7$. At k = 35 the printed zero was not reproduced. At k = 45 the computed zero is entirely due to rounding. A projected equality cannot establish exact cancellation of the tail or justify a divergent contour.

## What remains

Neither file establishes the unweighted identity for the actual contour. A direct test for any justified form of (4.7) is to subtract the two reflected integrals before evaluating. Writing $H_a(s)=K_a(s)\xi'(s)/\xi(s)$, the odd projection would be

$$
\frac{1}{2\pi i}\int_{\Re s=c'} H_a(s)\,i e^{is/2}\sin(sj\pi/a)\,ds.
$$

The sine vanishes at frequencies $s=ma$ for integer m. The contour runs over complex frequencies and is not confined to these points. A proof needs a valid contour prescription and cancellation of this whole integral. The earlier absolute-convergence objection for the bare kernel still applies.

The [Lean source](ZetaLean.lean) checks ksum_forced_kernel, cotPair_line, ksum_incompatible and ksum_pair_iff. The weighted formula and contour subtraction above are algebraic derivations in this note. No contour convergence is assumed in the Lean checks.
