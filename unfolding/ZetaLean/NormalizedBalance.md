# Can the zeta remainder force the balanced coefficient pair?

This note compares [Theorem 5 and equations (4.5)–(4.9), pp. 26–27](C:/Zeta_Functional_Theta/FinalVersion-JMR-V18N2.pdf) with the [half-angle calculation](HalfAngle.md). The symbols $p=c_1$ and $q=c_2$ denote real coefficients. The explicit-formula remainder $\eta_a$ differs from the Dirichlet eta product used to test zeta zeros.

## What uniquely determines the pair

Take $0<a<\pi$ and $\theta=a/2$. Define $H(x)=p\cos(ax)+q\sin(ax)$, excluding the constant term $c_0$. If $p^2+q^2=1$, then

$$
(p-\cos\theta)^2+(q-\sin\theta)^2=2(1-H(1/2)).
$$

Thus **the single midpoint value $H(1/2)=1$ is necessary and sufficient** for the unit pair to be $(\cos\theta,\sin\theta)$. This condition concerns H alone, not the full remainder at the midpoint. For an unnormalized pair, scaling both coefficients by the same positive number preserves their ratio.

For positive unit coefficients, the following are equivalent.

1. $H(1/2)=1$.
2. $(p,q)=(\cos\theta,\sin\theta)$.
3. $p/q=\cot\theta$.
4. $(p/q)(p/q+1)=\Gamma(a)$.
5. Under the convergent series hypothesis T5Shape, the odd projections of the remainder and tail agree at every cycle node, including half-turns.

The balanced H is $\cos(a(x-1/2))$. For an angular deviation $e$, put $(p,q)=(\cos(\theta+e),\sin(\theta+e))$. The centered expansion is

$$
H(1/2+u)=\cos(e)\cos(au)+\sin(e)\sin(au).
$$

The odd projection is $\sin(e)\sin(au)$. It vanishes as a function when $e$ is a multiple of $\pi$, with the positive branch selecting the original orientation. A phase change in one harmonic need not create higher harmonics.

## Why knowing the remainder function alone is insufficient

In the displayed representation of Theorem 5, replace $p$ by any real $b$ and replace the tail by

$$
R_b(x)=R_a(x)+(p-b)\cos(ax).
$$

The entire remainder stays unchanged for every x. Smoothness and evenness about zero are preserved. This proves that the series form and origin-evenness alone do not identify the cosine coefficient. This freedom need not preserve a separately specified contour integral, nor does it preserve arbitrary added normalization conditions. It explains why a genuine coefficient derivation matters.

## Check against the completed zeta function

Use $\Lambda(s)=\pi^{-s/2}\Gamma_{\rm Euler}(s/2)\zeta(s)$ and mathlib's entire $\Lambda_0(s)=\Lambda(s)+1/s+1/(1-s)$. The entire extension is

$$
\xi(s)=\frac{1+s(s-1)\Lambda_0(s)}{2}.
$$

Away from 0 and 1 this equals $s(s-1)\Lambda(s)/2$. At both endpoints it equals $1/2$. Consequently $\xi'/\xi$ is analytic at both endpoints. If $K$ is analytic at the endpoint, then $K(s)(\xi'/\xi)(s)e^{isx}$ is also analytic there and contributes no pole residue.

This rules out deriving a nonzero unit pair from the two poles attributed to $\xi'/\xi$ in §5.8. A singular kernel can create its own residues. For example, the bare cotangent product generally has endpoint poles, so regularity of the whole integrand cannot simply be assumed in that case. At $a=\pi/2$ the bare product instead has the constant continuation 1. Kernel singularities need an independent residue calculation. See [the contour analysis](Theorem5Cycles.md).

## A second test of equation (4.6)

Even if the alleged endpoint contributions are retained as formal constants, the printed identity would require

$$
A+B e^{ix}=d+p\cos(ax)+q\sin(ax)
$$

for real x and real $d,p,q$. The imaginary part at $0,\pi,\pi/2$ forces $B=0$. Subtracting the values at $\pm\pi/(2a)$ then gives $q=0$. The balanced pair requires $q=\sin(a/2)>0$. Thus the printed identity, interpreted literally for every real x, cannot produce this pair. Taking a real part, adding the conjugate frequency, or changing the frequency would change the formula and needs its own derivation.

## What remains open

The model gives a rigorous target for a corrected spectral calculation. Such a calculation must isolate a real harmonic from a justified expansion, derive its phase and show how its amplitude is normalized. The separate tail equality at full returns is still required. Neither the current model nor this obstruction proves or disproves RH.
