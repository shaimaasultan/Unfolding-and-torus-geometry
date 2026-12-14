# The half-angle in the height and the reflected remainder

Let $0<a<\pi$ and $\theta=a/2$. The height is $\Gamma(a)=\cot\theta(\cot\theta+1)$. This is the argument $ax$ of Theorem 10 evaluated at $x=1/2$. If the input variable itself is $\theta$, write the height as $\Gamma(2\theta)$. Substituting $\Gamma(\theta)$ would apply the factor of two twice.

## Integral convention

For $I_a(s)=\int_0^{s/2}2a\cos(2au)\,du$, the same half-angle can be read in two ways,

$$
I_a(1/2)=I_{a/2}(1)=\sin(a/2).
$$

In the second convention the integrand is $a\cos(au)$ and the upper endpoint is $1/2$. The cosine divided by this integral is $\cot(a/2)$ in both conventions. The corresponding change of scale preserves the phase when the coordinate doubles and the frequency halves.

## Theorem 5 coefficient test

Use the [series hypothesis on page 27](Theorem5Cycles.md). Its finite part is $d+p\cos(ax)+q\sin(ax)$, where $p=c_1$ and $q=c_2$. Under $x=1/2+u$ this becomes

$$
d+(p\cos\theta+q\sin\theta)\cos(au)
 +(q\cos\theta-p\sin\theta)\sin(au).
$$

At $u=nk\pi/(2a)$ the entire displayed higher cosine series cancels from the reflected difference. For $P_f(u)=[f(1/2+u)-f(1/2-u)]/2$ this leaves

$$
P_{\eta_a}(u)-P_{R_a}(u)=(q\cos\theta-p\sin\theta)\sin(nk\pi/2).
$$

Full turns have even $nk$ and give zero regardless of $p,q$. The first half-turn $n=k=1$ gives the coefficient itself. Hence the difference vanishes at **all** cycle nodes exactly when $p=q\cot\theta$. This handles $q=0$ too, in which case $p$ must vanish.

For $q\ne0$ the same test is equivalent to

$$
\frac pq>0,\qquad
\frac pq\left(\frac pq+1\right)=\Gamma(a).
$$

Indeed the two quadratic roots are $\cot\theta$ and $-1-\cot\theta$, and positivity selects the first. For $a=0.589696164585552$ the required ratio is approximately 3.292720018896 and the height is 14.134725141735. Using the quarter-angle instead gives a height near 52.07990929. The required ratio is a prediction, not a value independently obtained from the contour.

## What this resolves

The test characterizes exactly when the non-tail terms in the proposed expansion contribute zero odd part at half and full turns. To obtain cancellation of the actual remainder via this route, one still needs a justified expansion, the coefficient relation and reflected equality of the tail. Another possibility would be a tail that cancels a nonzero coefficient at odd half-turns. At full turns the tail equality is necessary in either case.

The k-sum equations on page 4 of the five-page outline retain a separate sign obstruction. Using the same half-exponent in both gives $S=e^{-z/2}$ and $S+Ke^{z/2}=0$, hence $K=-S^2$. For real S the bare cotangent product on the critical line cannot satisfy this. See [the pairing analysis](PairingCheck.md).

Lean checks are in [ZetaLean.lean](ZetaLean.lean) under half_angle_integral, half_angle_coeff, t5_every_node_iff, half_angle_height_iff, t5_height_test and half_ksum.
