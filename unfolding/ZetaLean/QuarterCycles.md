# The first refinement in every cycle

Fix $0<a<\pi$. Keep the height $y=\Gamma(a)$ fixed and vary the real sampling coordinate $x=1/2+t$. The first refinement of the original half-turn grid is $m=2$. It bisects **every** interval of that grid.

$$
t_{n,2}=\frac{n\pi}{4a},\qquad at_{n,2}=\frac{n\pi}{4},\qquad 2at_{n,2}=\frac{n\pi}{2}.
$$

For a full harmonic cycle indexed by $j\in\mathbb Z$, the first inserted point has $n=4j+1$. Its offset is $t_{1,2}+j\pi/a$. The phase $at$ is $\pi/4$ modulo $\pi$, and the phase $2at$ is $\pi/2$ modulo $2\pi$. Thus the sine mode has value +1 there. The second inserted point has $n=4j+3$ and value −1. The original nodes are the even indices.

## Kernel value and height

Define $U=a(1/2+t)$ and $V=a(1/2-t)$. At every odd index, $\cos(U-V)=0$ and $U+V=a$. Hence

$$
\cos U\cos V=\cos(a)/2,\qquad \sin U\sin V=-\cos(a)/2.
$$

For $a\ne\pi/2$, both cotangents exist and their product is $-1$. At $a=\pi/2$ one factor has a pole and the other is zero. The product with a fixed parameter has the constant continuation 1 at that exceptional parameter. The factor at the first inserted point is still defined.

At $n=4j+1$ put $c=\cot(a/2)$ and $r=\cot U$. The angle addition formula gives

$$
r=\cot(a/2+\pi/4)=\frac{c-1}{c+1},\qquad
c=\frac{1+r}{1-r},\qquad
\boxed{\Gamma(a)=\frac{2(1+r)}{(1-r)^2}}.
$$

Thus the individual factor recovers the original height even though the product is shared across parameters. At $a\approx0.589696164585552$, the first factor $r\approx0.5340949348673463$ returns $y\approx14.13472514173468$ in every cycle.

## Interpretation

When $\zeta(1/2+iy)=0$, choosing the principal parameter of y preserves this zero across the cycle indices because the spectral argument is fixed. The sampled x is a kernel input, not a new real part of that zero. For $a\le\pi/2$, the first positive offset is at least $1/2$, so the positive sample lies at or beyond the edge of the open strip. This is a statement about the continued lattice. The cycle is the harmonic phase cycle, not necessarily a return of both angles of an embedded torus.

The fixed m = 2 samples repeat across cycles. Changing m instead inserts other phases. For instance $n=1,m=3$ has $at=\pi/6$. These refinements keep the same height but are not copies of the quarter-turn. The earlier [density argument](RefinedLattice.md) still requires all refinements of one fixed function.

The screenshot's Euler gamma reflection identity involves $\pi s$, distinct from $at$. For the corrected relation at $a=\pi$ see [EndpointResidues.md](EndpointResidues.md). The first-refinement identity uses trigonometry alone. It holds also at heights that are not zeros.

Lean verifies bisect_phase, quarter_repeat, bisect_kernel, zero_quarter_cycles, quarter_factor and quarter_height in [the source](ZetaLean.lean). The [numerical check](check_quarter.py) uses mpmath zero heights as inputs for the first six examples and checks eleven cycles per height. These examples illustrate the identities and do not certify the zeros.
