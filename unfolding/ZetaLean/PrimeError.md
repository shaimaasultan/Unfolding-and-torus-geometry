# Signed prime error at three scales

[Lean file](PrimeError.lean) · [Numerical check](check_prime_error.py) · [Prior folding results](PrimeFold.md)

For fixed $d=1/(4a)>0$ the two successive steps from $d$ to $2d$ to $4d$ have an exact cancellation law. An additional estimate on the translated prime errors is needed for eventual contraction.

## Signed distribution and the residual

Write $E(x)=\vartheta(x)-x$ with $\vartheta(x)=\sum_{p\le x}\log p$ and $K_d(u)=(d-|u|)_+/d^2$. Use the sign convention
$$
D_d(t)=\int_0^\infty x^{-1/2}K_d(t-\log x)\,dE(x)
=\sum_p \frac{\log p}{\sqrt p}K_d(t-\log p)
-e^{t/2}\left(\frac{\sinh(d/4)}{d/4}\right)^2.
$$
The equality follows by evaluating the atoms and substituting $u=t-\log x$ in the density integral. The Stieltjes interpretation is given here. Lean uses the equivalent finite sum and the existing pole weight in theta_finite. The sign is the negative of primeOnly. Theorem theta_primitive expresses the same quantity as a signed second difference of the existing primitive.

With $c_d=\cosh^2(d/4)$, theta_residual proves
$$
R_d=4(D_{2d}-c_d D_d).
$$
The continuous term cancels by the double angle identity. This operation retains the prime fluctuations.

## Exact composition before integration

Put $M_d=e^{d/2}+e^{-d/2}$ and let $A_df(t)=(f(t)+f(t+d))/2$. Define
$$
L_df(t)=\tfrac12[f(t-2d)+(M_d+1)f(t-d)+(M_d+1)f(t)+f(t+d)].
$$
The original five-term step is $L_d A_d$. Since translations commute, signed_three_scale gives
$$
R_{4d}=L_{2d}L_d Q_d,\qquad Q_d(t)=\tfrac14\sum_{j=0}^3 R_d(t+jd).
$$
In particular any component whose consecutive four samples sum to zero everywhere is killed. A constant component is multiplied by $(M_{2d}+2)(M_d+2)>16$. The five-term operation alone cannot contract arbitrary signed signals.

### What cancels in the actual residual

Put $b=e^{-d/2}$ and $V_j=\mathrm{outgoing}(d,t+jd)$. The reciprocal law gives $R_d(t+jd)=bV_{j-1}-V_j$. The original unweighted block therefore obeys
$$
4 Q_d(t)= bV_{-1}-V_3-(1-b)(V_0+V_1+V_2),
\qquad 0<1-b\le d/2.
$$
This suppresses the interior coefficient. It leaves the two endpoints and an interior contribution whose magnitude depends on the actual prime errors. The weighted identity
$$
\sum_{j=0}^3 b^{3-j}R_d(t+jd)=b^4V_{-1}-V_3
$$
cancels the entire interior. This weighted sum is a diagnostic. Substituting it for $4Q_d$ would change the original five-term operator. Theorems block_edges, weighted_edges and interior_factor establish these statements without RH.

## Exact remaining comparison

For each $k=0,\pm1$, project the translated block on the full parent window:
$$
P_k(s)=\int_0^1 e^{-2\pi i k r}Q_d(8d(n+r)+s)\,dr,\qquad W_k=L_d P_k.
$$
The translations act on $s$. Theorem projected_three gives the parent coefficient $L_{2d}W_k(0)=X_k+Y_k$, where
$$
X_k=\tfrac12[W_k(-4d)+(M_{2d}+1)W_k(-2d)],\qquad
Y_k=\tfrac12[(M_{2d}+1)W_k(0)+W_k(2d)].
$$
Let $P(Z)=\sum_{k=-1}^1|Z_k|^2$. Let $B$ be fourBudget, the average of the three-mode powers in the four width-$2d$ fine cells with kernel width $d$. Theorem three_scale_criterion proves that nonincrease is equivalent to
$$
2\operatorname{Re}\sum_{k=-1}^1X_k\overline{Y_k}\le B-P(X)-P(Y).
$$
A sufficient condition insensitive to the final sign is $2(P(X)+P(Y))\le B$. Theorem side_suffices gives eventual nonincrease assuming this inequality eventually. This two-step result compares scales $d$ and $4d$. It does not imply monotonicity at $2d$, a fixed contraction factor, a bound on all higher modes, or the fixed-width drift required in PrimeShift.

The alternative bound block_suffices uses a uniform upper bound on $|P_k(s)|$ over $-6d\le s\le3d$. Even restricting that maximum to the ten integer shifts makes its proposed sufficient test fail at cells 1 through 4 in the sample. Preserving the signs inside each group gives a substantially tighter estimate.

## Direct prime check

Run python check_prime_error.py in ZetaLean with NumPy. Use $d=1/(2\pi)$, $n=1,\ldots,10$. The sieve covers through $\lceil\exp(96d)\rceil$. The script assembles the 13 translated fine projections from width-$d$ slices, applies the signed combinations and compares with direct integration at width $4d$. It also computes the four fine energies independently. These are floating-point checks with quadrature on affine intervals.

| Parent | Cross term | Parent power | Sufficient upper bound | Fine average |
|---:|---:|---:|---:|---:|
| 1 | -0.557018 | 0.157063 | 1.428161 | 17.398835 |
| 2 | -0.615359 | 0.390042 | 2.010802 | 18.817574 |
| 7 | -0.008157 | 0.001654 | 0.019622 | 17.503642 |
| 10 | +0.001418 | 0.007262 | 0.011689 | 13.680643 |

All ten pass the sufficient two-group test. The maximum observed upper bound divided by the fine average is 0.106858. The final cross term is positive at cell 10. Its sign alone cannot explain these results. The outstanding arithmetic question is whether the two-group bound or the exact correlation comparison holds for all sufficiently large cells at a fixed calibrated width.

## Reciprocal endpoints and the obstruction from prime squares

### The calibrated multiplier

Set $x=t-d$, $V=\mathrm{outgoing}(d,\cdot)$, $p_d=e^{d/2}$ and
$$
q=b^4=e^{-2d}=e^{-1/(2a)},\qquad
G(x)=V(x+4d)-qV(x),\qquad I(x)=G(x)/(1-q).
$$
The last expression for $q$ uses $d=\mathrm{gammaWidth}(\Gamma(a))$ on $0<a<\pi$. The letter $G$ here denotes the gap, distinct from the folding carrier in PrimeFold. The weighted four-term sum equals $-G(t-d)$. The ratio $e^\pi$ between geometric half-windows fixes no phase for the prime displacement $4d$. In fact $|u-q|\ge1-q>0$ whenever $|u|=1$ (endpoint_wave_floor). An individual oscillatory mode cannot disappear through this endpoint difference.

### Lean results on the unprojected gap

Write $E_n(F)=\int_0^1 |F(d(n+r))|^2 dr$. Lean proves
$$
E_{n+4}(V)=qE_n(V)+(1-q)E_n(I)-q(1-q)E_n(V-I).
$$
This gives two different conclusions.

* If $E_n(G)\le(1-q)^2\alpha E_n(V)$ eventually for fixed $0\le\alpha<1$, the energies decrease geometrically along each of the four residue classes with factor $q+(1-q)\alpha<1$ (endpoint_step and endpoint_geometric).
* A uniform bound on $E_n(G)$ is equivalent to a uniform bound on $E_n(V)$ (endpoint_control_iff). For the reverse implication use the displayed recurrence and bound the first four cells separately. Under the existing ContourData and Controlled higherPowers hypotheses, endpoint_iff_rh consequently equates bounded gap energy with RH. Those analytic hypotheses are explicit. No proof of RH is assumed in either the recurrence or the equivalence of the two energy bounds.

### Why the raw gap cannot vanish

The following argument is analytical and has not been formalized in Lean. For every fixed $d>0$ it gives
$$
\limsup_{n\to\infty}\sqrt{E_n(G)}\ \ge\ (1-q)(p_d-1)/2>0.
$$
In particular the eventual relative bound above with $\alpha<1$ cannot hold. Otherwise all four energy subsequences for $V$ would tend to zero, and the same would follow for $G$.

To see the obstruction, put $P(w)=\sum_{\ell\ \mathrm{prime}}(\log\ell)\ell^{-w}$ initially for $\operatorname{Re} w>1$, and $L=-\zeta'/\zeta$. The [Euler product, alternating series and pole of zeta](https://dlmf.nist.gov/25.2) imply
$$
P(w)=L(w)-L(2w)-\sum_{\ell\ \mathrm{prime}}\sum_{j\ge3,\ j\ \mathrm{odd}}(\log\ell)\ell^{-jw}.
$$
Indeed $L(2w)$ removes exactly the even powers. The remaining double series is locally absolutely convergent for $\operatorname{Re}w>1/3$. Along the real interval $0<w<1$ the alternating series shows $\zeta(w)\ne0$. Near $s=0$ the prime-square subtraction therefore gives $P(1/2+s)=-1/(2s)+O(1)$ by continuation.

The outgoing signal equals $p_d$ times the prime triangle sum minus its translate by $d$. For $\operatorname{Re}s>1/2$, direct integration on the real line gives
$$
\mathcal L G(s)=(e^{4ds}-q)(p_d-e^{ds})W_d(s) P(1/2+s),\qquad
W_d(s)=\left(\frac{\sinh(ds/2)}{ds/2}\right)^2.
$$
The apparent pole at $s=1/2$ is canceled by $p_d-e^{ds}$. Both signals vanish sufficiently far to the left.

If the claimed limsup is infinite we are done. Otherwise the cell RMS values are bounded, so Cauchy-Schwarz and a geometric series give a holomorphic integral on $\operatorname{Re}s>0$. Continue the identity along the positive real axis and use $W_d(0)=1$. Then
$$
\lim_{s\downarrow0}s\,\mathcal L G(s)=-(1-q)(p_d-1)/2.
$$
For each $C$ greater than the limsup, sufficiently late cells satisfy $\int_{nd}^{(n+1)d}|G(x)|dx\le dC$. Their contribution to $s|\mathcal L G(s)|$ is at most $sdC/(1-e^{-sd})$. The finite initial part tends to zero after multiplication by $s$. Letting $s$ decrease to zero and then $C$ decrease to the limsup proves the lower bound without RH. This calculation uses the prime-only sum. Replacing it by all prime powers would change the pole at zero.

### A weaker test for the original three-mode comparison

Theorem block_gap keeps the exact unweighted combination
$$
Q_d(t)=\underbrace{-G(t-d)/4}_{\text{gapBlock}}+
\underbrace{\big[(b-q)V_{-1}+(b-1)(V_0+V_1+V_2)\big]/4}_{\text{interiorBlock}}.
$$
Apply $L_{2d}L_d$ to each part and then project on modes $0,\pm1$ of the same parent. Denote the resulting vectors by $X,Y$. The theorem gap_projected gives the exact sum. By projected_gap_test the desired three-mode comparison holds precisely when
$$
P(X)+P(Y)+2\operatorname{Re}\sum_k X_k\overline{Y_k}\le B.
$$
Theorem projected_gap_suffices shows it suffices eventually to prove $2(P(X)+P(Y))\le B$. This permits a substantial raw endpoint gap. Proving this projected inequality eventually for actual primes is open.

### Numerical check

Run python check_prime_endpoint.py with NumPy. With $d=1/(2\pi)$ the test uses a sieve through $\lceil e^{99d}\rceil$, exact piecewise-linear interpolation for the shifted endpoints and numerical Fourier quadrature. The median ratio of RMS gap to earlier RMS among fine cells with earlier energy above $10^{-10}$ was 1.502935. The raw endpoint match was poor even though the projected sufficient test passed at all ten parent cells. Its maximum bound divided by $B$ was 0.033157.

| Parent | Gap power after projection | Correction power | Cross term | Combined | Fine average |
|---|---:|---:|---:|---:|---:|
| 1 | 0.129566 | 0.002751 | 0.024746 | 0.157063 | 17.398835 |
| 2 | 0.303896 | 0.008063 | 0.078082 | 0.390042 | 18.817574 |
| 10 | 0.005858 | 0.000079 | 0.001326 | 0.007262 | 13.680643 |

The final cross term in this decomposition was positive in all ten cases. These values are finite floating-point evidence only.
