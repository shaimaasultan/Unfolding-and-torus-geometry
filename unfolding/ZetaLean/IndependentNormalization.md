# What survives normalization in equation (5.6)?

A zero of the quotient can carry measurable information in its first-order limit. For the compact window in Lemma 19, the ordinary residue of the spectral integrand is zero. For a pair of surviving residues in the [signed level-six model](ResidueLock.md), a common normalization leaves their relative angle unchanged. These statements address different assumptions.

**Normalization convention.** The recovered mode uses the transform coefficient once. At $2a=\pi$ its scaled limit has denominator $\pi$. The $4\pi$ example in §6 applies a second spatial weight. See [the paper comparison](#7-where-the-normalization-enters).

## 1. A spatial input chosen independently of the zeros

Use §5.2 and equation (5.6) on p. 22 of Shaimaa Said Soltan's *A Kernel-Lattice Criterion Equivalent to the Riemann Hypothesis*. Take the compact support in Lemma 19 on p. 25 literally. Write

$$
F(s)=\widehat A_a(s)=\int_0^1 A_a(x)e^{-isx}\,dx,\qquad
L(s)=\xi'(s)/\xi(s),\qquad Q(s)=F(s)/L(s).
$$

Here $Q$ denotes the spectral quotient to distinguish it from the spatial product $N_a D_a$. Choose $A_a$ before using $L$. The contour construction involving $L$ would require a separate independence argument. The Lean proof needs only continuity of the spatial input on the finite window. For a noncompact input the same local argument applies wherever the transform extends continuously. Decay on the real axis alone requires a separate convergence check for complex frequencies.

At any xi zero $\rho$ of multiplicity $m>0$, the limit of $(s-\rho)L(s)$ is $m$. Thus

$$
Q(s)=(s-\rho)\frac{F(s)}{(s-\rho)L(s)},\qquad
\boxed{Q(\rho)=0,\quad mQ'(\rho)=F(\rho)}
$$

for the continuous extension. This corrects the limit following the expansion in Lemma 19. Even at a simple zero the factor $s-\rho$ remains. A real spatial function also needs an extension before one can evaluate $A_a(\rho)$.

The integrand $L(s)Q(s)e^{isx}$ has zero residue there. Its regular value after continuation can still be nonzero. In particular, replacing $Q(\rho)$ by $Q'(\rho)$ in a residue sum would require a new contour argument. For a general numerator $B$ with $\lim_{s\to\rho}(s-\rho)B(s)=\alpha$, the quotient instead has limit $\alpha/m$. A nonzero weight requires a nonzero pole coefficient. Defining $B=L H$ supplies one when $H(\rho)\ne0$ but uses the very logarithmic derivative one wanted to recover independently.

Lean proves these statements in [ZetaLean.lean](ZetaLean.lean) via `window_ratio_at_zero`, `window_mode_residue` and `meromorphic_restore`.

### Measuring the mode as the pole is approached

The pole belongs to $L$. No assigned value at the pole enters the following measurement. For real $x$, keep the Fourier phase from the paper and extract the leading coefficient of the quotient on a punctured neighborhood,

$$
M_\rho(x)=\lim_{s\to\rho}\frac{Q(s)e^{isx}}{s-\rho}
=\frac{F(\rho)}{m}e^{i\rho x}.
$$

This is a proposed refinement of the limit in Lemma 19. For a simple zero it gives exactly $F(\rho)$ at $x=0$. For any multiplicity the transform is recovered as $mM_\rho(0)$. No equality with a separate spatial value $A_a(\rho)$ has been assumed. This observation is different from the centered moment $M(s)$ below.

Write $\rho=\sigma+i t$. If $F(\rho)\ne0$, then $|M_\rho(x)|=|F(\rho)/m|e^{-tx}$, so

$$
\boxed{t=\log\frac{|M_\rho(0)|}{|M_\rho(1)|}.}
$$

The Lean theorems `pole_observation`, `mode_height` and `window_height_from_limits` prove the punctured limit and the height formula. The latter takes a nonzero transform as an explicit hypothesis. The result applies to one isolated mode, even if $\sigma\ne 1/2$. Taking magnitudes loses the real-part phase. It therefore supplies no proof of alignment. The oscillation in $x$ has angular frequency $\sigma$ under the paper's $e^{isx}$ convention.

The numerical test below recovers $14.13472514173469379$ from the two samples along both approach directions. This checks the measurement law at a supplied zero. Locating the pole independently or separating one mode in a sum is another problem. If the transform vanishes there too, this first-order observation cannot give the height.

## 2. What happens if both residue channels are required?

Now add the local identification in `ratio56Near` that $Q$ equals the centered derivative transform $H$ of the signed level-six kernel. This is an additional hypothesis. With $y=(\rho-1/2)^2$, $U=mM(\rho)$ and $M$ the centered moment of $J$, the [residue calculation](ResidueLock.md) gives

$$
\alpha=-yU/2,\qquad \beta=(y-1/4)U/4.
$$

Here $\beta$ belongs to the specific $\Lambda'/\Lambda$ remainder in that calculation. At a nonreal zero $y\ne0$. For the compact numerator $\alpha=0$, so $U=0$ and $\beta=0$ as well. Lean proves this conditional implication in `window_both_silent`. The compact input alone says nothing about the separate remainder without this identification.

## 3. Distinguishing oscillation from alignment

For a nonzero $\alpha$ the weighted sum $\alpha+2\beta=-U/8$ cannot vanish. Normalize by that sum. This is a diagnostic defined from the residues, separate from the spatial normalization $N_a$.

$$
D=\frac{\alpha}{\alpha+2\beta}=4(\rho-1/2)^2,\qquad
\Im D=\frac{2\Im(\alpha\overline\beta)}{|\alpha+2\beta|^2}
=8(\Re\rho-1/2)\Im\rho.
$$

The first and last formulas follow from `normalized_residue_pair` and `normalized_residue_56`. The middle expression follows by multiplying by the conjugate denominator. The multiplicity and the entire oscillating common factor cancel. A nonreal zero with both residues present therefore needs an independent reason for $D$ to be real.

For any nonzero common complex multiplier $c$, the ratio stays fixed and the skew changes by $|c|^2$. In particular, a simultaneous sign flip cannot reverse the skew. If the initial skew is nonzero and the scaled skew tends to zero, both scaled squared magnitudes tend to zero by `skew_decay_suppresses_both`. This applies to a fixed pair under common scaling. A spatial modification that changes the two channels differently needs its own transform calculation. If the skew itself changes sign across refinements, measure the two channels separately and check whether the same factor really multiplies both.

## 4. Reproducible test

Run [check_independent.py](check_independent.py) with Python and mpmath from the workspace root.

    python -B ZetaLean/check_independent.py

As a trial spatial input use $A_a(x)=-J'(\pi(x-1/2))/2$ on the window with $J(u)=\cos^2 u\sin(6u)/6$. It has midpoint value $-1/2$. This choice tests the [signed normalization](SixCellTest.md) without assuming the paper uniquely determines $A_a$ or that $Q=H$.

At $\rho\approx1/2+14.1347251417i$, the numerical transform is about $274.23686-188.50355i$. For a real step $h=10^{-24}$ the quotient magnitude is about $3.33\cdot10^{-22}$ and $|Q(\rho+h)/h-F(\rho)|$ is about $5.93\cdot10^{-22}$. An imaginary step of the same size gives comparable errors. This is a numerical simple-zero check. The Lean argument allows any multiplicity.

At the algebraic probe $w=1/4+i$ with $U_j=(-1)^je^{ij}/j$, the skew is $-1/(64j^2)$ while $D=-3.75-2i$ for every positive $j$. Both amplitudes decay. This probe makes no claim that $w$ is a zeta zero.

## 5. Measuring the real part under successive refinements

For the isolated limit above put $b=F(\rho)/m$ where $m$ is the multiplicity, and write $M_\rho(x)=b e^{i\rho x}$. Keep the same input and pole at each subdivision. In the strip $0<\sigma=\Re\rho<1$, the centered phase is unambiguous for $0<x\le1$. For $b\ne0$ the principal argument of $e^{-ix/2}M_\rho(x)\overline{M_\rho(0)}$ is $(\sigma-1/2)x$, since its absolute angle is less than $1/2$ radian. Lean uses the equivalent test for alignment without an argument function or division,

$$
T(x)=\Im\left(e^{-ix/2}M_\rho(x)\overline{M_\rho(0)}\right)
= |b|^2 e^{-t x}\sin((\sigma-1/2)x).
$$

Thus $T(x)=0$ at **one positive separation** in this range exactly when $\sigma=1/2$. The factor $|b|^2$ preserves both samples and removes the initial phase. The theorems `phase_test_formula`, `phase_test_lock` and `window_phase_from_limits` give the formula, equivalence and connection to the first-order limit in (5.6). Nonvanishing of $F(\rho)$ remains a hypothesis.

### Subdividing a cell

Adjacent nodes $(j+r)/(2a)$ have separation $d=1/(2a)$, independent of $r$. At $a=\pi/2$ this gives $d=1/\pi$. At the first binary subdivision the separation is $d/2$. These are separations in the Fourier variable $x$ when sampled on the spatial lattice. The half-angle $\pi/4$ belongs to the kernel calibration. It does not replace the Fourier phase.

For any real separation $d$ write $D_\rho(d)=e^{i(\rho-1/2)d}$. For positive integers $p,q$,

$$
[D_\rho(d/(pq))^q]^p=D_\rho(d),\qquad
D_\rho(d)D_{1-\rho}(d)=1.
$$

These are `phase_refine`, `phase_refine_twice` and `phase_reciprocal`. They hold for **every** complex parameter. The theorem `phase_refinement_counterexample` uses the probe $1/4+i$ from `reflected_pair_not_lock`. It satisfies both the original reciprocal phase law and the centered Fourier reciprocal law. Its test is nonzero at every $x=1/p$ for every nonzero amplitude. The probe tests the logical strength of the phase laws alone. It is neither a claimed zeta zero nor a construction satisfying every arithmetic hypothesis of the paper.

### A rate test for normalization

A small value on a fine lattice is inconclusive because $T(0)=0$ for every $\rho$. Lean proves in `phase_test_slope` that

$$
T'(0)=|b|^2(\sigma-1/2).
$$

Consequently for fixed $d>0$ and $b\ne0$ the derivative gives

$$
\lim_{p\to\infty}\frac{p\,T(d/p)}{d\,|M_\rho(0)|^2}=\sigma-\tfrac12.
$$

This last sequence formula follows by taking the difference quotient along $d/p$. Section 6 below also proves the scaled sequence limit in Lean. For the next step one would need an independent estimate $T(d/p)=o(1/p)$ at each actual zero with nonzero amplitude. A bound proportional to $1/p$ holds even off the line. If the input changes with the refinement, control the amplitude separately or divide by its squared magnitude at each step.

The [numerical check](check_independent.py) tests the supplied first zero and probes $1/4+i$ and $3/4+i$. With $d=1$, $b=2-3i$ and a million subdivisions, the two probes give raw values near $\mp3.25\cdot10^{-6}$ and scaled values near $\mp0.24999975$. Their sum cancels although neither probe locks individually.

## 6. The scaled limit on the 2a-lattice

Fix $a>0$ and one mode $M(x)=b e^{i\rho x}$, with $\rho=\sigma+it$. Let $n$ denote the subdivision count, independently of the zero multiplicity $m$. The midpoint-centered measurement uses the positive separations $x_n=1/(2an)$. Since $T(0)=0$,

$$
nT(x_n)=\frac1{2a}\frac{T(x_n)-T(0)}{x_n}
\longrightarrow\boxed{\frac{|b|^2}{2a}(\sigma-1/2)}.
$$

Theorems `scaled_phase_limit` and `scaled_phase_lock` in [Lean](ZetaLean.lean) prove this limit and its zero criterion. With $b=\widehat A_a(\rho)/m$, `window_scaled_phase` applies the result to the first-order limit of equation (5.6), assuming the Fourier value is nonzero. It does not assume RH.

### Which changes of normalization can remove this limit?

**A common amplitude at each refinement.** Allow $b_n$ to be any complex sequence. By `scaled_phase_factor` the measurement at step $n$ is $|b_n|^2$ times the corresponding unit-amplitude measurement. If $\sigma\ne1/2$ the latter tends to a nonzero constant, so division is legitimate for all sufficiently large $n$. The exact alternative proved in `varying_phase_lock` is

$$
nT_{b_n}(x_n)\to0
\quad\Longleftrightarrow\quad
\sigma=1/2\quad\text{or}\quad |b_n|^2\to0.
$$

Thus nonzero samples at every finite step can still lose all amplitude in the limit. This statement covers arbitrary phase rotations shared by the two samples. It does not assume that the sequence of amplitudes has a limit.

**Comparison with an additional real spatial multiplier.** Test a real function $N$ continuous at the midpoint by sampling $N(1/2+x)M(x)$. The phase test is multiplied by $N(1/2+x)N(1/2)$. In `tapered_phase_limit` and `tapered_phase_lock` the limiting factor is exactly $N(1/2)^2$. Neither evenness nor differentiability of the taper is required. A zero midpoint would erase the reference sample. This calculation explicitly models multiplication of a recovered mode in space. Multiplication before a Fourier transform is a different operation.

**Extra weighting of the recovered samples.** As a comparison only, use the continued spatial product $N(x)=K(\pi x-\pi/2)$ at $a=\pi/2$. Here $K=-J'/2$ and `six_normalized` identifies this product on the open window. Its midpoint value is $-1/2$. Theorem `six_spatial_limit` gives

$$
\lim_{n\to\infty} nT_N(1/(\pi n))
=\frac{|b|^2(\sigma-1/2)}{4\pi}.
$$

At $\rho=1/4+i$ with unit amplitude, `six_spatial_probe` proves reciprocal phase compatibility at every refinement and a nonzero limit $-1/(16\pi)$. This is a counterexample to inferring cancellation from these geometric identities. It makes no assertion that the probe is a zeta zero.

Separately, `six_scaled_phase_lock` uses the centered derivative transform $H(\rho)$ from the [residue calculation](ResidueLock.md) as the amplitude. For every nonreal parameter its scaled measurement tends to zero exactly on the critical line. The key input is that $H$ cannot vanish off the line by `moment_ne_offline`. This separate calculation does not identify $H$ with the independent Fourier numerator.

### Numerical check of the sign change with extra weighting

The [test script](check_independent.py) samples the signed product directly, with $b_n=(-1)^ne^{in}$ and $t=1$. The entries are the scaled measurements.

| Subdivisions | $\sigma=1/4$ | $\sigma=1/2$ | $\sigma=3/4$ |
|---:|---:|---:|---:|
| 2 | 0.013269 | 0 | −0.013269 |
| 3 | 0.008324 | 0 | −0.008324 |
| 6 | −0.009047 | 0 | 0.009047 |
| 100 | −0.019790 | 0 | 0.019790 |
| $10^{12}$ | −0.019894 | 0 | 0.019894 |

The sign changes because the displaced spatial sample crosses a sign boundary of $K$. Near the midpoint the two real factors have the same sign. The central column rounds to zero. The probes illustrate geometry only.

**Remaining question.** For a surviving isolated mode, the proposed limit is equivalent to the critical-line condition. The calculations above give no independent reason why every actual zero should satisfy it. An argument based on a full spectral sum would need to justify separation of individual modes because opposite offsets can cancel in pairs.

## 7. Where the normalization enters

The reference here is *A Kernel-Lattice Criterion Equivalent to the Riemann Hypothesis*, printed pages 18, 21, 22, 25 and 34. Separate the spatial product $K_a^{\rm sp}$ from the spectral quotient $Q$ because the paper uses $K_a$ in both roles.

| Paper | Role in the calculation |
|---|---|
| Definition 1 and (5.2) | $K_a^{\rm sp}(x)=N_a(x)D_a(x)$. The product has midpoint value $-1/2$. In general this does not specify $N_a(1/2)$ alone. |
| (5.1) and (5.3) | $A_a$ is given by a contour integral. Each spectral term in (5.3) is a coefficient times $e^{i\rho x}$. There is no additional spatial multiplier on that term. |
| (5.5) and (5.6) | The numerator is the Fourier transform of $A_a$. The denominator is $L=\xi'/\xi$. |
| Paragraph preceding Lemma 19 and the lemma | The text describes the transform of the calibrated kernel and then calls $A_a$ the calibration kernel. This supports using the calibrated product as input. |
| (7.1) | The text describes reproducing the calibrated kernel on the lattice. A lattice identity alone does not identify functions everywhere in the Fourier integral. |

**Interpretation used in Lean.** For the calibrated-input calculation assume $A_a(x)=N_a(x)D_a(x)$ for $0<x<1$ with the compact window of Lemma 19. This identification is explicit in `amplitude_calibrated`. The proof ignores endpoint values, so it does not divide by a vanishing sine. The contour definition (5.1) and the spatial definition (5.2) use different symbols. Agreement of the contour output with this spatial input throughout the window is a separate analytical question. For the project's particular signed profile, `six_amplitude_normalized_once` proves the product formula directly from `six_normalized`.

For multiplicity $m>0$ the first-order coefficient defined in this project is

$$
b=Q'(\rho)=\frac{1}{m}\int_0^1 N_a(u)D_a(u)e^{-i\rho u}\,du.
$$

The spatial normalization is inside the integral. It cannot generally be replaced by its midpoint value. The symbol $b$ denotes our first-order observation, distinct from the ordinary value $Q(\rho)$ in Lemma 19. With a regular numerator that ordinary value is zero, as shown in §1. The calculation does not validate the claimed nonzero ordinary interpolation or identify the derivative with a residue in (5.3).

By uniqueness of the punctured limit, `observed_mode_unique` fixes the measured mode as $M(x)=b e^{i\rho x}$. The conjugate product gives $b\bar b=|b|^2$ automatically. For $a=\pi/2$, `six_first_order_observation` and `six_input_phase_limit` give

$$
\boxed{\lim_{n\to\infty}nT(1/(\pi n))=\frac{|b|^2}{\pi}(\Re\rho-1/2).}
$$

Multiplying both recovered samples by the spatial profile again replaces $M(0)=b$ by $-b/2$. Lean proves in `second_taper_changes_mode` that this changes the recovered mode whenever $b\ne0$. Its phase limit acquires the additional factor $1/4$ in §6. Removing this factor preserves the zero criterion and corrects the magnitude.

The [numerical comparison](check_independent.py) uses the same $b$ computed by Fourier quadrature in both columns, with trial multiplicity one and $10^{12}$ subdivisions. Values are divided by $|b|^2$ so that the effect of the extra weighting is visible.

| Algebraic probe | Calibrated input only | Extra spatial weighting |
|---|---:|---:|
| $1/4+i$ | −0.07957747155 | −0.01989436789 |
| $1/2+i$ | 0 | 0 |
| $3/4+i$ | 0.07957747155 | 0.01989436789 |

The middle row rounds to zero. The probes are test parameters, with no claim that they are zeros of zeta.

## 8. Translated lattice and simultaneous offsets

**Result.** For a nonzero isolated mode the locally normalized measurement is exactly the same at all starting points, even at finite refinement. Consequently simultaneous agreement alone places no restriction on $\Re\rho$. Zero average over the offsets would suffice, but it requires a separate proof.

### What is held fixed

Fix $a>0$, a complex parameter $\rho=\sigma+it$ and a single nonzero amplitude $b$ for that mode and scale. Use the calibrated amplitude from §7 when its hypotheses apply. For $n\in\mathbb Z$, $0\le r<1$, and $m\ge1$ put

$$
x=x_{n,r}=\frac{n+r}{2a},\qquad h_m=\frac1{2am},\qquad M(x)=b e^{i\rho x}.
$$

The new node is $x_{n,r+1/m}$. If $r+1/m\ge1$, subtract one from the shift and add one to the integer cell. Lean allows all real shifts, so the formula applies through cell boundaries. The spatial window restricts the integration variable in the coefficient. The exponential mode itself is defined on the whole real line. If measurements must remain in a physical window, use the identity only for available sample pairs.

### What translation changes

Define the forward measurement and its local normalization by

$$
T_x(h)=\Im\left(e^{-ih/2}M(x+h)\overline{M(x)}\right),\qquad
L_m(x)=\frac{mT_x(h_m)}{|M(x)|^2}.
$$

From $M(x+h)=M(x)e^{i\rho h}$ and $|M(x)|^2=|b|^2e^{-2tx}$, Lean proves the unnormalized limit at fixed $x$,

$$
\lim_{m\to\infty}mT_x(h_m)
=|b|^2e^{-2tx}\frac{\sigma-1/2}{2a}.
$$

The local division accounts for the strength of the mode at the starting point. It adds no new spatial taper. In fact the entire centered complex ratio is independent of the starting point,

$$
e^{-ih/2}\frac{M(x+h)}{M(x)}=e^{i(\rho-1/2)h}.
$$

It follows that

$$
L_m(x)=m e^{-th_m}\sin((\sigma-1/2)h_m),\qquad
\boxed{\lim_{m\to\infty}L_m(x)=\frac{\sigma-1/2}{2a}.}
$$

Height still affects the finite-step result. It drops out of the limit. The equality across offsets at each step also proves the normalized limit for arbitrary sequences $n_m,r_m$ without interchanging a limit and an integral. Only the normalized assertion extends to moving bases in this form.

### Which compatibility condition is sufficient?

In [Lean](ZetaLean.lean), `offsetsAgree` requires equality between any two cells and shifts at every positive subdivision. The following distinctions hold for a single mode.

| Condition | Consequence |
|---|---|
| All offsets give the same normalized value | Automatic for every $\rho$ |
| Successive subdivision and reciprocal phase products hold | Automatic for every $\rho$ |
| Average over $0\le r<1$ at a fixed subdivision | Exactly the value at any one offset |
| Average tends to zero, or every offset tends to zero | Equivalent to $\sigma=1/2$ |
| Sum at $x$ and $1-x$ using the same positive step | Tends to $(\sigma-1/2)/a$ |

The distinction between direction and starting point matters. The mirror base $1-x$ has cell and shift $(-n,2a-r)$ before folding into the standard offset range. Keeping a positive step gives two equal measurements. Reflecting the entire interval reverses its orientation. In that case the first-order terms for steps $h$ and $-h$ cancel for any $\rho$, as follows by expanding the sine formula. This cancellation cannot establish zero slope of a single forward measurement.

### Explicit test of the implication

`all_offsets_probe` takes $w=1/4+i$ and any $b\ne0$. Simultaneous agreement, the reciprocal laws and the two-stage composition all hold. The common normalized limit is $-1/(8a)\ne0$. This is a test of the stated phase identities, with no claim that $w$ is a zeta zero. It leaves open whether additional arithmetic information from the full explicit formula forces a zero average for each individual mode.

`observed_offset_limit` applies the identity to the punctured observation at an actual xi zero under (5.6), a continuous window input and a nonzero Fourier value. It does not assume RH. It does not extract an individual mode from a sum. The latter operation is important because the local power of a sum includes cross terms.

The [numerical check](check_independent.py) evaluates translated complex samples directly at three scales, negative and positive cells, shifts near the cell boundary, reflected bases and a moving cell. At $a=\pi/2$, the two algebraic probes $1/4+i$ and $3/4+i$ give limits $-1/(4\pi)$ and $1/(4\pi)$. The supplied first numerical critical-line zero gives zero to numerical precision.

The main verified statements are `translated_phase_limit`, `translated_transfer`, `local_phase_exact`, `local_phase_moving_limit`, `local_phase_limit`, `offset_average_lock`, `mirrored_phase_limit` and `every_offset_lock`.
