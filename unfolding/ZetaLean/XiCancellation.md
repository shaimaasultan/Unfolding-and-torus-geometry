# Does the normalized derivative cancel the zeta remainder?

This check keeps the exponential in equations (5.1) and (5.3) of Shaimaa Said Soltan's *A Kernel-Lattice Criterion Equivalent to the Riemann Hypothesis*. The spatial input x, the centered lattice phase $u=2ax-a$, and the spectral input s have different roles. The [derivative construction](PhaseDerivative.md) supplies a **candidate** spectral weight. Identifying it with the transform in (5.6) remains a separate question.

## What reflection does to the contour

Take $F(u)=K_a(1/2+u/(2a))$ with a differentiable even extension and write

$$
H(s)=\int_{-a}^a F'(u)e^{(1/2-s)u}\,du,\qquad
L(s)=\xi'(s)/\xi(s),\qquad P(s)=L(s)H(s).
$$

The midpoint normalization fixes $F(0)=-1/2$. Only the symmetry and differentiability of F are needed for the following reflection law. The functional equation of the actual completed xi gives $L(1-s)=-L(s)$ at regular points, and the odd derivative gives $H(1-s)=-H(s)$. Thus $P(1-s)=P(s)$. Keeping the synthesis factor gives

$$
P(1-s)e^{i(1-s)x}=e^{ix}P(s)e^{-isx}.
$$

Write $J_{c,T}(x)=\int_{-T}^T P(c+it)e^{i(c+it)x}\,dt$, suppressing the common factor $1/(2\pi)$. Substitution $t\mapsto-t$ yields

$$
\boxed{J_{1-c,T}(x)=e^{ix}J_{c,T}(-x).}
$$

The identity persists whenever both limits exist. This relates two different vertical lines and opposite inputs. It gives no direct equality between $J_{c,T}(1-x)$ and $J_{c,T}(x)$. Replacing $-x$ by $1-x$ would add a translation, and moving a contour back across zeros requires tracking residues.

In [Lean](ZetaLean.lean) see **xiPhase_reflect**, **xiSegment_reflect** and **xiSegment_limit**. The finite integral equality is algebraic in Lean's integral convention. It supplies neither integrability nor pole avoidance. The limit result assumes convergence. A contour interpretation requires regular lines and ordinary integrability on finite segments.

## Test of an actual reflected zero pair

The completed xi functional equation pairs $\rho$ with $1-\rho$ without using RH. For equal multiplicities, suppressing the common multiplicity, their contribution in (5.3) is

$$
Q_\rho(x)=H(\rho)\left(e^{i\rho x}-e^{i(1-\rho)x}\right).
$$

At $x=0$ the pair vanishes. At $x=1$ the two exponentials have moduli $e^{-\Im\rho}$ and $e^{\Im\rho}$. For nonreal $\rho$ they cannot agree. Hence

$$
Q_\rho(1)=Q_\rho(0)\quad\Longleftrightarrow\quad H(\rho)=0.
$$

This also obstructs symmetry everywhere on the open interval, since this individual pair is continuous at both endpoints. It does not rule out cancellation across different pairs. See **xi_zero_reflected**, **zeroWave_pair** and **zeroWave_pair_test**.

## Exact condition on the full remainder

Write $A(x)=M(x)+\sum_j Z_j(x)$, where $Z_j(x)=H(\rho_j)e^{i\rho_j x}$ and zeros may be listed with multiplicity. Under convergence in the sense of Lean's HasSum, **xi_remainder_test** proves

$$
M(1-x)=M(x)\quad\Longleftrightarrow\quad
\sum_j\left[Z_j(1-x)-Z_j(x)\right]=A(1-x)-A(x).
$$

The identity applies to any indexed family. HasSum requires convergence over finite subsets, a stronger condition than a prescribed symmetric truncation. An intended regularized sum needs its own limiting argument. For the first refinement substitute $x=1/2+\pi/(4a)$ wherever the formula holds. This criterion concerns the full complex values. Real-part cancellation alone is weaker.

**xi_interpolation_cancel** proves a sufficient condition for actual xi zeros. Assume (5.3) with the convergence above, the equality $A(1-x)=A(x)$ also at complex inputs, and (5.7) at every xi zero. Then the odd H and even A agree at both reflected zeros, forcing $H(\rho)=0$ individually. Consequently $M=A$ is symmetric. This is a degenerate form of cancellation because every explicit zero coefficient disappears. The assumptions are stronger than symmetry of A on the real window. No proof of those assumptions for the actual transform is claimed.

## Numerical check at the first three heights

The [reproducible script](check_zero_pairs.py) takes the first three mpmath zero approximations individually. For each input $t=\Im\rho$ it selects its own principal a from $\cot^2(a/2)+\cot(a/2)=t$. The profile is the earlier $F(u)=-\cos^2(\pi u/(2a))/2$ on $[-a,a]$, zero outside. This is a continuously differentiable test window. It need not satisfy every analytic assumption of the paper. With $q=\pi/a$ and $k=s-1/2$ its derivative transform is
$$
H(s)=-\frac{q^2\sinh(ka)}{2(k^2+q^2)}
$$
away from the removable singularities. The script checks this by quadrature. Write $P_Q(v)=(Q(1/2+v)-Q(1/2-v))/2$.

| t | a | Im H at the zero | magnitude of the odd part at v = 1/4 |
|---:|---:|---:|---:|
| 14.13472514 | 0.58969616 | 0.07338845 | 1,473.04 |
| 21.02203964 | 0.47710125 | −0.03093085 | 108,809.62 |
| 25.01085758 | 0.43490255 | −0.04518682 | 3,166,199.63 |

The large magnitudes arise because one exponential grows as $e^{tx}$ for a reflected pair on the critical line. The script also prints the first-refinement value, outside the open window in all three examples. These rows use different a values and cannot be added to simulate a zero sum at fixed a. They illustrate individual modes only. The convergence and collective cancellation of the full formula remain separate questions.
