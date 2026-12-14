# Recovering a harmonic from the torus by dividing by sine

Use the vertical coordinate of equation (17.1), page 16 of [Unfolding and torus geometry](C:/unfolding/output/pdf/Unfolding_and_Torus_Geometry.pdf). This is the positive-sign convention. Equation (17.2) uses the opposite sign. Set $B=\Gamma(a)$ as in §17.5 and choose $u=2at$ with $t=x-1/2$, following the [integral calculation](IntegralLink.md). The choice calibrates the meridian to the cotangent phase. The separate fold display in §17.11 uses $u=\pi t$ and would produce frequency $\pi$.

## What the division removes

For $r_0>0$ write

$$
W(u)=r_0 e^{B\sin u}\sin u.
$$

Whenever $\sin u\ne0$, the quotient $W(u)/\sin u$ equals the radius. Its continuous extension at $u=k\pi$ is $r_0$. This radius varies with $u$. Even first taking the odd part of the vertical coordinate gives

$$
\frac{W(u)-W(-u)}{2\sin u}=r_0\cosh(B\sin u).
$$

The logarithm of the relative radius does isolate a single harmonic. Define it using the continuous radius extension. Then

$$
L_a(t)=\log\frac{\rho(2at)}{r_0}=\Gamma(a)\sin(2at).
$$

Away from sine zeros the height can be recovered as

$$
\frac{\log\big(W(u)/(r_0\sin u)\big)}{\sin u}
=\Gamma(a)=\cot^2(a/2)+\cot(a/2).
$$

The quotient is undefined at the midpoint. Recovering the height there uses a limit, or equivalently $L_a'(0)/(2a)$, and requires information near the midpoint. A single observation $W(0)=0$ works for every height.

## Cancellation and the unique midpoint

Let $O(t)=L_a(t)$ and $E(t)=2a\Gamma(a)\cos(2at)$. Both satisfy the harmonic equation with frequency $2a$. They have the required odd and even parity and satisfy Theorem 14 H3 exactly,

$$
\int_0^{s/2}E(v)\,dv-O(s/2)=0.
$$

For $0<a<\pi$ and $0<x<1$, $\Gamma(a)>0$ and $|2a(x-1/2)|<\pi$. Therefore $L_a(x-1/2)=0$ exactly at $x=1/2$. This is the same midpoint as the reflected integral in §17.14. The construction works for every positive height, independently of zeta.

## A compatibility test for the journal remainder

The [JMR paper](C:/Zeta_Functional_Theta/FinalVersion-JMR-V18N2.pdf), §14.3, p. 53, writes the remainder as one plus its odd projection. If this is the same remainder and the same centered coordinate as Theorem 14 H3 on p. 43, then $E(t)=1$. Substituting $s=2t$ into H3 forces

$$
O(t)=\int_0^t 1\,dv=t\qquad(0\le t\le1/2).
$$

The quotient test now gives a strict difference for every $0<a<\pi$,

$$
\frac{O(1/8)}{\sin(a/4)}
<
\frac{O(1/4)}{\sin(a/2)}.
$$

Indeed the second quotient is the first divided by $\cos(a/4)$, which lies strictly between zero and one. At the first example parameter $a\approx0.589696164585552$, the quotients are approximately 0.85097341 and 0.86030536. A single sine amplitude would give equal values. Thus the unit even part, H3, and a pure odd mode of frequency $2a$ cannot all hold for the same remainder in the same coordinate. The unit even part itself also fails the positive-frequency oscillator equation.

If the normalized height variable in Theorem 14 differs from the horizontal coordinate in §14.3, their transformation and its effect on the integral must be specified before combining them. The torus gives a consistent harmonic pair, but identifying it with the actual explicit-formula remainder would require a separate derivation of that remainder. In particular this calculation cannot exclude off-line zeros of zeta.

## Lean checks

In [ZetaLean.lean](ZetaLean.lean), torus_height_readout recovers the height off the sine zeros. torus_odd_ratio and torus_normalized distinguish division by the sine from division by the radius. log_from_quotient, log_harmonic, log_cancellation and log_lock establish the radius formula and its consequences. unit_even_forces_linear, unit_even_quotient_gap and unit_even_excludes_harmonic prove the conditional incompatibility. The expressions at sine zeros use the radius formula directly. Continuity and the derivative interpretation are explained above.
