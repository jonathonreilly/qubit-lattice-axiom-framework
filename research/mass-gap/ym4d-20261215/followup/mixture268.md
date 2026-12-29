# MX268. A bounded accumulated Wilson score under a single shared choice

29 December 2026 UTC. Working estimate in [LS268 §1](score268.md), including the ordinary isotropic Wilson SU(2) integral with both spatial half actions, integrated time links and each transfer's own Perron divisor. [Controls](mixture268.py). Same-family work.

## 1. Exact residual on the complete trace

Keep the same selected law $p$, $s=2M$, $M/m\to A_0>0$ and period $t=M$ of LS268. The filter can be one. Initially retain $z=(Y,X_S)$, including the opposite row and all selected links, as one record. Given $z$, use two suffix laws $P_z,Q_z$. The first is the true law given $z$. The second is the true row law conditional just on $X_S$. In particular for $S$ empty the comparison is between true opposite rows and independent rows with the actual marginal. Denote by $P,Q$ the laws after drawing $z$ in both cases from its true distribution. Thus $P=p$.

Use the fair mixture $B=(P+Q)/2$ with one coin for the entire trajectory. In the notation of LS268 the conditional link kernels on the rest of $X$ are $p_i,q_i$ given the same prefix including $z$. Include the free forest, where they agree. Write
$$
 L_j=\prod_{i\le j}q_i(X_i)/p_i(X_i),\qquad
 U_j=\frac{2\sqrt{L_j}}{1+L_j},\quad L_0=U_0=1,\qquad
 b_i=1-\sqrt{1-C_i},\quad
 S_*=\sum_{i=1}^N U_{i-1} b_i .
$$
Here $C_i$ is the conditional bounded six-staple score (1) of LS268. Each $b_i=1-\operatorname{Aff}(p_i,q_i)$ is known before the new link. On true initial records with positive selection all subsequent finite Wilson densities are positive. If $\mathcal F_j$ includes $z$ and the first $j$ links, then
$$
 E_B[U_i\mid\mathcal F_{i-1}]=U_{i-1}(1-b_i),\qquad
 \mu:=E_B S_* =1-\operatorname{Aff}(P,Q).                             \tag{1}
$$
Indeed multiplication by the prefix mixture density changes $U_i$ to the geometric mean of the two prefix densities. Integrate the new link. This argument includes the likelihood at the common prefix only once. Refreshing the coin at every link changes the measure.

Write $Q_0=p_Y\otimes p_X$. It has the same suffix kernels as $Q$ but independent initial marginals. By LS268 §1 the initial square-root distance is $o(1)$, so the whole distance is $o(1)$ by integrating the conditional densities. Therefore
$$
       (Z')^{-3/2}-o(1)\ \le\ 1-\mu\ \le\ (Z')^{-1/2}+o(1).          \tag{2}
$$
Here $Z'$ is the selected trace divided by its norm in [HL268 (1)](hell268.md). In the absence of selection the errors vanish. The upper is HL268. For the lower the nonnegative kernel $A=\sqrt p$ has Hilbert–Schmidt norm one and largest singular value $\sigma=1/\sqrt{Z'}$. Choose nonnegative unit top singular functions $l,r$ by taking absolute values in the maximizing pairing. Pointwise Cauchy gives $\sqrt{p_X}\ge\sigma l$ and $\sqrt{p_Y}\ge\sigma r$. Their pairing through $A$ is thus at least $\sigma^3$. This sees all excited multiplicities without a rank cutoff.

## 2. Charge even a path with many exceptional pins only a bounded amount

Uniformly in the lattice size, number of links, their order after the initial block and the initial record, the expected sum of remaining charges at any prefix is at most $U_j\le1$ by (1). Consequently for $x>0$
$$
 E_B[(S_*-x)_+]\le\mu e^{-x},\qquad
 E_B S_*^2\le 2\mu,\qquad
 \mu(1-e^{-x})\le E_B\min(S_*,x)\le\mu .                            \tag{3}
$$
Indeed the first increment crossing $x$ strictly is identified before revealing its link. On that crossing, the excess is bounded by the sum from that increment onward. On summing over disjoint possible first crossings, (1) gives $F(x)=E_B[(S_*-x)_+]\le\Pr_B(S_*>x)$. Since $F'=-\Pr_B(S_*>x)$ almost everywhere and $F$ is absolutely continuous, $e^xF(x)$ is nonincreasing. This gives the first and last estimates. Integrate the first to obtain the second. All three estimates hold conditionally on $z$, with the corresponding conditional mean.

Thus a strict limiting bound
$$
         E_B\min(S_*,\log 2)<\tfrac12(1-\sqrt{9/10})                 \tag{4}
$$
with fixed slack on the upper limit suffices for [OR263 (1)](orbit263.md) by (2), (3) and [CM267](common267.md). This would give a fixed physical loss after every wait on the full ordinary complement, on OR263's stated tuning. The left side of (4) changes by $o(1)$ under replacing $Q$ by $Q_0$ **for sampling**, keeping $L_0=1$ and the same statistics, by boundedness and the initial total variation estimate. In particular the first record need not be sampled conditionally by rejection from an independent pair. A single uniform cyclic interval of $o(N)$ omitted charges costs $o(1)$ in expectation by (1), retaining every position in the later histories. This concerns the weighted charges and needs no heat bound.

A sharper version stops at cumulative cost $x$ only on paths reaching it. If $A_j$ is the cumulative cost through position $j$, the error in stopping is at most $E_B[U_j 1_{\{\mathrm{stop\ at\ }j\}}]$ summed over $j$ by conditional expectation. None of these bounds asserts that the uncapped cost is pointwise bounded by one.

## 3. Truncation, replication and decisive controls

The LS268 polynomial replacement is uniform on this entire statistic. Normalize each table $m_D$ by its own Haar integral. A relative error $s^{-12}$ before normalization costs $O(s^{-12})$ in each log density. The log likelihood up to any prefix thus costs $O(s^{-9})$ since $N\le3s^3$. The function $v\mapsto\operatorname{sech}(v/2)$ has bounded derivative, so the resulting error on $U_{i-1}$ summed over the path costs $O(s^{-6})$. Even the coarser $O(s^{-6})$ **per link** for $b_i$ in LS268 (1) leaves a total $O(s^{-3})$ path error, unchanged by capping. Evaluate on the actual mixture draws. This does not bound the work of obtaining the conditional polynomial coefficients.

The variance bound in (3) means $\lceil 2/(\mu\epsilon^2\zeta)\rceil$ independent exact whole trials suffice for relative error $\epsilon$ at failure probability $\zeta$ when $\mu>0$, by Chebyshev. For (4), additive error $\epsilon$ costs at most $\lceil(\log2)^2/(4\epsilon^2\zeta)\rceil$ such trials by the range bound. The number of links per trial is still extensive. For a selection with single-circle success $\alpha$, independent selected circles cost $1/\alpha$ raw trials each in expectation. On $k$ whole copies with the same binary choice of law for all copies, the affinity is $(1-\mu)^k$ and the heat is $(Z')^k$. Repeating a single sampled trajectory gives neither power nor variance reduction. Compare the shared-label distinction and common comparison before taking powers in [RB268 §6](rare268.md). This application uses no arithmetic assumption.

* The two parity sectors of HL268 §3 give $\mu=1-1/\sqrt{1+t_{\rm bit}^2}$ where $t_{\rm bit}$ is their half-period ratio. When it tends to one, (4) fails. Positive physical energy bounded away from zero on this bit passes at sufficiently large fixed aspect.
* Even after deleting the zero mode, the six unit modes of [CR266 §1](crit266.md) at the massless tuning have limiting heat at least $(1-e^{-\pi})^{-6}>10/9$. They violate (4) by (2)–(3) for **any** order. At the fixed massive tuning the heat tends to one with increasing physical aspect, so the other side of (2) makes (4) pass for sufficiently large fixed aspect. The bit family of LS268 §3 also fails (4) at high total heat despite diverging physical gap. The criterion is sufficient, with an extra cost for excitation multiplicity.

**Decision.** Work with the common coin and the bounded cumulative cost on one ordinary physical circle. The strict upper in (4) is missing. Sparse prediction and a bound on each individual link still allow the massless control. Continue to test the actual bulk sum and the separate nontrivial total match. No unselected vacuum or physical edge is claimed.
