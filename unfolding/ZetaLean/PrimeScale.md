# Three scales of the single translated difference

[Lean proof](PrimeScale.lean) · [Numerical comparison](check_prime_scale.py) · [Single-function test](PrimeSingle.md)

## Exact composition for the full prime sum

Write $V_s(t)=p_sP_s(t)-P_s(t+s)$ with $p_s=e^{s/2}$, and keep the integration window $I$ fixed across scales. The dyadic triangular refinement and $p_{2s}=p_s^2$ give **v_double**,

$$
4V_{2s}(t)=p_sV_s(t-s)+(2p_s+1)V_s(t)
+(p_s+2)V_s(t+s)+V_s(t+2s).
$$

The coefficients on the right sum to $4(p_s+1)$. Define $L_s$ to average the four translates with weights

$$
\frac{(p_s,2p_s+1,p_s+2,1)}{4(p_s+1)}.
$$

An additional scale normalization $W_s=V_s/(p_s-1)$ absorbs the factor $p_s+1$ because $p_{2s}-1=(p_s-1)(p_s+1)$. This $W_s$ denotes the normalized difference only in this note. It is separate from the triangular spectral multiplier. The original single-function test still concerns $V_s$.

**normV_double** and **normV_quarter** give
$W_{2s}=L_sW_s$ and $W_d=L_{d/2}L_{d/4}W_{d/4}$.
For the raw functions the two-step factor is $(p_{d/2}+1)(p_{d/4}+1)$. These formulas include every prime via the existing prime refinement theorem.

## Direction of the mean-square comparison

Define $M_s(u)=|I|^{-1}\int_I|W_s(t+u)|^2\,dt$. For any $d>0$ and every translation $u$, **three_scale_chain** proves

$$
M_d(u)\le (L_{d/2}M_{d/2})(u)
\le (L_{d/2}L_{d/4}M_{d/4})(u).
$$

Starting with the finest weighted average on the right, the bound decreases under coarsening. The translations matter. This is neither a same-cell comparison nor a decrease as the width is halved. In raw units the one-step upper bound is $(1+p_s)^2$ times the corresponding weighted mean of the fine energies.

The proof uses the exact identity **window_mix**. For two translated signals $X,Y$ and weight $a\in[0,1]$, the difference between the weighted mean of the squared norms and the squared norm of the weighted mean is $a(1-a)$ times the mean square of $X-Y$. The four weights arise by two midpoint averages followed by a mix with $a=p_s/(1+p_s)$. Constants survive all averages (**liftV_constant**), so the averaging operator alone gives no universal strict contraction.

## A counterexample with all primes included

**prime_scale_counterexample** uses $h=\log(2)/128$, $d=16h$ and $I=[128h,129h]$. This fixed comparison window is narrower than the original $2d$ cell. For $s=d,d/2,d/4$ and $t\in I$, $t+2s<\log3$. The complete prime sum therefore has only the prime 2 in range. This is a consequence of support, without thinning the input. Its shifted tent vanishes and **isolated_value** gives

$$
|V_s(t)|=\frac{\log 2}{\sqrt 2}\,e^{s/2}\frac{s-(t-\log 2)}{s^2}.
$$

For $4h\le s\le8h$, $p_s<3/2$ and $0\le t-\log2\le h$. These imply $|V_{2s}(t)|<|V_s(t)|$ throughout $I$. Lean integrates the strict inequality at both steps. The raw mean squares increase from approximately 32.76 to 117.65 to 403.31. This refutes universal decrease on fixed translated windows. It does not decide an eventual statement for a fixed $d$ as the cell index tends to infinity.

## Original lattice cells

The Python test fixes $h=2d=1/\pi$ and compares each $I_n=[nh,(n+1)h]$ at all three scales. It sieves the primes through the maximum required endpoint, integrates squared affine pieces between all translated knots and checks the weighted chain separately. The maximum right support in the two-step comparison is $(n+1)h+6(d/4)+2(d/4)=(n+2)h$.

| Cell | Raw mean square at $d$ | At $d/2$ | At $d/4$ |
|---|---:|---:|---:|
| 7 | 5.664582 | 26.867464 | 62.029051 |
| 16 | 3.480450 | 30.717288 | 86.099575 |
| 28 | 9.216301 | 13.535250 | 28.633489 |
| 44 | 3.438365 | 12.580722 | 40.063118 |

The weighted inequalities passed on all 45 cells. Raw energy increased twice in 39 cells. These are floating-point checks. The weighted chain does not give the eventual bound against $8A_n$ because it still needs an estimate of the fine-scale energy or a quantitative lower bound on the discarded squared differences.
