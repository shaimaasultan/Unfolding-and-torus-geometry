# The remaining logarithmic derivative and a residue test for the critical line

**Conclusion.** For the signed level-six kernel, the two residues below lie on the same real line in the complex plane exactly when a nonreal zero lies on the critical line. The proof covers arbitrary multiplicities. Reciprocal phase composition and the local ratio in equation (5.6) allow the two residues to have different arguments. A proof of alignment for the actual spectrum remains open.

## 1. What is being tested

Use the [completion-factor calculation](CompletionCorrection.md) and [signed kernel](SixCellTest.md). Write

$$
k=s-\tfrac12,\quad P(s)=s(s-1)/2,\quad \xi=P\Lambda,
\quad C_{\rm ext}(s)=k/2.
$$

Here $C_{\rm ext}$ denotes the removable extension of the correction coefficient. It is distinct from the earlier real eta component called $C(t)$ in the Lean file. The extension is necessary because neither logarithmic derivative can be evaluated directly at a zero. In particular $\Re C_{\rm ext}(\rho)=(\Re\rho-1/2)/2$.

For $a=\pi/2$ and $u=2ax-a$, set

$$
J(u)=\cos^2(u)\sin(6u)/6,\quad K=-J'/2,
\quad M(s)=\int_{-a}^a J(u)e^{-ku}\,du.
$$

The signed derivative transform is $H(s)=T_s K'=-k^2 M(s)/2$. The remaining term in the previous substitution is

$$
R(s)=\frac{P(s)}2\frac{\Lambda'(s)}{\Lambda(s)}M(s).
$$

This is the specific residual from the finite-window calculation. Identifying it with the entire remainder in equation (5.4) would require additional proof.

For the numerator $A=\widehat A_a$ in equation (5.6) on p. 22 of Shaimaa Said Soltan's *A Kernel-Lattice Criterion Equivalent to the Riemann Hypothesis*, test the hypothesis

$$
H(s)=\frac{A(s)}{\xi'(s)/\xi(s)}
$$

in a punctured neighborhood of $\rho$ where the divisor is nonzero. The formal hypothesis is `ratio56Near`. It is essential to distinguish an independently computed $A$ from the product $A_*(s)=(\xi'/\xi)(s)H(s)$, which satisfies the ratio by construction. Lean treats both cases. The second case supplies an unconditional diagnostic for the actual xi function, without proving that the paper's Fourier transform equals $A_*$.

## 2. Exact local calculation

Write $\xi(s)=(s-\rho)^m g(s)$ with $m\ge1$ and $g(\rho)\ne0$. The entire xi is nonzero at 0 and 1. Local analytic factorization gives

$$
\frac{\xi'}{\xi}=\frac m{s-\rho}+\frac{g'}g,\qquad
\frac{\Lambda'}{\Lambda}=\frac{\xi'}{\xi}-\frac1s-\frac1{s-1}.
$$

The two logarithmic derivatives have the **same residue $m$**. No simple-zero hypothesis enters. For each residue Lean proves the corresponding punctured limit of $(s-\rho)f(s)$. Let $U=mM(\rho)$ and $y=(\rho-1/2)^2$. Equation (5.6) now gives

$$
\alpha=\operatorname{Res}_\rho A=-\frac y2 U,\qquad
\beta=\operatorname{Res}_\rho R=\frac{y-1/4}{4}U.
$$

In particular $\alpha+2\beta=-U/8$. Multiplying by the complex conjugate and taking the imaginary part gives the exact identity

$$
\boxed{\operatorname{Im}(\alpha\overline\beta)
=\frac{\Re C_{\rm ext}(\rho)\,\Im\rho}{8}|U|^2
=\frac{(\Re\rho-1/2)\Im\rho}{16}|U|^2.}
$$

This formulation avoids dividing by a potentially vanishing spectral coefficient. For positive imaginary part the sign distinguishes the two sides of the critical line whenever the moment is nonzero. The imaginary part being zero allows either the same or opposite directions of the two complex residues.

## 3. Can a vanishing moment hide an off-line zero?

Lean rules this out for the specified kernel. Its three-harmonic expansion is

$$
J(u)=\frac{\sin4u}{24}+\frac{\sin6u}{12}+\frac{\sin8u}{24}.
$$

Integrating each sine mode twice by parts and clearing denominators yields, with $y=k^2$,

$$
(y+16)(y+36)(y+64)M(s)
=2(3y-32)(e^{-k\pi/2}-e^{k\pi/2}).
$$

For $\Im s\ne0$ and $\Re s\ne1/2$, the two exponentials have unequal moduli and $\Im y=2(\Re s-1/2)\Im s\ne0$. Both factors on the right are nonzero. Hence $M(s)\ne0$. This proves the promised equivalence at every nonreal xi zero in the ratio model,

$$
\boxed{\operatorname{Im}(\alpha\overline\beta)=0
\quad\Longleftrightarrow\quad \Re C_{\rm ext}(\rho)=0
\quad\Longleftrightarrow\quad \Re\rho=1/2.}
$$

For $A_*$, `nonreal_zero_test` gives this criterion for any nonreal Riemann zeta zero with positive real part. It proves an equivalence, leaving the left side to be established.

## 4. What reciprocal symmetry actually contributes

Each positive integer refinement gives the exact phase product $\phi_m(s,u)\phi_m(1-s,u)=1$. The correction coefficients add to zero at $s,1-s$ for every $s$. For instance $1/4+i$ satisfies both relations at every refinement and has $\Re C_{\rm ext}=-1/8$. This example is a point in the strip with no claim that it is a zeta zero.

The primitive is odd, so $M(1-s)=-M(s)$. Both $A_*$ and $R$ are even under $s\mapsto1-s$ away from the completion endpoints. At reflected poles both residues change sign. Thus the quantity $\operatorname{Im}(\alpha\overline\beta)$ is **unchanged** under this reflection. Complex conjugation reverses its sign. A conjugate pair can therefore cancel in a sum while each term remains nonzero. Only when reflection and conjugation give the same point does this reasoning force the quantity to equal its own negative. That coincidence is exactly the desired critical-line condition.

### An independent check of the logical implication

For a separate example take $w=1/4+i$, $d=(w-1/2)^2$, and

$$
Q(s)=\left[((s-1/2)^2-d)((s-1/2)^2-\bar d)\right]^2,\qquad
X(s)=\frac{Q(s)}{2Q(0)}.
$$

Then $X(1-s)=X(s)$, $X(\bar s)=\overline{X(s)}$, and $X(0)=X(1)=1/2$. Define $\Lambda_X=X/P$ and $A_X=(X'/X)H$. The same local ratio, centered phase refinements and reflection laws hold. The double zero at $w$ has a nonzero imaginary residue product by the preceding algebra. This written example checks the sufficiency of the symmetry and local ratio assumptions. It does not reproduce the arithmetic data of zeta or prove a counterexample to RH. The polynomial example and numerical calculations are separate from the Lean proof.

## 5. Two sufficient conditions and their cost

- If the remaining term has zero residue at a nonreal zero, the criterion forces the critical line. This stronger requirement has no derivation here.
- If the independent numerator in (5.6) extends continuously through the zero, its residue vanishes. Lean proves that the critical line follows and that $H(\rho)=0$. This erases the same spectral coefficient needed in (5.3). A meromorphic numerator with a matching pole can retain it.

The useful target is therefore alignment at **individual** poles while allowing nonzero residues. A proof would have to use information in the independently defined transform or additional zeta structure beyond reciprocal pairing. Merely imposing alignment for all nonreal zeros would restate the critical-line claim for this kernel.

## 6. Reproduction

The [Lean proof](ZetaLean.lean) includes `xi_order_residue`, `lambda_same_residue`, `pair_residues`, `moment_polynomial`, `moment_ne_offline`, `residue_skew_identity`, `residue_formula56_iff`, `nonreal_zero_test`, `continuous_numerator_lock`, `continuous_numerator_silent`, `lambda_residue_lock` and `reflected_pair_not_lock`.

The [numerical check](check_residue_lock.py) computes the integrals and symmetric residue approximations at 90-digit working precision. Run it from the workspace root with Python and mpmath.

    python -B ZetaLean/check_residue_lock.py

At the first numerical critical-line zero, using $m=1$ for this check, the candidate residues are approximately $0.012963755182121i$ and $-0.006489988435991i$. Both are nonzero. In the polynomial model the imaginary product at $w$ is approximately $-1.27051493\times10^{-6}$. It has the same sign at $1-w$ and the opposite sign at $\bar w$. Numerical tests do not certify the multiplicity of a zeta zero.
