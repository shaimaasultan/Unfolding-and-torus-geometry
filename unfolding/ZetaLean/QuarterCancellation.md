# Can the first refinement cancel the complete remainder?

Write $P_f(u)=(f(1/2+u)-f(1/2-u))/2$. Cancellation here means $P_M=0$ for the complete real remainder $M$. Its even part may survive.

## What a quarter-turn measures

Fix $a>0$, $u_j=(4j+1)\pi/(4a)$ and $x_\pm=1/2\pm u_j$. At refinement $m=2$ the phase satisfies $au_j=\pi/4+j\pi$. For $\cos a\ne0$ the bare real kernel satisfies

$$
K_a(x_+)=K_a(x_-)=-1,\qquad K_a(x)=\cot(ax)\cot(a(1-x)).
$$

Suppose the odd projection has the single frequency $P_M(u)=B\sin(2au)$. Then $P_M(u_j)=B$ in every cycle. If the identity $K_a=Z+M$ holds at both points, subtracting the two equations gives

$$
B=-\frac{Z(x_+)-Z(x_-)}2.
$$

Thus one independently established equality $Z(x_+)=Z(x_-)$ would suffice for global cancellation in this model. Repeating the cycle measures the same B. The constant $-1$ drops out on subtraction. See **quarter_detect**, **bare_pair_quarter** and **quarter_zero_sum_iff**.

The two-point decomposition is an explicit hypothesis. For a different transformed kernel A one must establish the corresponding pair identity for A. The [height formula](QuarterCycles.md) keeps the spectral height fixed. It does not identify the zero sum Z at two different inputs. If $a\le\pi/2$, $x_+$ at $j=0$ is already outside the open unit interval, so a formula restricted to that interval needs extension.

## What the remaining terms must supply

Take $u_0=\pi/(4a)$. For a nonzero endpoint weight, the normalized real pole contribution is $\cos(ax)$. Its projection is $-\sin(a/2)/\sqrt2$ at this node. By **quarter_compensation_iff**, under the single-frequency hypothesis the other terms together must supply exactly $+\sin(a/2)/\sqrt2$ there.

More explicitly, assume the [Theorem 5 expansion](Theorem5Cycles.md) with $p=1,q=0$, tail R and coefficients $\alpha_k$. The projection of $\cos(2kax)$ is $-\sin(ka)\sin(2kau)$. Subtracting the two convergent series gives

$$
P_M(u_0)=P_R(u_0)-\frac{\sin(a/2)}{\sqrt2}
-\sum_{k\ge0}\alpha_k\sin(ka)\sin(k\pi/2).
$$

**t5_quarter_spectrum** proves this formula without any frequency assumption on M. The weights for $k=0,1,2,3,4,\ldots$ are $0,1,0,-1,0,\ldots$ before multiplication by $\alpha_k\sin(ka)$. In particular the coarse-grid cancellation of every series term no longer applies.

Under the single-frequency hypothesis, **t5_quarter_cancel_iff** gives the precise remaining target

$$
\boxed{P_R(u_0)=\frac{\sin(a/2)}{\sqrt2}
+\sum_{k\ge0}\alpha_k\sin(ka)\sin(k\pi/2).}
$$

## Two checks on sufficiency

* With $M(x)=\cos(2ax)$ and $R(x)=M(x)-\cos(ax)$, the tail is even about zero and the series coefficients vanish. This model passes all coarse cycles, yet $P_M(u_j)=-\sin a$ for every j. Setting $Z=K_a-M$ illustrates why the decomposition alone cannot force balance. This Z is only a constructed function. See **quarter_split_obstruction** for the simultaneous conditions.
* For $0<a<\pi/2$, $M(x)=\cos(4ax)$ gives $P_M(u)=-\sin(2a)\sin(4au)$. Every node $u=n\pi/(4a)$ passes, yet $P_M(1/4)=-\sin(2a)\sin a\ne0$. See **quarter_grid_insufficient**. This example lies outside the single-frequency hypothesis at a.

These tests concern the model. For the actual zeta remainder one still needs a justified contour decomposition, independent verification of the boxed identity or the reflected zero-sum equality, and control of higher frequencies for the global conclusion. See the [Lean source](ZetaLean.lean) and [all-refinements alternative](RefinedLattice.md).

