# Even returns at nkπ

Here n counts steps, k is an integer number of half-turns per step, and a is positive. For the calibrated meridian angle u = 2at, choose

$$
t_n=\frac{nk\pi}{2a},\qquad u_n=nk\pi.
$$

For k positive, the step n = 2 gives a positive full meridian return for every a. The first positive returning index is 1 for k even and 2 for k odd. For a prescribed height y > 0 use the principal inverse a(y) of Theorem 11.

## What the even value 1 records

In the harmonic model of the [sine quotient calculation](TorusSine.md), let $0<a<\pi$. The odd and even components are

$$
O(t)=\Gamma(a)\sin(2at),\quad E(t)=2a\Gamma(a)\cos(2at).
$$

The even function satisfies $E(-t)=E(t)$ everywhere. At the return samples, an additional integer parity condition decides its sign.

| Phase | Odd component | Normalized even component $E(t_n)/E(0)$ | Meridian |
|---|---|---|---|
| $2j\pi$ | 0 | +1 | starting side |
| $(2j+1)\pi$ | 0 | −1 | opposite side |

At both types of node the radius returns to its reference value, the vertical coordinate is zero, and the integral of E from 0 to the node vanishes. For the half-coordinate in Theorem 14 set $s_n=2t_n$ so that the integral ends at $s_n/2=t_n$. At these nodes the raw sine quotient is undefined. The radius formula supplies its continuous extension.

Thus a normalized even value 1 **at full returns** is compatible with the harmonic model. This interpretation differs from assuming that the even function equals 1 over the whole integration interval. Integrating the varying cosine gives zero at a return. Integrating the constant 1 gives the elapsed coordinate. The sample values alone cannot determine that integral.

## Which cycle exists?

This proves meridian recurrence. Equation (17.4) also requires the revolution angle to return modulo $2\pi$ for a full spatial return. For example, in the lift $q=Ah$ of (17.2), take $A=k$ an integer and $h_n=n\pi$. At $n=2$ both angles return. If k is even and n = 1 the meridian returns while the revolution angle is opposite.

The phase samples here have spacing $k\pi/(2a)$. The original centered sampling rule in §17.14 has spacing $1/(2a)$ and phase n. Multiplication of the centered coordinate by $k\pi$ maps the original grid onto this grid. With $t=x-1/2$ and $0<a<\pi$, the open strip has $|2at|<\pi$, so only the central node is inside the strip. The repeated returns belong to the continued angular motion. They do not by themselves identify zeta zeros or prove a condition on the full explicit-formula remainder.

Lean declarations in [ZetaLean.lean](ZetaLean.lean) include cycle_phase, cycle_node, cycle_return_iff, even_cycle_exists and cycle_integral.

## Scaling the centered lattice

For a positive integer $k$, set $r=k\pi$ and define $S_r(x)=1/2+r(x-1/2)$. Then

$$
S_r\left(\frac12+\frac{n}{2a}\right)=\frac12+\frac{nk\pi}{2a}.
$$

This maps the original lattice exactly onto the cycle lattice. It fixes the midpoint, preserves order and commutes with reflection, $S_r(1-x)=1-S_r(x)$. The image of the original window is $((1-r)/2,(1+r)/2)$. It need not be the original unit interval.

### Two frequencies at one scaled point

Let $X_n=S_r(1/2+n/(2a))$ and use the reflected function $R_a(x)=\sin(a(2x-1))$. Lean proves both evaluations in **scaled_sample_pair**.

| Frequency at $X_n$ | Phase | Odd sample | Normalized even sample |
|---|---|---|---|
| $2a/r$ | $n$ | $\sin n$ | $\cos n$ |
| $2a$ | $nk\pi$ | $0$ | $(-1)^{nk}$ |

For example take $n=1,k=2$. At the same point $X_1=1/2+\pi/a$, the first phase is 1 radian and the second is a complete turn. Thus the change of coordinates preserves the old samples when the frequency is adjusted inversely. Keeping the original frequency gives a full meridian return exactly when $nk$ is even.

### Connection to the integral and zeta test

The rescaled integral includes the change in amplitude as well as the frequency,

$$
\int_0^{rs/2}\frac{2a}{r}\cos\left(\frac{2a}{r}u\right)du
=\int_0^{s/2}2a\cos(2au)du.
$$

For $y>0$, $a=\operatorname{principal}(y)$ and $0<x<1$, **scaled_zeta_iff** transports the existing joint test,

$$
[R_{a/r}(S_r(x))=0\land C(\Gamma(a))=D(\Gamma(a))=0]
\iff [S_r(x)=1/2\land\zeta(1/2+iy)=0].
$$

Only the harmonic frequency is rescaled. The height stays $\Gamma(a)=y$. This theorem retains the independent balance condition. The vanishing of fixed-frequency sine samples on the cycle grid alone cannot imply that condition.
