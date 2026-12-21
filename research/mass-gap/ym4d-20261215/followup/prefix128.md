# PC128. Prefix covariances under a paid selection

21 December 2026. Working proof on the comparison circle of [OP127](outside127.md) and [WT126](cycle126.md). No independent review, formal verification, framework premise or empirical input.

## 1. A test under either law

Use pure isotropic four-dimensional Wilson SU(2), probability Haar, action $\beta\sum_p(1-\operatorname{ReTr}U_p/2)$, actual Perron-normalized transfer $R$ with both spatial half-weights and all temporal transports. At the dyadic MP112 coupling on side $s=m^{12}$, $S=s/m$, period $p\sim Cm\log S$ even, keep a separate flat center average in each gap. Set $g_p=\log\operatorname{Tr}P_0R^p$. Let $F$ be the law of two noisy binary strings $X,Y$ from the actual adjoint walls, with the cell resolution, code redundancy and $1/16$ flips of OP127. One can also use the retained walls of OP127 (3) with its geometry, or full rows.

Fix the two orders. At each pair of prefixes define
$$
 C_{ij}=\operatorname{Cov}_F(Y_i,X_j\mid Y_{<i},X_{<j}),\qquad
 W=\sum_{ij}C_{ij}^2,\quad v=15/256,\quad \eta=v^{3/2}/8 .
$$
These use **the Wilson posterior**, including the independent pin channels and marginalized time links, for every pair of prefixes even when generated differently. Write $D=F_X\otimes F_Y$, $A=\{\|(|C_{ij}|)\|_{\rm op}\le\eta\}$, using the Euclidean operator norm of the entrywise absolute matrix. For either $Q=F$ or $Q=D$ put
$$
          W_*=-\log E_Q[1_A e^{-W}].
$$
For each fixed $\epsilon,a>0$ take sufficient padding and coding accuracy in the cited inputs. Then
$$
       \boxed{ g_p\le (1+\epsilon)\frac{64}{v^3} W_*+O(m^{-a}).}    \tag{1}
$$
Thus it suffices to have $\|(|C_{ij}|)\|\le\eta$, $W\le w$ on a set of probability at least $e^{-u}$ with $w+u=o(s)$ under either law. In [OP126 §1](outside126.md) the analogous rare bound without the operator constraint pays a product of the costs. Neither criterion dominates the other. The new test allows many weak channels if their joint operator norm remains small. Also $1-e^{-W_*}\le\eta^{-2}E_Q\min(W,1)$ since $W\ge\|(|C_{ij}|)\|^2$. A sufficiently fast polynomial bound on the latter would therefore see isolated neutral levels as in [DC128 §3](decoy128.md).

## 2. Keep the drift after selection

For any law $T$ supported on $A$ let $U=D_{\rm KL}(T\Vert D)$ and $V=D_{\rm KL}(T\Vert F)$. At the two prefixes let $x_{ij}$ and $y_{ij}$ be the conditional means under $F$, and $x^T_{ij},y^T_{ij}$ those under $T$. Write $x_j^0,y_i^0$ for the predictions under $D$. Use $d^X_{ij}=x_{ij}-x_j^0$, $d^Y_{ij}=y_{ij}-y_i^0$. Include a terminal prefix of the other string when taking maxima. For fixed $j$, $x^T_{ij}-x_j^0$ is a martingale in $i$ under $T$, with $X_{<j}$ given throughout. By the $L^2$ maximal inequality, Pinsker and the chain rule revealing $Y$ first,
$$
          E_T\sum_j\max_i|x^T_{ij}-x_j^0|^2\le 2U.                 \tag{2}
$$
The transposed estimate is identical. The maximal inequality used here follows by stopping $|M|$ at a first crossing of $a$, giving $a\Pr(M^*\ge a)\le E[|M_{\rm end}|1_{M^*\ge a}]$, then integrating in $a$ and using Cauchy.

By binary regression,
$$
 d^Y_{i,j+1}-d^Y_{ij}
 =\frac{C_{ij}}{x_{ij}(1-x_{ij})}
       \{(X_j-x^T_{ij})+(x^T_{ij}-x_j^0)-d^X_{ij}\}.
$$
Each denominator is at least $v$ by independent flips. For each $i$ the first bracketed term with its coefficient gives martingale differences under $T$. Summing the expected squares of the maximal partial sums over $i$ gives at most $v^{-2}E_T W$ by orthogonality, conditional variance at most $1/4$ and the same maximal inequality. For the other terms, bound partial sums in absolute value by the matrix $(|C_{ij}|)/v$ applied to the vectors of maxima over $i$. Use its norm **on the selected path**, then (2). If $M$ is the larger of $(E_T\sum_i\max_j |d^Y_{ij}|^2)^{1/2}$ and its transpose, $\rho=\eta/v$, this gives
$$
 M\le v^{-1}\sqrt{E_T W}+\rho(\sqrt{2U}+M),\qquad
 M^2\le 8v^{-2}E_TW+16\rho^2 U .
$$
No two-parameter martingale identity under $F$ was used.

Reveal all of $X$, then $Y$. The common $X$ divergence enters $U,V$ once. For each subsequent bit use $\operatorname{kl}(a\Vert b)\le(a-b)^2/v$ for either reference forecast, and $\operatorname{kl}(a\Vert b)\ge2(a-b)^2$. Splitting through the other forecast yields
$$
 U\le V/v+2M^2/v,\qquad V\le U/v+2M^2/v.
$$
Since $32\rho^2/v=1/2$, either divergence is bounded by $2/v$ times the other plus $32 E_T W/v^3$. With $T$ proportional to $1_A e^{-W}Q$, its divergence from $Q$ plus $E_T W$ is $W_*$. Thus
$$
       -2\log\operatorname{Aff}(F,D)\le U+V\le32 W_*/v^3 .
$$
The first inequality is nonnegativity of divergence to the normalized geometric mean. The zero-normalizer case is vacuous. The square-root kernel tested on the marginal roots has this affinity, so $Q_2(F)\ge\operatorname{Aff}(F,D)^4$. Use OP127's multiplicative coding estimate, then its (3) if interiors were omitted, then WT126 (1), allocating the fixed $\epsilon$ among comparisons. This proves (1).

**Charge a difficult initial portion separately.** Any fixed deterministic tree that reveals prefixes of either string has rectangular leaves $z$ of mass $p_z$. In each leaf compute $W_{*,z}$ on the remaining strings for the conditional law, optionally reordering the suffixes. Keep the quadruples with all four edges in one leaf in the cycle integral. These contributions are disjoint and each scales by $p_z^2$. Thus
$$
                Q_2(F)\ge\sum_z p_z^2 e^{-64 W_{*,z}/v^3}.
$$
One leaf of log cost $o(s)$ suffices if its suffix passes. Throwing away all earlier costs on a chosen leaf would be invalid. A prescribed leaf needs $1/p_z$ exact independent pair draws on average by rejection. The test assumes conditional probabilities, with no fast sampling claim.

## 3. A strict failure of necessity

For $N=2^n$ let $\Pi$ be uniform redraw and $R=\Pi+r(I-\Pi)$ on $n$-bit letters, with $(N-1)r^p=n^{-1/4}$. Then $Z_p=1+n^{-1/4}$ and the complete antipodal pair is a mixture of independent uniform strings and a common uniform string of weight $t=1-(1-r^{p/2})^2/Z_p\sim n^{-1/4}$. This follows by squaring the half-period kernel entrywise. Apply independent $1/16$ flips per bit. Read sites forward on one side and backward on the other. At each matched site, the two prior lists cover disjoint sites. Their laws coincide under the mixture components, so $C_{ij}=t(7/8)^2/4$ at every matched position on every path. This remains true at the first bit of each site if independent noisy repetitions per site are read together. Hence $W\ge n t^2(7/8)^4/16\to\infty$ although $g_p\to0$. Conversely an isolated nearly frozen binary factor already has first covariance near $(7/8)^2/4$ and passes the weaker sublinear heat price. Neither comparison is a Wilson realization.

**Decision.** Test (1) on the actual remaining cyclic components after removing the interiors, paying for a rectangular leaf first if necessary. A large covariance sum for a single order cannot disprove a gap. Inspecting the simultaneous conditioning step was motivated by Maciej Rzeszut, [Some remarks on Davis inequality for biparameter filtrations](https://arxiv.org/pdf/2509.23351#page=4), Definition 3.1, Lemma 3.2 and (3.5), which use conditional weights and a two-parameter maximal bound. The proof here works along one coordinate at a time and charges drift. No commuting-filtration hypothesis is assigned to Wilson prefixes. [Finite checks](prefix128.py) only test the algebra and controls. The covariance upper in the moving Wilson law remains open.
