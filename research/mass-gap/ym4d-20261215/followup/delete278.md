# DP278. Deleting overlapping Wilson products at the pressure scale

29 December 2026 UTC. Working argument on the finite Wilson laws of [SP278](alternative278.md). [Checks](delete278.py). This sharpens the sufficient condition SP278 (3) to an exact threshold on separated products and controls the error on the scale of the pressure lower there. It does not prove the threshold.

## 1. The allowed contacts

Keep $s=8\lceil m^5/8\rceil$, $V=s^4$, $U=uV$, and the four independent ordinary Wilson SU(2) fields at $x_N$ and the same selected list of [GP274 §4](match274.md). For each site and mark $v=(x,i)$ write
$$
 Q_v=p_i^2\Delta F_i(x)\Delta F_i'(x),\qquad
 \Delta F_i=F_i^1-F_i^2,\quad \Delta F_i'=F_i^3-F_i^4 .
$$
Thus $S=\sum_v Q_v$, $J=U^{-1}\log E e^{uS}$. Two occurrences $(x,i),(y,l)$ conflict when their torus maximum distance is at most $(d_i+d_l)m+2$. Equal occurrences conflict. For $h=1,2$ set
$$
 C_{h,k}=V^{-k}\sum_{\mathbf v}^{(h)} E\prod_{a=1}^k Q_{v_a},
 \qquad J_h=U^{-1}\log\sum_{k\ge0} U^k C_{h,k}/k!.
$$
Keep ordered tuples whose conflict components on the **occurrences** have size at most $h$. Take $C_{h,0}=1$. Each summand before normalization is
$\prod p_{i_a}^2 (E\prod_a\Delta F_{i_a}(x_a))^2$, nonnegative, zero at odd order. In particular $0\le C_{h,k}\le4^k$. The mark choices must be identical on the two independent field pairs.

There are constants $c,C>0$ independent of cutoff, list truncation and fields so for $0<um^4\le c$,
$$
          \boxed{0\le J-J_h\le C(um^4)^h.}                            \tag{1}
$$
In particular at $u=m^{-9/2}$, $J_1\to0$ iff $J\to0$. With the additional Wilson comparison inputs of SP278 (4), $J_2/J=1+O(m^{-1/2})$. This allows a pair of overlapping marks but never three in the same component. A common worst-case radius would cost extra powers of $\log m$.

## 2. Keep the fields fixed until after taking the logarithm

Use the deletion induction of Alexander Scott and Alan Sokal, [Theorem 5.1, pp. 57–58, (5.1), (5.4)–(5.6)](https://arxiv.org/pdf/cond-mat/0309352#page=57). Their repulsive gas has $0\le W\le1$, zero diagonal and a polydisc condition on the insertion costs. Here only an auxiliary conflict graph is hard core. No convergence of a Wilson expansion is assumed.

With a complex variable $t$ give a singleton $v$ activity $t u Q_v$. For $h=2$ include every unordered conflicting pair with activity $(tu)^2 Q_v Q_w$, divided by two for doubled vertices. Objects conflict if any constituents conflict. Let $P_h(t)$ be the sum over compatible sets of objects of the product of activities, including the empty product. Unique component decomposition and the loop factorial give $E P_h(1)=e^{U J_h}$. At fixed fields the polynomial agrees through degree $h$ with $e^{tuS}$.

Set $a_v=(1+d_i)^4$, add these over constituents to get $a_\alpha$, and put $z=4u|t|$, $b_v=z p_i^2 e^{a_v}$. Uniformly in the included marks,
$$
 \sum_{w\sim v} b_w(1+a_w)\le C_0 z m^4 a_v,\quad
 \sum_v b_v(1+a_v)\le C_0 zV .
$$
Indeed there are at most $C m^4 a_v a_w$ possible sites for a fixed conflicting type, and $\sum_i p_i^2 e^{a_i}(1+a_i)^2<\infty$ by $p_i=2^{-i}e^{-e^{d_i}}$. For an object write $B_\alpha=|\mathrm{activity}_\alpha|e^{a_\alpha}$. Counting incident pairs first by one end gives
$$
 \sum_{\rho\sim\alpha} B_\rho\le C_1 z m^4 (1+z m^4)a_\alpha,\qquad
 \sum_\rho B_\rho\le C_1 zV(1+zm^4).
$$
For $|t|\le R=c_0/(u m^4)$ with small fixed $c_0$, each $B_\alpha\le1/2$ by the bounded individual weights and the neighbor sum is at most $a_\alpha/2$.

In every induced subfamily the ratio of its polynomial to that with $\alpha$ deleted differs from one by at most $B_\alpha$. Indeed deletion gives its activity times the product of inverse insertion ratios when removing its neighbors. Induction from the empty family bounds the latter by $\exp(2\sum_{\rho\sim\alpha} B_\rho)\le e^{a_\alpha}$. Thus the analytic log from zero has modulus at most $2\sum B_\alpha\le C_2 V/m^4$ on this disk. Assume $c$ small enough that $R\ge2$. The first $h$ coefficients of this log are those of $tuS$. Cauchy's integral bound and geometric summation give
$$
            |\log P_h(1)-uS|\le C_3(V/m^4) R^{-h-1}.
$$
The polynomial is positive on the real unit interval by the ratios. Average the pointwise exponential comparison. Nonnegativity of the averaged tuple terms gives the other direction of (1).

## 3. Exact threshold and why a pair matters

At the proposed tilt, vanishing pressure is equivalent to the following for each fixed $0<\delta<4e$:
$$
 \limsup_m\ \max_{\substack{\delta U\le k\le 4eU\\ k\ {\rm even}}}
                (eU/k)\, C_{1,k}^{1/k}\le1 .                         \tag{2}
$$
Indeed $\log k!=k\log k-k+O(\log(2+k))$ by integral comparison. A violation produces a strictly positive limiting upper pressure along a subsequence. Conversely the middle terms then have maximum $\exp(o(U))$ or smaller. The smaller orders cost at most $\delta\log(4e/\delta)+o(1)$ in normalized log for $\delta<4$. Beyond $4eU$ use $(4U)^k/k!$, bounded at the first such integer and decreasing geometrically. Take $\delta\downarrow0$ and use (1). Nonzero roots can pass. Truncating by a worst-case radius permits the same zero test since $u m^4\log^4 m\to0$, but loses precision in (1).

An explicit trial for $C_{h,k}$ draws ordered sites independently and uniformly, mark $i$ independently at each occurrence with probability $p_i^2$ and an idle option scoring zero. Reject a forbidden component by scoring zero. Otherwise use the same tuple on the four independent fields and multiply the $k$ products of differences without the $p_i^2$ factors. Fresh conditional histories can be used per occurrence, even for identical marks. The magnitude is at most $4^k$. Chebyshev at absolute accuracy $\epsilon^k$ and failure probability $\zeta$ costs at most $\lceil(16/\epsilon^2)^k/\zeta\rceil$ independent trials, excluding field generation. This does not make the test computationally cheap.

For $n$ independent cliques of $b$ sites with one fair sign per clique, unit weight and the four-field differences, $E e^{uS}=[(3+\cosh(4ub))/4]^n$, $E P_1(1)=1$, $E P_2(1)=(1+2(ub)^2)^n$. Thus deletion of all contacts can lose the leading fluctuation. In a different control with one sign constant across the torus, probability $e^{-cU}$ on $+1$ for $c>0$, the full pressure tends to $(4-2c)_+$. Yet the SP278 squared centered product at $k\sim U$ has $k$th root tending to $4e^{-2c}$. This distinguishes (2) from requiring that root to vanish. No Wilson realization of these controls is asserted. The gapless independent layers in SP278 §6 still preclude using static tests as a gap criterion.

**Decision.** For the four-field pressure attack (2) on separated neighborhoods, with exact signed two-field correlations squared after field averaging. For a relative estimate keep the isolated pairs. For the weaker static task continue SP278 (2) on one field at the smaller order. No separated-product upper, unselected simplicity, total interacting match or physical loss estimate has been established. Searches of main code and open PRs on Wilson independence polynomial overlap, hard core pressure and polymer replica moments gave no matching result.
