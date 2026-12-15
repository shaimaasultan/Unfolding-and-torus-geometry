# Accumulated losses at arbitrary refinement depth

[Lean proofs](PrimeLoss.lean) · [Numerical check](check_prime_loss.py) · [Three-scale composition](PrimeScale.md)

## What the losses cancel

Fix $d>0$, an integration window $I=[nh,(n+1)h]$ of width $h>0$ and an offset $u$. Set $d_j=d/2^j$ and $W_s=V_s/(e^{s/2}-1)$ as in the scale calculation. Use $\|F\|_I^2=h^{-1}\int_I |F(t)|^2dt$.

At step $j$ choose a translation $X_j$ from $(-s,0,s,2s)$ for $s=d_{j+1}$ with respective weights
$(p,2p+1,p+2,1)/(4(p+1))$, $p=e^{s/2}$. The choices at different steps use product weights. Define $S_0=0$ and $S_{j+1}=S_j+X_j$. Expectations below are finite weighted sums over offsets, with no random model of the primes. Write

$$
Y_j(t)=W_{d_j}(t+u+S_j),\qquad
Q_j(u)=\mathbb E\|Y_j\|_I^2,\quad
\ell_j(u)=\mathbb E\|Y_{j+1}-Y_j\|_I^2.
$$

The composition law gives the weighted mean of the four children exactly equal to their parent. Expanding the squared differences therefore cancels the mixed term against the parent energy. Lean proves, without RH,

$$
\ell_j=Q_{j+1}-Q_j\ge0,\qquad
L_k:=\sum_{j=0}^{k-1}\ell_j
=\mathbb E\|Y_k-Y_0\|_I^2=Q_k-Q_0.
$$

**cycleLoss** is defined from squared distances, independently of this subtraction. **affine_mix** and **affine_cycles** use the fact that $\|F\|_I^2-\|F-H\|_I^2$ is affine in $F$ for a fixed reference $H$. **exact_spread**, **loss_step** and **accumulated_loss** then prove the identities. There is no double counting when different paths reach the same offset.

## Relative cancellation on a fixed cell

**loss_fraction** proves $L_k/Q_k\to1$ whenever $Q_k\to\infty$ at the chosen offset. The following sufficient condition for divergence is a paper argument.

Suppose $\log r$ for a prime $r$ is strictly inside $I+u$. Choose $m$ so large that $2d_m$ is smaller than half the distance to the nearer endpoint. Restrict to paths with the first $m$ translations equal to zero. Their total weight is a fixed positive number, and $|S_k|\le 2d_m$ on them for every $k\ge m$. At fine width $s=d_k$ the interval $[\log r,\log r+s/2]$ therefore lies in every such translated window for large $k$.

Distinct log primes are locally separated around this fixed $r$. For sufficiently small $s$, throughout that interval only $r$ contributes to $P_s(t)$, and $P_s(t+s)=0$. Hence
$|V_s(t)|\ge(\log r)/(2s\sqrt r)$. Since $e^{s/2}-1=O(s)$, integration over length $s/2$ gives $Q_k\ge c s^{-3}$ for some $c>0$ depending on the cell and prime. The matching upper bound follows because all translated windows sample a fixed compact interval enlarged by the initial kernel supports. Only finitely many primes occur there, each supported over length at most $3s$ with normalized amplitude $O(s^{-2})$. Thus $Q_k$ grows on the order of $8^k$ in this setting, and $1-L_k/Q_k=O(8^{-k})$. These constants and the depth needed to isolate a prime depend on the window.

## The absolute threshold in the original units

Now take $h=2d$. Convert any offset profile $f$ to the units of the original test by

$$
\mathcal P_d(f)=(e^{d/2}-1)^2\bigl(f(0)+e^{-d} f(-d)\bigr).
$$

By **original_units** and **exact_remainder**, for every $n,k$,

$$
\mathcal P_d(Q_k)-\mathcal P_d(L_k)
=\left\langle |V_d(t)|^2+e^{-d}|V_d(t-d)|^2\right\rangle_n=B_n.
$$

The surviving energy is exactly independent of depth. At fixed $n$, arbitrarily large fine energy can be absorbed up to this fixed remainder. As $n$ grows the missing estimate is

$$
\mathcal P_d(L_{k(n)})\ge\mathcal P_d(Q_{k(n)})-8A_n
\quad\text{eventually}.
$$

**loss_iff_v** proves this is equivalent to the original [single-function test](PrimeSingle.md) for every function $k(n)$, even one chosen after examining each cell. The equivalence itself has no zero hypotheses. **loss_implies_rh** uses the project's contour and higher-power inputs. **loss_iff_rh** additionally assumes divergence of the diagonal for the converse. A uniform bound across late cells has not been proved.

## Finite comparison

The Python check uses $h=1/\pi$, $d=h/2$ and the complete prime range needed for the listed windows. It integrates squared child-minus-parent differences on the common grid of translated tent knots and merges coincident offsets with their weights. It checks the final subtraction against the separately computed coarse energy. Values are floating point. For comparison to the diagonal, both energy columns are divided by eight.

| Cell | Depth | Fine energy / 8 | Removed | Remainder / 8 | Diagonal |
|---:|---:|---:|---:|---:|---:|
| 6 | 1 | 14.51443 | 85.274607% | 2.137307 | 1.492003 |
| 6 | 7 | 3705163.94840 | 99.999942% | 2.137307 | 1.492003 |
| 7 | 1 | 21.52405 | 93.644078% | 1.368052 | 1.899785 |
| 7 | 7 | 6979429.04749 | 99.999980% | 1.368052 | 1.899785 |
| 16 | 5 | 236741.78317 | 99.999741% | 0.612916 | 5.159166 |
| 28 | 3 | 2226.58291 | 99.929160% | 1.577309 | 9.531569 |

The side of the threshold is unchanged at every depth. Cell 6 illustrates why even near-total fractional cancellation cannot settle the bound. It does not rule out eventual success on the full prime sequence.
