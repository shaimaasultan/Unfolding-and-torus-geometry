# What the continuum adds to the kernel–lattice argument

This is a mathematical review and a proposed criterion. The uniform energy criterion now has a [Lean proof](NormalizedEnergy.lean) with explicit strip and summability inputs. Its decisive bound remains open. See the [remainder analysis](NormalizedEnergy.md) for the scope of the formalization. Page numbers refer to the two local PDFs, including the title pages.

## One function on every translated lattice

Combine Theorem 2 of *A Normalization Framework for the Continuum* (pp. 7–8) with §16.3.1 of *A Kernel–Lattice Criterion Equivalent to the Riemann Hypothesis* (p. 115). Use the revised spacing $h=1/(2a)$ for $a>0$. Every real $x$ has the unique representation

$$x=h(n+r),\qquad n=\lfloor 2ax\rfloor,\qquad r=2ax-n\in[0,1).$$

For the midpoint reflection put $j=\lfloor 2a-r\rfloor$ and $r'=2a-r-j$. Then

$$1-x=h(j-n+r').$$

This corrects the lattice step in Lemma 13 (p. 46). A fixed offset is preserved exactly when $2a-2r$ is an integer. The family of all offsets is always preserved. With the original spacing $1/a$ replace $2a$ by $a$ here.

For **one fixed** remainder $E$, if $E(h(n+r))=E(1-h(n+r))$ for every $n,r$, then $E(x)=E(1-x)$ everywhere. No analytic continuation is needed. This repairs the extension step in Theorem 28 (p. 128) provided the stronger all-offset hypothesis is proved. A single lattice has no finite accumulation point. For example, $\sin(2\pi x/h)$ vanishes on it without vanishing everywhere. Changing the kernel for each offset also loses the inference.

The periodic extension $K(n+r)=k(r)$ in continuum §5.2 (p. 10) is an additional condition. The coordinates alone give a family $k_n(r)$. Any periodic function decaying at positive infinity is identically zero, by following $n+r$ with $r$ fixed. Keep the index for a decaying normalization. Only the cell shape needs to repeat.

## Why symmetry misses a reflected pair

Continuum Theorem 5 (p. 15), step B to C, requires more than uniqueness of the axis. Here is a counterexample using an actual normalized block transform. Set $d=1/4$, $\delta=1/4$, and let $b$ be a nonzero nonnegative even smooth bump supported in $(-1/16,1/16)$. On the unit block use $u=r-1/2$ and

$$k(r)=b(u-d)+2\cosh(d\delta)b(u)+b(u+d).$$

This extends periodically and is midpoint symmetric. With $z=s-1/2$ and $B(z)=\int b(u)e^{zu}\,du$, its centered transform is

$$\int_0^1 k(r)e^{z(r-1/2)}\,dr=2B(z)(\cosh(dz)+\cosh(d\delta)).$$

It is entire, invariant under $s\mapsto1-s$, and has zeros at $s=1/4+4\pi i$ and $3/4+4\pi i$. Even the nonempty zero set restricted to the strip has a unique vertical symmetry axis, since two such reflections would generate a nonzero horizontal translation in a bounded strip. This example concerns the general implication, not zeros of zeta.

The same issue affects §§7–9 and 19 of the longer paper (pp. 55–62, 124–128). In centered coordinates a hypothetical quartet with displacements $\pm\delta\pm i\gamma$ and unit coefficients gives

$$4\cosh(\delta t)\cos(\gamma t).$$

Its odd projection vanishes on every translated lattice, including when $\delta\ne0$. Its growth still records the displacement. This calculation uses the centered version of the $e^{\rho t}$ convention on pp. 143–144. In the main text's $e^{i\rho x}$ convention, the exact midpoint odd part of one mode is $i e^{i\rho/2}\sin(\rho(x-1/2))$. Equation (6.7) on p. 59 cannot pull $e^{-\gamma x}$ outside this reflection. Even a critical-line mode generally has a nonzero odd part.

## Checks on the proposed mechanisms

* **Residues, pp. 47–54.** Write $L=\xi'/\xi$, $F=\widehat A_a$. For a zero of order $m$, $L=m/(s-\rho)+O(1)$. Under Lemma 17's holomorphy hypothesis,

  $$K=F/L=(s-\rho)F(\rho)/m+O((s-\rho)^2).$$

  Thus $K(\rho)=0$ and $K'(\rho)=F(\rho)/m$. The product $LK=F$ is regular. Lemma 19 cannot extract a nonzero residue from this quotient. See the existing Lean results [window_ratio_at_zero and window_mode_residue](ZetaLean.lean#L5004). A separately chosen analytic multiplier $W$ instead gives residue $mW(\rho)$. The entire $\xi$ of §5.4 is nonzero at 0 and 1 and at negative even integers, so its logarithmic derivative supplies none of the proposed poles there. A different completion or additional factors require a fresh contour calculation.
* **Cycles, pp. 16–25, 71, 85–94.** Under Theorem 25's harmonic and parity assumptions, write $\eta_e=A\cos(\lambda u)$ and $\eta_o=D\sin(\lambda u)$. Then $C(s)=(A/\lambda-D)\sin(\lambda s/2)$. Vanishing on an interval forces $D=A/\lambda$ and gives vanishing on every interval. An integer cycle alone makes the sine zero for any amplitudes. Neither selects a unique window. The midpoint balance is a separate condition.
* **Cotangent lock, pp. 94–98.** With $u=\cot(ax)$, $v=\cot(a(1-x))$, $q=\sqrt{uv}$, Theorem 26's expression factors as $(q-u)(q+u-1)$. The second factor matters. Take $a=\arctan 4+\arctan(4/9)$ and $x=\arctan(4)/a$. Then $u=1/4$, $v=9/4$, $q=3/4$ and the lock vanishes away from the midpoint. On $0<a\le\pi/2$ one has $uv\ge1$ and $u>0$, excluding this branch. On that restricted range the lock is unique. Inverting $\Gamma(a)$ for a given height still requires a separate zero test.
* **Height and channel models, pp. 63–86, 98–113, 129–133.** A height filter weights both $\sigma+i\gamma$ and $1-\sigma+i\gamma$ equally if it only sees $\gamma$. Approximating every target height cannot distinguish zero heights. For the bare kernel in §19 with $\cos a=0$, $\cot(a(1-x))=\tan(ax)$ wherever defined, giving $-1$ before a factor of $1/2$.
* **Appendices A–D, pp. 135–147.** On $Z=0$ with $H\ne0$ and $s\ne0$, the deformation gives $\zeta(s)=-sP/H$. Hence $\zeta(s)=0$ exactly when $P=0$. The nonzero $P$ case of Theorem 30 yields a nonzero zeta value. The slice equation $(S-1/2)^2=g(a)$ allows two branches for $g(a)>0$. Forcing $g(a)=0$ remains a separate task.

## A collective test built from the same cell

The following modification uses the exponential convention of Appendix C. It replaces the quotient in Lemma 17 with an independent multiplier. It does not presume that the original explicit formula has this form.

Take the centered uniform probability density on $[-h/2,h/2]$ and convolve it with itself. This gives the triangular density $(h-|t|)_+/h^2$. Its bilateral Laplace transform is

$$W_h(z)=\left(\frac{\sinh(hz/2)}{hz/2}\right)^2,\qquad W_h(0)=1.$$

This choice uses only the cell width. Its zeros are exactly $2\pi i k/h$ for nonzero integers $k$. Thus a cycle can suppress a line mode, but **no off-line mode**. If preserving every line mode is desired, replace $W_h$ by $W_h+W_{h/\sqrt2}$. The two nonnegative multipliers on the imaginary axis have no common zero there. The proof below uses the single width.

Let $\rho$ run over distinct nontrivial zeros with multiplicities $m_\rho$, put $z_\rho=\rho-1/2$, and define

$$S_h(t)=\sum_\rho m_\rho W_h(z_\rho)e^{z_\rho t},\qquad
E_n=\int_0^1 |S_h(h(n+r))|^2\,dr .$$

**Criterion.** For any one fixed $h>0$, RH is equivalent to $\sup_{n\ge0} E_n<\infty$.

**Proof.** In $|\Re z|\le1/2$, $|W_h(z)|\le C_h/(1+|z|^2)$. The zero count recalled on p. 73 gives $O(T\log T)$ zeros up to absolute height $T$, counting multiplicities. Summing over dyadic bands gives $\sum m_\rho|W_h(z_\rho)|<\infty$. The series converges locally uniformly in real $t$. Under RH every exponential has modulus one, giving the uniform bound.

Conversely let $E_n\le B$. For $\Re w=\sigma>0$, Cauchy–Schwarz gives

$$\int_{nh}^{(n+1)h}|S_h(t)e^{-wt}|\,dt\le h\sqrt B\, e^{-\sigma nh}.$$

Hence $G(w)=\int_0^\infty S_h(t)e^{-wt}\,dt$ is holomorphic on $\Re w>0$ by locally uniform convergence. For $\Re w>1/2$, absolute convergence permits termwise integration,

$$G(w)=\sum_\rho\frac{m_\rho W_h(z_\rho)}{w-z_\rho}.$$

The right side is meromorphic by local uniform convergence away from the discrete poles. By uniqueness of continuation it cannot have a genuine pole in $\Re w>0$. Yet each zero there would give a nonzero residue $m_\rho W_h(z_\rho)$, and every other distinct term is regular there. Thus no such zero exists. Reflection excludes $\Re z_\rho<0$ as well. This proves the criterion.

In fact, the same proof works if $E_n=O_\epsilon(e^{\epsilon nh})$ for every $\epsilon>0$. Choose $\epsilon<2\sigma$ in the integral estimate.

**Next step.** Derive the smoothed sum from an independent arithmetic expression using the multiplier $W_h(s-1/2)$ against $\xi'/\xi$ and the exponential $e^{(s-1/2)t}$. Bound its mean square on translated cells uniformly or subexponentially, including every contour term. The continuum partition supplies the integration domains. Parity supplies reflection. Neither supplies the bound. Obtaining it without assuming RH is the open part.
