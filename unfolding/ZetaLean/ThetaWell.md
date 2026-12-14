# The horizontal theta test

Based on Shaimaa Said Soltan, *Unfolding and torus geometry*, §§17.6, 17.10, 17.11, 17.13 and 17.15. The starting identity is the manuscript’s equation (17.26) with kernel (17.27). This note gives a bounded-height argument, not a proof of RH.

## What the cotangent factor contributes

Write $s=x+iy$, $0<x<1$, $d=x-1/2$, and $a=\operatorname{principal}(|y|)$ for $|y|\ge2$. In (17.36) one has

$$
\Phi(a,x)=\frac{A(S+A-1)}{S+A}(B-A).
$$

The fraction is positive since $A>0$ and $S\ge1$. Strict decrease of cotangent on the relevant interval makes the sign of $B-A$ equal to the sign of $d$. For every real $D$,

$$
\Phi(a,x)D>0\iff dD>0.
$$

Lean verifies this equivalence in sign_reduction. In particular, the kernel cannot improve a bad derivative sign.

Set $D=\partial_x |\xi(x+iy)|^2$. At any zeta zero in the strip, the completed product vanishes, so its squared norm attains a minimum and $D=0$. Thus strict positivity off the midpoint would imply the desired lock. Lean checks this implication with positivity as a hypothesis in balance_to_lock_of_positive.

## Extending the theta identity

For $t\ge0$ put $p_n=\pi n^2 e^{2t}$ and $k_n=e^{t/2}(8p_n^2-12p_n)e^{-p_n}$. Each term is positive. Write $K=\sum_{n\ge1} k_n$. Equation (17.26) extends to

$$
\xi(1/2+d+iy)=\int_0^\infty K(t)\cosh((d+iy)t)\,dt.
$$

Indeed the integral is entire in $d+iy$ and agrees on the imaginary axis. For parameters in a compact set, the integrands and their first derivatives are bounded by a constant times $(1+t)e^{Ct}\sum_n e^{-p_n/2}$, absorbing polynomial factors in the exponential. Since $p_n\ge \pi(n^2+e^{2t})/2$, this is integrable. The same decay justifies differentiating the kernel series and the integrations by parts below.

Define $H(t)=\cosh(dt)$ and $J(t)=\sinh(dt)/(dt)=\int_0^1\cosh(udt)\,du$, with the continuous value at zero. Use $\operatorname{sinc}(z)=\sin(z)/z$ with value 1 at zero. All integrals below run from zero to infinity.

$$
U=\int KH\cos(yt),\qquad V=\int t^2 KJ\operatorname{sinc}(yt),
$$
$$
P=\int t^2 KJ\cos(yt),\qquad Q=\int t^2 KH\operatorname{sinc}(yt).
$$

Then $\xi=U+i d y V$ and $\partial_x\xi=dP+i y Q$, so

$$
dD=2d^2(UP+y^2 VQ).
$$

The derivative follows by differentiating the original cosh integral. Lean checks the final scalar sign calculation in theta_scalar_test.

## A bound from the kernel

For $p=p_n(t)$,

$$
(\log k_n)'=5/2+4p/(2p-3)-2p.
$$

The derivative of the right side with respect to $p$ is $-12/(2p-3)^2-2<-2$. At $p=3.14$ its value is less than $1/10$. Since $p\ge\pi(1+2t)$, we obtain $k_n'/k_n\le1/10-4\pi t$. Summing gives the same upper bound for $K'/K$.

For $|d|\le1/2$, $H'/H=d\tanh(dt)\le t/4$. Applying the same inequality with $ud$ and integrating over $u$ gives $J'\le tJ/4$. For either weight $W=KH$ or $KJ$,

$$
t W'/W\le t/10-(4\pi-1/4)t^2
\le 1/20-(49/4)t^2.
$$

Here $2t\le1+t^2$ and $4\pi-1/4-1/20>49/4$. Write $M_j=\int t^jW(t)\,dt>0$. Integrating the derivative of $t^{j+1}W$ gives zero at the boundaries for $j=0,2$, hence

$$
245 M_{j+2}\le (20j+21) M_j\le61 M_j.
$$

## Two consequences

1. **Outward slope for $y^2\le8$.** Both cosine and sinc are bounded below by $1-z^2/2$ since $\cos z\ge1-z^2/2$ and sinc is the average of $\cos(uz)$ over $0\le u\le1$. Thus each of $U,V,P,Q$ is at least

$$
M_j-\frac{y^2}{2}M_{j+2}\ge (1-4\cdot61/245)M_j=M_j/245>0.
$$

Consequently $dD>0$ for $d\ne0$. This proves the proposed product test on $2\le |y|\le\sqrt8$ in the open strip, away from the midpoint. Lean checks the scalar lower bound in moment_positive.

2. **A larger exclusion range without the derivative.** Averaging the cosine bound gives the sharper $\operatorname{sinc}(z)\ge1-z^2/6$. For $y^2\le24$ the same estimate yields $V\ge M_2/245>0$ with weight $KJ$. Hence $\Im\xi=d y V\ne0$ for $d y\ne0$. At $y=0$, $U=\int KH>0$. This excludes off-line zeta zeros for $|y|\le\sqrt{24}$, because any such zero would force $\xi=0$. For $2\le|y|\le\sqrt{24}$ it gives the requested balance-to-lock implication. These bounds do not reach the first observed positive zero.

## What remains

The analytic estimates above are handwritten arguments starting from (17.26). Lean does not formalize the theta representation, differentiation under the integral or the integration by parts here. For general heights the quadratic lower bounds turn negative. One would need control of the combined expression $UP+y^2VQ$ or a different exclusion argument. No conclusion for arbitrary heights follows from the grid.

Run **python theta_check.py** in this directory with mpmath installed. It uses 65 decimal digits, eight kernel terms and trapezoidal integration on [0,3] at spacings 1/64 and 1/96. The comparison uses the gamma-zeta product and numerical differentiation independently of the theta quadrature. The 120 points cover eight horizontal positions and 15 positive heights between 2 and 100. All products were positive, with opposite signs in the two derivative contributions at 38 points. At x = 0.55 and y = 5 these were approximately −0.000040993504 and +0.00044238669. The maximum relative slope discrepancy against the product formula was about 1.44 × 10⁻³⁷. These are numerical comparisons without certified error bounds. See [theta_check.csv](theta_check.csv).
