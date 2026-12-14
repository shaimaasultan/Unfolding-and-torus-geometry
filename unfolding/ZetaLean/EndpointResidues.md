# Endpoint residues of the reflected cotangent kernel

The starting point is the bare kernel in [A Kernel-Lattice Criterion Equivalent to the Riemann Hypothesis](C:/Zeta_Functional_Theta/FinalVersion-JMR-V18N2.pdf), §§5.8 and 14.1, with normalization $N_a=1$. The calculation uses the entire Riemann xi and the positive exponential $e^{isx}$ of the paper. It is local and requires no deformation of the contour. The angle $a$ is real with $0<a<\pi$ unless indicated otherwise.

## 1. What the image gives

The first equality in the supplied image is Euler reflection in absolute value. Write $\Gamma_E$ for Euler's gamma function to distinguish it from the lattice height $\Gamma(a)$. Away from integer arguments,

$$
\Gamma_E(s)\Gamma_E(1-s)=\frac{\pi}{\sin(\pi s)}.
$$

The final equality in the image fails at $s=1/4$. Its left magnitude is $\pi\sqrt2\approx4.442883$, whereas the proposed cotangent magnitude is $1+\pi\approx4.141593$. The corrected relation is

$$
\boxed{K_\pi(s)=\cot(\pi s)\cot(\pi(1-s))
=1-\left(\frac{\Gamma_E(s)\Gamma_E(1-s)}{\pi}\right)^2.}
$$

Indeed $\cot(\pi(1-s))=-\cot(\pi s)$ and $1+\cot^2 z=1/\sin^2 z$. This is an identity of complex values without absolute values. At $a=\pi$ the kernel has double poles at 0 and 1, with leading terms $-1/(\pi^2(s-w)^2)$ and no simple term. The simple-pole formulas below cannot be applied at that boundary. Multiplying a double pole by a holomorphic factor can introduce a simple term from its derivative.

## 2. Bare kernel

$$
K_a(s)=\cot(as)\cot(a(1-s))=
\frac{\cos(as)\cos(a(1-s))}{\sin(as)\sin(a(1-s))}.
$$

The numerator equals $\cos a$ at both endpoints. The denominator has derivatives $a\sin a$ at 0 and $-a\sin a$ at 1. Both derivatives are nonzero throughout the open principal range. Thus, setting $r_a=\cot(a)/a$,

$$
\operatorname{Res}_0 K_a=r_a,\qquad \operatorname{Res}_1 K_a=-r_a.
$$

At $a=\pi/2$ the meromorphic continuation of $K_a$ is the constant 1, so both residues vanish. A multiplier $N_a(s)$ analytic at the endpoints would separately multiply the two residues by $N_a(0)$ and $N_a(1)$.

## 3. Multiplication by the logarithmic derivative

Let $L=\xi'/\xi$. Since $\xi(1-s)=\xi(s)$ and $\xi(0)=\xi(1)=1/2$, L is regular at both points with $L(1)=-L(0)$. The two sign changes cancel. Set $A_a=r_aL(0)$.

| Factor | Residue at 0 | Residue at 1 |
|---|---|---|
| $K_a$ | $r_a$ | $-r_a$ |
| $K_a L$ | $A_a$ | $A_a$ |
| $K_a L e^{isx}$ | $A_a$ | $A_a e^{ix}$ |

For the numerical value use $\xi(s)=(s-1)\pi^{-s/2}\Gamma_E(1+s/2)\zeta(s)$ near zero. Logarithmic differentiation with $\zeta(0)=-1/2$, $\zeta'(0)=-\log(2\pi)/2$ and $\Gamma_E'(1)=-\gamma_E$ gives

$$
L(0)=\tfrac12\log(4\pi)-1-\tfrac12\gamma_E\approx-0.0230957089661210.
$$

Here $\gamma_E$ is the Euler–Mascheroni constant. At $a=0.589696164585552$ the bare residue is approximately $2.53437271249351$ at zero and the common weight is approximately $-0.0585331345794289$. At $a=2$ the common weight is approximately $0.00528496284082594$.

## 4. Does the endpoint sum force the coefficient ratio?

The endpoint sum is $P(y)=A_a(1+e^{iy})$. The equal weights alone give ratio 1 if $A_a\ne0$. They are weights of the constant and exponential terms, not the cosine and sine coefficients. At the paper's argument $y=x$ the frequency is 1. Taking $y=ax$ below is an explicit change of argument.

For $A_a\ne0$ remove the constant, divide by the common weight and take the real part,

$$
F(x)=\Re\left(P(ax)/A_a-1\right)=\cos(ax).
$$

This has coefficient pair $(1,0)$. Now apply the paper's midpoint reflection to form the **even part** and normalize it by its midpoint value,

$$
H(x)=\frac{F(x)+F(1-x)}{2\cos(a/2)}
=\cos(a(x-1/2))
=\cos(a/2)\cos(ax)+\sin(a/2)\sin(ax).
$$

The coefficient pair is therefore uniquely $(\cos(a/2),\sin(a/2))$ under the unit normalization, and $c_1/c_2=\cot(a/2)$. This gives the earlier height $\Gamma(a)=(c_1/c_2)(c_1/c_2+1)$.

The projection discards the odd part $[F(x)-F(1-x)]/2=-\sin(a/2)\sin(a(x-1/2))$. It is generally nonzero. The common weight has canceled, so this construction cannot show that zeta itself forces the ratio. A proof for the complete remainder would need a derivation of the projection in the contour formula or an independent cancellation of the discarded part with other contributions. At $a=\pi/2$ the endpoint sum is zero and cannot be divided by its weight.

## 5. Verification and limits

[Lean source](ZetaLean.lean) uses punctured complex limits of $(s-w)f(s)$ for the local coefficients. The denominator derivative proves the zero is simple. The relevant declarations are bare_residues, xiSlope_opposite, contour_residues, gamma_cot_link, projected_balance, projected_unique and half_pi_no_weight. Their expressions retain $L(0)$ symbolically. The explicit Euler-constant evaluation and boundary Laurent expansion are given separately above. The results establish no global contour convergence or zero-location claim.

[check_residues.py](check_residues.py) independently checks the logarithmic derivative using numerical differentiation at zero, compares both limits near both endpoints at three parameters, and checks the projected formula and the image counterexample. Run it with Python and mpmath. The numerical checks use 85 decimal digits and are not interval certificates.
