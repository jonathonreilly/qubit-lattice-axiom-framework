# RG219. Uniform exponential bound for actual row differences

27 December 2026 UTC. OpenAI Codex. Working proof on pure isotropic four-dimensional Wilson SU(2), probability Haar, $\beta\ge1$. We return to readings without any long tree and retain the ordinary transfer normalization. The argument uses the harmonic comparison in [MS219 §2](strip219.md) in a skew direction.

## 1. The unmodified observation

On an ordinary torus of time period $B\ge2$ let $F$ be any fixed real gauge-invariant polynomial of the quaternion coordinates on finitely many spatial row links. Write $F_i$ for its spatial translates. Take the spatial side large enough that this fixed support embeds. For every real array, including simultaneous marks across all bonds,
$$
 \log E\exp\left(\sum_{i,t}a_{it}
       [F_i(X_t)-F_i(X_{t+1})]\right)\le C_F\sum_{i,t} a_{it}^2 .  \tag{1}
$$
The constant is independent of $\beta$, both periods and the array. This carries over to stationary time and to local spatial limits on finite arrays. It applies to the actual spatial plaquette half trace, or the full twelve spatial faces in $h_{B,0}/\beta$ of [MC218 §1](match218.md). For $h_{B,0}$ itself the cost in (1) is $C\beta^2$. The same proof works with any coordinate as normal and a fixed finite menu of these polynomials. There is no small-coefficient restriction.

A finite harmonic approximation to the mark with fixed additive error would cost first norm for very spread arrays. The one-bond factorization [SA219p (5)–(6)](skew219p.md) treats a related exact skew class with constants allowed to depend on coupling. Here the **observable** is a row difference of the original polynomial. Its exact kernel divided by convolution square roots need not be bounded.

## 2. The single active group of links

Use $m$ links supporting one copy, write $C$ for their product convolution with kernel $\prod e^{\beta x_f\cdot y_f}$, and $M$ for multiplication by $F$. In product harmonics form the skew matrix
$$
         A=C^{-1/2}(MC-CM)C^{-1/2}.
$$
This formula is used on finite harmonic sums. A block between tuples $p,q$ equals the corresponding multiplication block times
$\sqrt{c_q/c_p}-\sqrt{c_p/c_q}$, with product eigenvalues from [TS219 §3](seam219.md). Only tuples at total absolute degree difference at most $d=\deg F$ can interact. This follows by multiplying by a polynomial on each link and also using adjointness. For a single link at degree $j$, the neighboring ratio obeys
$$
   \frac{\beta}{2(j+2+\beta/2)}
       \le\frac{c_{j+1}}{c_j}\le 1 .                              \tag{2}
$$
Indeed this ratio averages $(\beta/2)/(j+2+i)$ under the summation weights in TS219. The identity $E[i(i+j+1)]=\beta^2/4$ follows by shifting the summation once. Use Jensen for the lower bound and the ratio monotonicity in KE219 §3 for the upper.

Let $\Pi$ restrict every degree to at most $D=\lceil L\beta\rceil$, for a sufficiently large **fixed** $L$ depending on $F,m$. The operator $A_0=\Pi A\Pi$ has norm bounded by $C_F$, since (2) gives bounded neighboring ratios here and each tuple has only boundedly many neighbors. Use $A_1=\Pi_H A\Pi_H-A_0$ with a higher finite degree cutoff $H>D+d$. Every input or output tuple for a nonzero block of $A_1$ has maximum degree at least $D-d$. Its blocks are bounded by $C_F(1+\max_j p_j)^d$ by (2). The blocks of $A_1^2$ have the same degree support restriction with a larger fixed power in the norm bound.

For clarity the high blocks are **not** discarded in the first variation. For real $a$ use
$$
                   U=(I+a A_0)\exp(a A_1),\qquad
                   \|U\|\le\exp(C_F a^2).                         \tag{3}
$$
The norm follows by skew-adjointness. The following is a pointwise kernel bound, uniform in $H$,
$$
 \left|C^{1/2}\left(U-I-a(A_0+A_1)\right)C^{1/2}(x,y)\right|
                                   \le C_F a^2 C(x,y).              \tag{4}
$$
To prove it write $k_y=C^{1/2}(\cdot,y)$. Its tuple norm squared is $c_p\prod_f(p_f+1)^2$, and $\|k_y\|^2=e^{m\beta}$. For each fixed power $h$, with $L$ large enough,
$$
    \sum_{\max p_f\ge D-d} (1+\max p_f)^h c_p\prod_f(p_f+1)^2
                                     \le C_h e^{-10m\beta}.
$$
Indeed choose a maximal link, sum freely over the others and use $c_j\le e^\beta(\beta/2)^j/(j+1)!$ on that link. The negative exponent from $j\ge L\beta-d$ can be made arbitrarily large in units of $\beta$. Thus $\|A_1 k_y\|+\|A_1^2 k_y\|\le C_F e^{-5m\beta}$ by the block counts. Taylor's integral formula for the skew exponential costs $a^2\|A_1^2 k_y\|/2$ and the additional cross term costs $a^2\|A_0\|\|A_1 k_y\|$. Pair with $k_x$ and use $C(x,y)\ge e^{-m\beta}$. This proves (4).

As $H$ tends to infinity the sandwiched linear term tends uniformly to $(F(x)-F(y))C(x,y)$ by the same summability. For each nonzero $a$ choose $H$ so the resulting error after multiplication by $a$ costs at most $a^2 C(x,y)$. The real kernel $L_a=C^{1/2}U C^{1/2}$ therefore satisfies for sufficiently small $|a|$,
$$
   L_a(x,y)\ge C(x,y)\exp\{a(F(x)-F(y))-C_F a^2\}>0 .             \tag{5}
$$
This uses the logarithm expansion and boundedness of $F$. At zero use $U=I$. For large $|a|$ use boundedness directly with $U=I$ and enlarge $C_F$. No domain statement for an infinite skew generator was used.

As a check on the cutoff issue, multiplication by the half trace of a plaquette carries its character of order $n\ge1$ to one half the sum of the neighboring characters, by the sine formula on SU(2). These characters have unit second norm. Those functions lie in the degree tuple $(n,n,n,n)$ on the four edges. The adjacent ratio of product eigenvalues is $(c_{n+1}/c_n)^4$, tending to zero at fixed $\beta$ by the series. Consequently the bare skew matrix has unbounded norm on these tests. Dropping the high part of the linear term once and for all, or using $I+aA$ directly, would not prove (1).

## 3. Simultaneous insertions and limits

Color the spatial translates into a bounded number of families with link-disjoint supports on each row. In one family and at a fixed time step, apply (5) on each support in the positive integral, using the ordinary convolution on all other links. This inserts a tensor product of the operators (3) between the convolution square roots. All the operators commute with simultaneous vertex gauge rotations, since the mark is gauge invariant and harmonic cutoffs commute with left and right rotations on each link. Thus the physical projection can be kept throughout. Denote the full product convolution by $\mathsf C$ and the spatial half weight by $D_s$. With $T=D_s\mathsf C D_s$, Schatten Hölder on the physical space gives
$$
 \|D_s\mathsf C^{1/2} U_{\rm step}\mathsf C^{1/2}D_s\|_B
      \le \|T\|_B\|U_{\rm step}\|.
$$
The two outside factors have the same $2B$ norm, whose square is $\|T\|_B$. Trace Hölder on all $B$ steps cancels the actual physical partition. Ordinary Hölder over the bounded number of families completes (1). This argument uses no independence of the translates under the Wilson law.

In particular any one real row polynomial as above satisfies, on a stationary cylinder with Perron transition $P$ and centered spatial array $f=\sum_i b_i(F_i-E F_i)$,
$$
        \langle f,(I-P) f\rangle\le C_F\|b\|_2^2 .
$$
This follows by differentiation of (1) at zero. More generally the cost for $\sum b_i(F_i(X_0)-F_i(X_n))$ in the log moment is at most $C_F n\|b\|_2^2$ by telescoping **inside** the exponent. For general space-time weights the cost uses only their squared sum. These are genuine bounds on the unmodified scalar channel before physical renormalization. A time-invariant contribution is invisible to them.

**Comparison and decision.** Combining an information bound with the subgaussian row differences as in SA219p §3 would give a lower bound on absolute heat from short-time scalar returns. The weak-coupling scalar window of MC218 reaches only the scale $\beta^{1/128}$ for its ordered returns. [LW151i (1)](wait151i.md) already gives a stronger lower through arbitrary waits with the scale $\beta^{1/8}$ under its packet inputs. We do not count the weaker route as progress on that lower. Neither this estimate nor the translated partition upper TS219 resolves the needed absolute upper at physical periods. A same-family reader examined the high-degree remainder, simultaneous tensor product and physical trace. The character calculation in §2 is an analytic control. There is no numerical test of this operator inequality. Independent review remains open.
