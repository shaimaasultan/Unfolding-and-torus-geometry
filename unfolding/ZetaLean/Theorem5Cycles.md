# Theorem 5 on the scaled cycle lattice

Source: Shaimaa Said Soltan, [A Kernel-Lattice Criterion Equivalent to the Riemann Hypothesis](C:/Zeta_Functional_Theta/FinalVersion-JMR-V18N2.pdf), supplied PDF pp. 23–28 and 52. The symbol $\eta_a$ below denotes the explicit-formula remainder, distinct from the Dirichlet eta product in the Python scan.

## What Lean establishes

Use the series displayed on p. 27 as a hypothesis, without assuming the claimed parity equivalence. Write

$$
\eta_a(x)=\sum_{m\ge1}\alpha_m\cos(2max)+d+p\cos(ax)+q\sin(ax)+R_a(x).
$$

In [ZetaLean.lean](ZetaLean.lean), T5Shape uses a real HasSum at each x. The index starts at zero, which allows a constant term or setting the zeroth coefficient to zero. Convergence is a hypothesis. No exchange of summation and integration is required.

Set $u=nk\pi/(2a)$ for integers n,k and $a>0$. Then $X_\pm=1/2\pm u$ are the reflected points obtained by scaling the original centered lattice. Write $P_f(u)=(f(X_+)-f(X_-))/2$. Each pair of cosine phases differs by $4mau=2mnk\pi$. Thus their values agree for every m, including at half turns. By uniqueness of the sum the two series agree. The addition formulas give

$$
\boxed{P_{\eta_a}(u)=P_{R_a}(u)+
(q\cos(a/2)-p\sin(a/2))\sin(nk\pi/2).}
$$

This is **t5_cycle_projection**. It leaves a possible contribution at odd half turns. At full turns $nk=2j$ it yields **t5_full_return** and **t5_scaled_iff**,

$$
P_{\eta_a}(j\pi/a)=P_{R_a}(j\pi/a),\qquad
\eta_a(X_+)=\eta_a(X_-)\iff R_a(X_+)=R_a(X_-).
$$

At $a=\operatorname{principal}(y)$ the same conclusion holds for every positive height y for which the displayed decomposition is valid. The scaling here keeps the frequencies fixed. The identity concerns reflected samples, not the integral condition H3 at every input.

## Exactly what symmetry would finish the argument?

Mirror symmetry of the tail about 1/2 suffices. Lemma 20, p. 26, instead writes $R_a(-x)=R_a(x)$. Even granting that statement, **t5_origin_even_iff** reduces full-return cancellation to

$$
R_a(j\pi/a+1/2)=R_a(j\pi/a-1/2).
$$

This is a unit translation at specific points. A smooth origin-even tail can fail it. For $R(x)=x^2$ its centered odd projection equals u, as checked in **even_tail_obstruction**. This example tests the stated shape and symmetry only. It makes no assertion that the zeta tail is a polynomial.

There is an additional issue with the bare kernel on p. 52. For $N_a=1$ and $\cos a=0$ the cotangent product is identically one wherever defined, by $\cos a=\cos(ax)\cos(a(1-x))-\sin(ax)\sin(a(1-x))$. In the principal interval this calibration fixes $a=\pi/2$, hence $\Gamma(a)=2$. It cannot cover all heights.

## Checking the actual contour in (4.7)

The following analytic checks are separate from the Lean theorems. Use the completed entire xi of p. 23 and the integration variable $s=c'+iv$ with $c'<0$.

**Reflection.** The exponential in the change of variables is $e^{i(1-s)x}=e^{ix}e^{-isx}$. The factor $e^{ix}$ is missing in the displayed argument of Lemma 20. The transformed vertical line has real part $1-c'$, so moving it back also requires a contour argument. Moreover $|e^{isx}|=e^{-vx}$, which is unbounded at one end when x is nonzero.

**Bare cotangent kernel.** For the direct continuation $K_a(s)=\cot(as)\cot(a(1-s))$ of the p. 52 kernel, (4.7) is not absolutely convergent. Here is a proof that does not require estimates for zero spacings.

1. As $|v|\to\infty$, the two cotangents approach opposite imaginary units, so $|K_a(c'+iv)|\to1$. This follows directly from the exponential formula for cotangent. In the calibrated case the product is already one.
2. The functional equation gives $|\xi(c'+iv)|=|\xi(1-c'-iv)|$. Put $w=1-c'-iv$. Its real part exceeds one, so the absolutely convergent zeta series is bounded there and the Euler product is nonzero. The gamma recurrence with $z=w/2$ gives
   $$
   |\Gamma(z)|\le\frac{\Gamma(\Re z+4)}{|z(z+1)(z+2)(z+3)|}=O(|v|^{-4})
   $$
   by the gamma integral. Multiplying by the remaining factors in $\xi(w)=w(w-1)\pi^{-w/2}\Gamma(w/2)\zeta(w)/2$ gives $|\xi(c'+iv)|=O(|v|^{-2})$. Thus $\log|\xi|$ tends to minus infinity at both ends.
3. Along this nonvanishing line $|\partial_v\log|\xi(c'+iv)||\le |\xi'/\xi(c'+iv)|$. The integral of the right side diverges on each infinite tail, since the logarithm has unbounded variation there. On at least one such tail $e^{-vx}\ge1$, and eventually $|K_a|\ge1/2$. This proves divergence of the absolute integral for every real x. It does not evaluate any regularized contour.

**Ratio kernel.** Lemma 19 on p. 25 instead defines $K_a=\widehat A_a/(\xi'/\xi)$. At a zero of multiplicity m, $\xi'/\xi=m/(s-\rho)+O(1)$. If the numerator is holomorphic there, $K_a$ tends to zero. The product $K_a\xi'/\xi=\widehat A_a$ then has no zero residue there. This choice cannot simultaneously supply a nonzero weight $K_a(\rho)$ at that zero. It must be distinguished from direct continuation of the bare kernel.

**Residues.** With this completed xi the trivial zeros of zeta cancel gamma poles, and the factors $s(s-1)$ remove the endpoint singularities. Equivalently, reflection gives $\xi(-2m)=\xi(1+2m)\ne0$ for positive m, and $\xi(0)=\xi(1)=1/2$. Thus the residues attributed to $\xi'/\xi$ alone in §§5.7–5.8 need to be recomputed. Poles of a separate kernel require their own analysis.

## Conclusion

A proof for the actual remainder needs a single specified spectral kernel, a justified contour and residue expansion, and the sampled tail identity above for that expansion. Assuming the parity equivalence in Theorem 5 would bypass the issue under investigation. The verified cancellation of the trigonometric terms supplies an exact test for any corrected expansion of the displayed form.
