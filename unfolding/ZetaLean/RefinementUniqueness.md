# Which parts of the heat and Mellin rules are unique?

The [heat-cycle criterion](HeatCycles.md) uses two operations. It damps each integer mode and then integrates over the positive scale. The geometry fixes a phase coordinate and an orientation symmetry. **Reciprocity and integer refinement leave more than one possible damping law and more than one possible spectral weight.** Two composition laws yield precise uniqueness theorems.

| Input | Consequence | Lean declarations |
|---|---|---|
| Spacing on the refined $2a$ grid | Phase increment $1/m$ | `phase_grid_shift` |
| Reflection, three adjacent samples, preservation of constants by the update | Generator proportional to the centered second difference | `symmetric_stencil` |
| Positive continuous composition in time | One exponential per mode | `mode_exponential` |
| Quadratic time scaling, first-mode damping and reciprocal trace | Unique rates $R(k)=\pi k^2$ | `rate_unique`, `cycle_damping_unique` |
| These rates on the cosine modes | Normalized curvature $\partial_u^2/\pi$ on each mode | `normalized_generator` |
| Spectral composition, real derivative at zero, normalization and reflection | Weight $x^{s/2}$ relative to $dx/x$ | `character_exp`, `mellin_weight_unique` |

## 1. Spatial geometry and local curvature

Write $u=2ax-a$ with $a>0$. At refinement $m\ge1$, the physical step $1/(2am)$ changes $u$ by $1/m$. For a linear generator using only the left, central and right values $U,V,W$, spatial reflection gives $l=r$ and annihilating constants gives $l+c+r=0$. Hence

$$
lU+cV+rW=r(U-2V+W).
$$

This proves the shape within a three-sample model. Locality to three adjacent samples is a hypothesis. Even here the size of $r$ is free. With $h=1/m$, the usual centered difference divided by $h^2$ tends to the second derivative for a twice continuously differentiable profile. This last calculus observation is explanatory. The Lean argument for the generator below uses the exact cosine derivative instead.

## 2. Damping from repeated steps

Let $E_k(t)$ be the amplitude multiplier of the integer mode $\cos(k\pi u)$ at time $t\ge0$. In this section $t$ denotes a heat time, separate from the zeta height. The hypotheses of `cycle_damping_unique` are

1. Each $E_k$ is positive and continuous on nonnegative times.
2. $E_k(t+v)=E_k(t)E_k(v)$ for nonnegative $t,v$. This requires the same scalar update on each step.
3. $E_1(1)<1$, so that the first mode actually decays.
4. $E_{mk}(1)=E_k(m^2)$ for integer $m,k$. This is a specified relation between changes in mode and changes in time. The spacing calculation alone does not give the square.
5. $T(x)=\sum_{k\in\mathbb Z} E_k(x)$ satisfies $T(x)=x^{-1/2}T(1/x)$ for all $x>0$.

The logarithm is additive on the positive half-line. Extend it to all real times by subtracting its values on the positive and negative parts. Continuity makes the resulting additive map linear. Thus

$$
E_k(t)=e^{-R(k)t},\qquad R(k)=-\log E_k(1).
$$

The refinement condition now forces $R(mk)=m^2R(k)$ and hence $R(k)=k^2R(1)$. Put $b=R(1)/\pi>0$ and $H(x)=\sum_k e^{-\pi k^2x}$. The trace is $H(bx)$. Its convergence for $x>0$ follows from Gaussian decay. The standard theta reciprocity proved in the [previous section](HeatCycles.md) gives

$$
H(bx)=x^{-1/2}H(b/x)=b^{-1/2}H(x/b).
$$

The first equality uses the assumed symmetry of the new trace. The second uses the known symmetry of $H$. As $x\to\infty$, both $H(bx)$ and $H(x/b)$ tend to 1. Thus $1=b^{-1/2}$, or $b=1$. The amplitude law and the generator on each mode follow,

$$
E_k(t)=e^{-\pi k^2t},\qquad
-R(k)\cos(k\pi u)=\frac1\pi\frac{d^2}{du^2}\cos(k\pi u).
$$

This fixes the generator on the modes. It does not imply that every finite numerical time step has to be the explicit Euler step. In the original spatial coordinate the same second derivative carries the factor $1/(4\pi a^2)$ since $du/dx=2a$.

## 3. A counterexample when the steps need not compose

Keep the same modes and combine two times with positive weights,

$$
M_k(x)=\frac{2e^{-4\pi k^2x}+e^{-\pi k^2x/4}}{3},
\qquad
T_M(x)=\frac{2H(4x)+H(x/4)}{3}.
$$

Lean proves that the trace is this sum, has limit 1 at infinity and satisfies exactly the same reciprocal symmetry. Even the stronger refinement identity $M_{mk}(x)=M_k(m^2x)$ holds for every real $x$. But for $A=e^{-4\pi}$ and $B=e^{-\pi/4}$,

$$
M_1(2)-M_1(1)^2=\frac{2}{9}(A-B)^2>0.
$$

So two identical unit steps differ from a single step of duration two. See `mixed_refines`, `mixed_has_sum`, `mixed_heat_reciprocal`, `mixed_heat_top` and `mixed_not_semigroup`.

The traces also differ at the reciprocal fixed point. As a separate written check, $T_M(1)=4H(4)/3\ge4/3$ by reciprocity. Meanwhile $H(1)\le1+2/(e^\pi-1)<4/3$ by bounding $k^2\ge k$ for positive integers. This shows why the earlier zero test cannot be transferred to the mixture merely by appealing to symmetry.

## 4. Mellin weighting and spectral composition

Fix a scale $x>0$. Write the integrand as $B(x)W_x(s)\,dx/x$, with $B$ the subtracted heat window. Under the substitution $x\mapsto1/x$, the scale measure is unchanged after reversing the bounds. The window satisfies $B(1/x)=\sqrt x B(x)$. To pair the two halves one wants $W_x(1-s)=\sqrt x W_{1/x}(s)$. With the inverse-scale law $W_{1/x}(s)=1/W_x(s)$ this gives the pointwise reflection condition below.

Lean assumes the following directly at each $x$.

- $W_x(0)=1$.
- $W_x(s+z)=W_x(s)W_x(z)$ for all complex parameters $s,z$.
- $W_x$ has a complex derivative $d$ at zero with $d$ real.
- $W_x(s)W_x(1-s)=\sqrt{x}$.

The composition law transports differentiability from zero to every $s$, with $W_x'(s)=dW_x(s)$. Differentiating $e^{-ds}W_x(s)$ gives zero, so $W_x(s)=e^{ds}$. At $s=0$ reflection gives $e^d=\sqrt x$. The real derivative fixes the logarithm uniquely. Therefore

$$
d=\frac12\log x,\qquad W_x(s)=x^{s/2},\qquad
\frac{W_x(s)}{x}=x^{s/2-1}.
$$

The density comparison uses the scale measure $dx/x$. For a continuous density $p(x)\,dx$ invariant under every positive dilation, the change of variables gives $c\,p(cx)=p(x)$. Taking $x=1$ yields $p(c)=p(1)/c$. Choosing $p(1)=1$ fixes the constant. This measure argument is written here separately. The formal theorem proves the weight relative to the chosen measure.

## 5. A counterexample for reflection without spectral composition

Take $q(s)=s/2+s(1-s)(2s-1)$ and $V_x(s)=x^{q(s)}$. Then $q(0)=0$, $q(1)=1/2$ and $q(s)+q(1-s)=1/2$. For positive $x$ the inverse-scale relation and multiplicativity in the **scale** still hold. But $q(2)=-5$ and $q(1)+q(1)=1$. Thus

$$
V_2(2)=1/32,\qquad W_2(2)=2.
$$

Lean checks the exponent reflection, weight reflection, failure of additivity and the explicit different weights in `bent_reflection`, `bent_weight_reflection`, `bent_not_additive` and `bent_weight_differs`. This distinguishes composition of spectral parameters from multiplying spatial scales.

## 6. Consequence for zero selection

With the additional hypotheses, both operations match the [previously verified heat test](HeatCycles.md). For $a_j=\lfloor L_j a/\pi\rfloor\pi/L_j$ and $L_j=(j+1)(j+2)$, its conclusion remains

$$
S(\Gamma(a_j))\longrightarrow1\iff\zeta(1/2+i\Gamma(a))=0.
$$

The lattice supplies the angles. The two composition rules, quadratic scaling and pointwise reflection specify how to turn those angles into the weighted test. The counterexamples show why reciprocity alone cannot justify these choices. This criterion tests heights on the critical line and gives no exclusion of off-line zeros.

All named declarations are in [ZetaLean.lean](ZetaLean.lean).
