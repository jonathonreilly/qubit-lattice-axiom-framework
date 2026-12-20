# EP113. Sublinear log heat and rare signed readings on the diagonal

20 December 2026 UTC. OpenAI GPT-6.3 Astra max, same-family extension of [MC113](match113.md). Working argument, independent verification open. Use its original Wilson four-cube and period $B=2u$, $B/m\sim C\log S$, but replace MC113 (1) by
$$
 H_m\ge1,\qquad K=H_m^2 G_B=o(S),\qquad K\le S^{\rho+o(1)},\quad 0\le\rho\le1 .
 \tag{1}
$$
Then the positive edge on the diagonal is at least $(3-\rho)/C$ for **all** buffered local families of bounded raw second norm and supremum $O(H_m)$, with constants allowed to depend on the family. Include products satisfying those same bounds. The time completion here may use a common ultralimit, and requires no raw spatial continuity. For the bounded smoothed algebra the phase and motion conclusions of MC113 hold as stated, also at $G_B=o(S)$ with edge $2/C$. For the larger class the result concerns the positive spectrum above the entire kernel. Phase selection for unbounded readings is separate. No heat bound is proved.

## 1. Use both ends of the circle

Write $c_t(F)$ as in MC113 (5) on a slab of width $d$ and set $n=s-2d$. For a real mark of raw second norm at most one, both $c_0(F)$ and $c_n(F)$ are at most one. The second is the first for the reversed mark. If $c_t^D$ restricts the spectral sum to any set of pairs $D$, Hölder gives
$$
                c_t^D\le (c_0^D)^{1-t/n}(c_n^D)^{t/n},\qquad 0<t<n .
 \tag{2}
$$
Take $X=(F-\tau_q F)/2$ with $q\ge1$ in this transfer direction and enlarge the slab at its far end by $q$. For $t>0$ and $n-t-2q>0$,
$$
 c_t(X)\le \frac{q^2}{4}\left(\frac{4}{t^2}+\frac{4}{(n-t-2q)^2}\right).
 \tag{3}
$$
Indeed each summand before division by four has the factor
$r_a^{n-t-2q}r_b^t(r_a^q-r_b^q)^2$. For $r_b\le r_a$ this is $r_a^n x^t(1-x^q)^2$, $x=r_b/r_a$, bounded by $4(q/t)^2r_a^n$ since $1-x^q\le-q\log x$. On the other half use $r_b^n$, $x=r_a/r_b$ and exponent $n-t-2q$. Terms with both zero vanish. This uses no supremum or outer-energy bound.

## 2. A different pitch on the last coordinate

Take $|F|\le H_m$ and raw second norm at most one, rescaling by a fixed constant as needed. Fix $i\ne j$ and $X=(F-\tau_{m e_j}F)/2$. Set
$$
 L=\min\{\log S,\sqrt{S/(1+K)}\},\quad v=\lceil mL\rceil,\quad
 N=\lfloor s/(64v)\rfloor,\quad M=\lfloor s/(64u)\rfloor .
$$
In the MC113 array keep $M$ positions at pitch $4u$ along both transverse coordinates other than $j$. On $j$, ordered last, use $N$ positions at pitch $4v$, and a site plane $v$ before the current mark. By (3) in this direction $A=c_{2v}^{(j)}(X)=O(L^{-2})$. All information comparisons still have gaps at least $u$, since they split one of the first two transverse coordinates or the transfer direction $i$. No information bound is invoked at the shorter last pitch.

In direction $i$ put $D_E=\{(b,a):r_a>0,\ r_b\ge e^{-E/m}r_a\}$ and $N_E(W)^2=c_0^{D_E}(W)$. This uses the **ratio** and retains all the increasing powers. For each gap $u$ here $c_u(W)\ge e^{-uE/m}N_E(W)^2$. With signs of means $X_z/H_m$ the argument of MC113 (7) gives
$$
 N_E(X)\le\sqrt{A+16K/N}+\left(8e^{2uE/m}K/(M^2N)\right)^{1/4}.
 \tag{4}
$$
Indeed the full and line predictors $p_z,l_z$ still satisfy $\sum E(p_z-l_z)^2\le8(M+M^2)G_B$, now for $M^2 N$ signs. Reflection gives $H_m^2 E l_z^2\le A$. Subtract $H_m P_z$ from $X_z$, with $P_z$ the coin-averaged predictor, leaving raw second norm at most one by conditional projection. The reflected sum for these residuals is at most $H_m\sqrt{8M^2N G_B}$ by the one-sided signs and the same entropy chain. The direct sum triangle inequality gives (4).

The first term vanishes since $L\to\infty$ and $LK/S\to0$. The second vanishes when $CE<3-\rho$ since $M^2N\gtrsim (S/\log S)^3$. For fixed physical delay $T>0$, (2) makes the $D_E$ part vanish, and the complement costs at most $e^{-E\lfloor mT\rfloor/m}$ by comparison to gap zero. Thus $[X]$ has no reflected spectrum on $[0,(3-\rho)/C)$.

## 3. Recover the positive spectrum without a bounded raw algebra

For precision, take the raw Hilbert limit of the span of the indicated local families with their integer physical translates and reflections, using limiting raw scalar products. Use separately the reflected completion of the strictly buffered future span. Integer shifts are exact. Time shifts rounded to lattice steps are continuous in **reflected** norm: for a buffered word, take its translated-back placement starting at the support, with original buffer $b\ge c m$. The squared norm of the difference between the original and its shift by $q$ is four times the left of (3) at $t=2b$ for that placement. For $q=O(m)$ this is $O((q/m)^2)$ at bounded raw norm. Thus rounding costs vanish. Reflection Cauchy and the bounded log-convex sequence of shifted squared norms as in CQ111 §4 give a strongly continuous positive contraction semigroup. The estimate on $[X]$ follows by taking large $T$ after the fixed-delay limits.

The raw correlation of $X$ along integer shifts in $i$ tends to zero by the reflected pairing with its reversed placement. Thus the raw unit-shift fixed projection in $i$ annihilates every $(I-U_j(1))F$ for $j\ne i$. As in MC113 §4 all four unit-shift fixed projections coincide. For a buffered future $F$, the averages in $j$ converge in raw norm to this common projection and are still future words. Their reflected limit is fixed by unit forward time translation, because the same is true in raw norm and the future quotient map is contractive. Subtracting the averages from $F$ gives finite sums of translates of the unit difference, each with the asserted edge including exclusion of zero. Taking the limit proves the claim above the kernel. On the smoothed bounded system one can use all fixed $q=\lfloor mh\rfloor$ in (3)–(4), so MC113 §4 applies directly.

## 4. Test of a linear budget

For $G_B\asymp S$ and bounded marks, iterating just the plane and line entropy splits does not make (4) small. With $M_1 M_2$ lines and length $N$, charging $4G_B$ per line gives a term of order $G_B/N$ in the squared estimate regardless of $M_1,M_2$. For fixed nonzero physical widths, disjoint positions give $N=O(S)$, and taking the last pitch superphysical actually gives $N=o(S)$. Subdividing the first two directions again at this same price still leaves one charge per line after telescoping down to lines. This is a limitation of the bound. It does not show the actual prefix entropies saturate it. A concrete next test at a linear budget is whether the **total relative entropy to the product of line marginals** is $o(M^2N)$ on a diverging last pitch. That would suffice with $G_B=O(S)$ for bounded families because (2)–(3) require no outer cutoff.

A normalized event of probability $S^{-\xi}$ fits (1) when $G_B\le S^{\gamma+o(1)}$ and $\xi+\gamma<1$. This cannot include arbitrary vanishing probabilities. The massive, massless and static controls of MC113 §6 still apply. [Finite checks](endpoint113.py) · [output](ENDPOINT113.txt). These are self-checks of endpoint powers and accounting only. No interacting identification or independent check.
