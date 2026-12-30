# KS292. Two short Wilson slabs for every duration

30 December 2026 UTC. Working argument against [FT291](finite291.md) and [H19](heat19.md). [Finite diagnostics](slabs292.py). Same-lineage work. No empirical assumptions.

## 1. Estimate

Use FT291's actual gauge-invariant row space and transfer, with the constants restored in the face action. Thus for $s\ge4$, $V=s^3$, $n=3V$, $\beta\ge1$, probability Haar and $S(X)=\frac\beta2\sum_{p\ {\rm spatial}}|1-X_p|^2$,
$$
 T(X,Y)=e^{-S(X)/2-S(Y)/2}\int e^{-\beta|X-gY|^2/2}\,dg,\qquad
 R=T/\|T\|.
$$
Here the squared distance sums over spatial links, and $g$ acts at all vertices. Write $\Omega$ for the positive unit vacuum, $N=n+\log\beta$ and $J=\max(2,\lceil\beta\rceil)$.

There is an explicit list of invariant functions $q_a$, of length at most $e^{CN}$ for an absolute $C$, using no spectral data. Use just two open slab matrices
$$
 B_{ab}=\langle q_a,T^{2J}q_b\rangle,\qquad
 D_{ab}=\langle q_a,T^{2J+1}q_b\rangle.                             \tag{1}
$$
On the support of $B$ take $B^{-1/2}DB^{-1/2}$ and divide by its own top. Equivalently in the original space, with $\Pi$ the orthogonal projector onto $\operatorname{span}\{T^J q_a\}$, set $\widehat R=\Pi T\Pi/\|\Pi T\Pi\|$, zero on the complement. Indeed the synthesis map with columns $T^Jq_a$ has Gram $B$. For every integer $k\ge1$ and every nonzero $u\perp\Omega$,
$$
 \boxed{
 \left|\frac{\|u\|^2-\|\widehat R^k u\|^2}{\|u\|^2-\|R^k u\|^2}-1\right|
 \le e^{-N},\qquad
 |\operatorname{Tr}\widehat R^k-\operatorname{Tr}R^k|\le e^{-N}.}     \tag{2}
$$
The ordered excited losses $1-\rho_i^k$ also agree relatively to $e^{-N}$, padding by zeros of the transfer. The centering and input in (2) are the true ones, including an arbitrarily rare normalized survivor after any wait. In matrix coordinates a specified input also requires its overlaps with the slab columns. There is no guarantee on the conditioning of the Gram matrix or the cost of the exact integrals.

On [UV235 §1](outside235.md), $\beta/\log m\to11/(3\pi^2)$, $M/m\to A_0>0$ and $s\ge2M$, the size bound is $C_1^{s^3}$ uniformly for large $m$. Both slab widths are $O(\log m)$. In particular there is no growing power of $\beta$ **per link**. H19's neutral finite-horizon matrix had the factor $\beta^{3/2}$ per non-tree link. FT291's global polynomial method gives finer errors, with a factor $\beta^3$ per link. Here the matrix can be signed and the entries require interacting slab integrals.

## 2. Cells at the crossing scale

For every sufficiently large integer $t$, construct an orthogonal projector $Q_t$ with
$$
 \operatorname{rank}Q_t\le r_t=\lceil e^{tN/16}\rceil,\qquad
 \|(I-Q_t)R\|\le e^{-tN}.                                            \tag{3}
$$
Use a fixed sufficiently large $t=A\ge100$ for (1), taking the spanning list below. The estimates on the list itself obey the same rank budget. Other $t$ will control the trace.

A chord ball of radius $h\le1$ in the unit three-sphere has Haar mass between $c h^3$ and $C h^3$ by the sine-squared angle formula. Thus $\int e^{-b|1-X|^2}\,dX\le C b^{-3/2}$ for every $b>0$ by integration in angle. We have
$$
 \|T\|\ge(c\beta^{-3/2})^n.
$$
Indeed first omit the gauge integral and use as trial the indicator that every link is within $\beta^{-1/2}$ of one. All action costs on the two rows are then $O(n)$. The ungauged kernel is continuous and strictly positive, commutes with vertex rotations and is positive semidefinite by the exponential dot product expansion. Its simple positive top eigenfunction is invariant, by positivity and uniqueness as in FT291 §2. Hence its norm survives gauge projection.

Fix a tree with a root. Tree gauge identifies row functions with functions on $d=2V+1$ independent Haar links invariant under simultaneous conjugation. Conditional on the raw tree links the change on every other link is multiplication by fixed group elements on either side. In tree gauge the displayed formula for $T$ still holds between representatives, since the kernel is invariant on each side separately. Its purely temporal factor with $\beta/2$ replaced by any fixed $b\beta$, $b>0$, has row and column integrals bounded by $(C_b\beta^{-3/2})^n$. To integrate, restore the removed tree variables by gauge invariance, then integrate all raw links independently at fixed $g$.

Partition each **raw non-tree link in tree gauge** by nearest points of a maximal $\beta^{-1/2}/2$-separated net, with ties settled by list order. Each product cell has mass at least $(c\beta^{-3/2})^d$ and chord diameter per coordinate at most $\beta^{-1/2}$. Keep cells whose center $X_0$ has $S(X_0)\le 32tN$. An omitted point has $S(X)\ge 8tN$ and the union of kept cells has $S(X)\le 80tN$. Indeed the norm of the change in the scaled face list defining $\sqrt{S}$ is at most $\sqrt{8n}$ by four chord changes per face.

Only for the **volume** of this enlarged set use [H17, triangular coordinates](heat17.md#a-triangular-set-of-haar-coordinates) in dimension three. The selected $d-3=2V-2$ plaquettes are independent Haar before weighting. Recall the construction. Use a base tree in the zero layer, non-wrapping axial links into each subsequent layer, and recurse within the base. Given the base, each new transverse link is recovered from its preceding mixed face. One axial wrap at the origin is free, and mixed wrapping faces over the base tree recover every other axial wrap in tree order. Each change is a Haar isometry at fixed preceding coordinates. This leaves three winding seeds. Any tree gives the same volume of an action sublevel by gauge invariance. No sensitivity bound for the inverse face map is used.

Set $w=tN/n$. Integrate $e^{-S/w}$ and discard all unselected faces to bound the mass of the union by
$$
 e^{80n}(C(w/\beta)^{3/2})^{d-3}.
$$
Dividing by the lower cell mass gives at most $\beta^{9/2}(Cw)^{Cn}$ cells. The winding price is paid just once.

For each kept cell write $u=\sqrt\beta(X-X_0)$, $v=\sqrt\beta(gY-X_0)$, so $|u|^2\le n$. On that cell use the list
$$
  1_{\rm cell}(X)\,e^{-S(X)/2-|u|^2/2} u^\gamma,\qquad
  |\gamma|\le L=\lceil 16tN\rceil,
$$
averaging each element under simultaneous conjugation. Take $Q_t$ onto the resulting span. The list per cell has length at most $\binom{4n+L}{4n}\le(C w)^{4n}$. Its total log length is bounded by $\frac92\log\beta+Cn\log(CtN/n)$, at most $tN/16$ for all sufficiently large $t$ uniformly in $N/n\ge1$.

On kept cells approximate $e^{u\cdot v}$ through total degree $L$ in the temporal Gaussian. Including the two Gaussian factors, the error is bounded by
$$
 2^{-L}\exp[-(|u|^2+|v|^2)/2+2|u||v|]
 \le 2^{-L}e^{4n} e^{-|u-v|^2/8}.
$$
Indeed $2|u||v|\le4|u|^2+|v|^2/4$ and $|u-v|^2\le2(|u|^2+|v|^2)$. Use zero on omitted cells, at price $e^{-4tN}$ times the original temporal kernel. Integrate in $g$. Both errors have operator norm at most
$$
 (C\beta^{-3/2})^n (2^{-L}e^{4n}+e^{-4tN})
$$
by the row and column bounds. Averaging the output under root conjugation is an orthogonal projection preserving the exact operator. The approximation now lands in the indicated list, proving (3) by division by the lower on $\|T\|$. This controls mixed angular dependence as well as pure characters.

## 3. Filter before normalization

Write $Q=Q_A$, $\delta=e^{-AN}$, $\eta=\sqrt\delta$, $G=1_{[2\delta,1]}(R)$ and $H=1_{[\eta,1]}(R)$. From (3), $\|(I-Q)G\|\le1/2$ by inversion on $G$. Hence $GQG\ge3G/4$. For every $x=Hx$, take
$$
 y=QG(GQG)^{-1}R^{-J}x
$$
with inverses on the corresponding spectral spaces. Then $G R^J y=x$, while
$$
 \|(I-G)R^J y\|\le 2(2\delta/\eta)^J\|x\|=\zeta\|x\|,
 \qquad \zeta\le e^{-AN\beta/4}.                                    \tag{4}
$$
As $R^Jy$ belongs to the slab span, $\|(I-\Pi)H\|\le\zeta$. Spectral inverses enter this proof only. This two-threshold argument works through exact degeneracies at either threshold.

Put $C_0=\Pi R\Pi$, $a=\|C_0\|$. Then $\|(C_0-R)H\|\le2\zeta$, $a\ge1-2\zeta$ and $\|C_0-R\|\le2(\eta+\zeta)$ by expanding the difference with $I-\Pi$. Thus
$$
 \|(\widehat R-R)H\|\le4\zeta,\qquad
 \|\widehat R-R\|\le 6\eta.
$$
Use $g_*=e^{-\beta n}$ from FT291 §2 as lower on the one-step excited gap. Telescope any power with the true powers acting first. On $H\cap\Omega^\perp$ the difference has norm at most $4\zeta/g_*$ by the geometric sum. On $I-H$ it has norm at most $6\eta/(1-\eta)$. In the quadratic form of the difference of the $2k$ powers, use the former bound for **both** cross terms by self-adjointness. This bounds the loss error by
$$
 12(\zeta/g_*)\|u\|^2 + 12\eta\|(I-H)u\|^2.
$$
The true loss is at least each of $g_*\|u\|^2$ and $(1-\eta^2)\|(I-H)u\|^2$. This proves the first part of (2). An operator error of order $\eta$ alone could miss a slow sign.

## 4. Count the entire tail

List true levels $\rho_i$ and those of $C_0$ as $a_i$, starting at index zero. Min-max gives $a_i\le\rho_i$. On $\rho_i\ge\eta$ testing the true prefix gives $a_i\ge\rho_i-2\zeta$. Therefore the normalized levels differ by at most $4\zeta$ there. Excluding the top, both are at most $1-g_*/2$, and the differences of any positive integer powers are at most $8\zeta/g_*$ by a geometric sum. The relative error on the excited losses is at most $8\zeta/g_*^2$. Below $\eta$ the normalized Ritz level is at most $2\rho_i$, giving relative loss error at most $3\eta/(1-\eta)$. These prove the ordered comparison.

By (3) at each $t\ge A$, $\rho_{r_t}\le e^{-tN}$. Hence there are at most $r_A$ levels at least $\eta$ and
$$
 \sum_{\rho_i<\eta}\rho_i
 \le r_A\eta+\sum_{t\ge A} r_{t+1}e^{-tN} \le e^{-AN/4}.
$$
There is no need for the $Q_t$ to be nested. Summing the preceding power estimates costs at most $8r_A\zeta/g_*+3e^{-AN/4}\le e^{-N}$. This includes the first heat and settles (2). The same bound applies to log heat since the two heats are at least one.


## 5. Comparisons and decision

For the method compare Baihe Huang, Zhao Song, Omri Weinstein, Junze Yin, Hengjie Zhang and Ruizhe Zhang, [Lemma E.4 (12)–(14)](https://arxiv.org/pdf/2202.12329v2#page=27) on converting a Hermite expansion to Taylor coefficients in a box. Here the retained budget is on total degree and the error still carries a Gaussian for both Haar integrals. Irina-Beatrice Haas and Yuji Nakatsukasa, [§1, pp. 1–2](https://arxiv.org/pdf/2506.01207v2#page=1), distinguish the separation from omitted levels from the separation to the nearest eigenvalue in Rayleigh–Ritz analysis. Our two thresholds need no isolation inside the retained band. No numerical error theorem is imported. Main and open PR searches for Wilson Krylov transfer and Wilson Feshbach gave no matches.

A small operator error before the short slabs would not suffice. In a three-dimensional orthonormal eigenbasis let $R=\operatorname{diag}(1,1-\epsilon^4,\epsilon)$ and project onto the first vector and the unit vector proportional to $(0,1,\epsilon)$. The discarded output has norm at most $2\epsilon$. But for the second eigenvector the one-step loss under the normalized projection is at least $\epsilon^2/(1+\epsilon^2)$ since its projected squared norm is only $1/(1+\epsilon^2)$. The true loss is at most $2\epsilon^4$. Filtering the span by two true steps reduces the tilt to $\epsilon^3/(1-\epsilon^4)^2$.

**Decision.** Keep the two thresholds. [VS292](volume292.md) uses them on a subexponential family of pins, tests massless and hidden signs and states the vacuum and matching obligations. The full Wilson seed and the continuum gap remain open.

