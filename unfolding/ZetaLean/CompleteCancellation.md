# Can the other contributions cancel the odd endpoint term?

This calculation uses the [JMR manuscript](C:/Zeta_Functional_Theta/FinalVersion-JMR-V18N2.pdf), equations (4.7)–(4.9), Lemma 20, Theorems 5, 6, 13 and 14, and §14.5. It uses the calibrated frequency from [the integral calculation](IntegralLink.md). The [endpoint calculation](EndpointResidues.md) only concerns local residues. Its real normalization assumes a nonzero common weight and rescaling the exponential argument to $ax$. None of the results below establishes that the full contour admits this expansion.

## 1. The exact quantity that must cancel

For an offset $u$ let $P_f(u)=[f(1/2+u)-f(1/2-u)]/2$. Before the midpoint projection the normalized real endpoint mode is $F(x)=\cos(ax)$. Its odd part is $-\sin(a/2)\sin(au)$. For any real remainder $M$ in the same normalization, with all other contributions $G=M-F$,

$$
P_M(u)=0\iff P_G(u)=\sin(a/2)\sin(au).
$$

This equality holds independently of any zeta hypothesis. It is the test in **complete_cancel_iff**. For an unnormalized mode of amplitude C the right side must be multiplied by C.

## 2. What the cycles actually test

Take the real Theorem 5 expansion with $p=1,q=0$ after that normalization,

$$
M(x)=d+\cos(ax)+\sum_{m\ge1}\alpha_m\cos(2max)+R(x).
$$

The proof assumes a convergent series at each x. At $u=nk\pi/(2a)$ each pair of higher cosine terms has a phase difference $2mnk\pi$. Consequently **cycle_tail_iff** gives

$$
P_M(u)=0\iff P_R(u)=\sin(a/2)\sin(nk\pi/2).
$$

| nk modulo 4 | Required odd part of the tail |
|---|---|
| 0 | 0 |
| 1 | $+\sin(a/2)$ |
| 2 | 0 |
| 3 | $-\sin(a/2)$ |

Thus a tail symmetric about the midpoint cannot repair the first odd half-turn. Lemma 20 instead states reflection about zero. That is compatible with a nonzero odd part about the midpoint but does not give its magnitude.

Under the **additional** hypothesis $P_M(u)=B\sin(2au)$ for all real offsets, the left side vanishes at all these nodes. Lean proves the table then follows, including the nonzero first half-turn. Theorem 13 gives a sine after assuming a single harmonic and choosing a frequency. The identification of that mode with the actual remainder is open.

## 3. Why the scaled grid cannot decide cancellation everywhere

For $0<a<\pi$, set

$$
M(x)=\cos(2ax),\qquad R(x)=\cos(2ax)-\cos(ax).
$$

This satisfies the displayed expansion with zero constant and zero series, and the tail is smooth and even about zero. Its centered projection is $-\sin(a)\sin(2au)$. It vanishes on every scaled node, whereas at $u=1/4$ it is $-\sin(a)\sin(a/2)\ne0$. This example checks which conditions suffice. It is not asserted to be a zeta contour tail or to satisfy H3.

For a single mode, one independent sample on the original grid resolves this ambiguity. At $u=1/(2a)$ the odd part is $B\sin(1)$. Its vanishing is equivalent to $B=0$, hence to cancellation everywhere. See **original_grid_test**. If the model is only known inside the unit window, this original sample may lie outside it.

## 4. Combining the same remainder with H3

Assume $0<a\le\pi/2$, the expansion in §2, and $R(-x)=R(x)$. It follows that $M(-x)=M(x)$. Now explicitly assume the global single-frequency model in the centered variable,

$$
M(1/2+u)=2aA\cos(2au)+B\sin(2au).
$$

The even amplitude is written $2aA$ for convenience. Theorem 14 H3 at $s=1$ gives $(A-B)\sin a=0$, so $A=B$. Evenness about zero gives $M(-1/2)=M(1/2)$. In the centered coordinate these samples are $u=-1,0$. Substituting yields

$$
2B\sin a\,(2a\sin a+\cos a)=0.
$$

Both factors following B are positive on this range. Thus $A=B=0$ and the entire modeled remainder is zero. This is a conditional cancellation theorem with a strong limitation. It rules out using all those assumptions together to explain a **nonzero** remainder. In particular, a nonzero even midpoint value would contradict them. At $a=\pi/2$ the abstract shape calculation still holds, but the actual endpoint weight is zero so endpoint normalization is unavailable there.

The proof uses a global harmonic model. If the paper's normalized height and its horizontal coordinate are different variables, or if the harmonic model holds only inside the window, the substitution at $u=-1$ requires a new justification.

## 5. Test involving the nontrivial zeros

For a real projection of the explicit formula $A=Z+M$ with $A(1-x)=A(x)$, the odd projections satisfy $P_M=-P_Z$. Lean proves **zero_sum_test**. Thus cancellation of the complete remainder at an offset is equivalent to cancellation of the zero sum there. Assuming the latter from RH as in the forward implication of §14.5 would not establish the converse.

These are conditional statements about a real model. The missing analytic work is still a justified expansion of the contour, followed by a derivation of the tail or zero-sum identity without assuming the desired symmetry. See [the contour analysis](Theorem5Cycles.md) and [Lean source](ZetaLean.lean).
