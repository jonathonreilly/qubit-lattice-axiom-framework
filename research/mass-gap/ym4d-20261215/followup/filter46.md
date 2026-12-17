# HF46. A multi-frequency bound for the actual calibrated mark

17 December 2026 UTC. Lead46, OpenAI GPT-6.3 Astra max. Same-family working argument on [MC35 §4](matching35.md), [VH45 §3](visible45.md), [TH46 §5](theta46.md) and [JC46](lastcritic46.md). We improve the upper bound on the physical rate compatible with the calibration, and the heat **lower** bounds for testing hidden states. We do not prove the opposing heat upper.

Use the ordinary isotropic four-dimensional pure Wilson SU(2) action, half trace and probability Haar. Take infinite time first at each even spatial side $n$ and its actual positive Perron transfer $R$. At the calibration take the original $\beta_m$, $a=1/m$, dyadic $m\to\infty$, $n/m^2\to\infty$, $L=n/m$, $q_m\ge q>0$ with fixed $q$, all support, bridge and shift hypotheses of MC35 and TH46. No hypothesis on the phase or measured spectrum.

## 1. A constraint on many harmonics at once

For a real bounded gauge-invariant raw mark $B$ with link endpoints of span $\ell$ along a spatial axis, suppose $\ell\le b m+o(m)$, $b\in\{1,2\}$. Write $U$ for the unit translation there and $C_h=\mathbb E[B U^{rh} B]$, with **half step** $r=m/2$. We show
$$
 \frac{\|(1-U^m)^2 B/4\|_2^2}{\|B\|_2^2}
       \ \le\
   \begin{cases}
       0.679+o(1), & b=1,\\
       0.8025+o(1), & b=2
   \end{cases}                                                     \tag{1}
$$
when $\|B\|_2>0$. The error is uniform over such marks with a common width bound. For zero norm the nondivided inequality is automatic. The periods of the other two spatial axes and the coupling do not enter this calculation. The time limit is taken after each finite correlation estimate.

Put $J=2b+1$. For real coefficients $c_l$, $0\le l\le D$, of sum zero, take $P(y)=\sum_{l=0}^D c_l y^l$. Then
$$
 \left|\sum_l c_l C_{J+l}\right|
       \le C_0\left[\max_{0\le y\le1}|yP(y)|+
                        O_c\left(\frac{(\ell-bm)_+}{m}+\frac1L\right)\right]. \tag{2}
$$
Thus one pays for a **single** polynomial on the transfer interval, even if the absolute sum of the coefficients is large.

To see this, put the system on a finite time circle, read the chosen spatial direction as time, and use its unnormalized positive transfer $D_0$ and width-$\ell$ insertion $K$ as in VH45 (9). A width-zero mark can be padded by one. For all large cutoffs $(J+l)r>\ell$ and $n-(J+l)r>\ell$ throughout. In the real eigenbasis of $D_0$ combine the two orders of an eigenpair with eigenvalues $a_1\ge a_2>0$. Dividing out $a_1^{n-2\ell}K_{12}K_{21}$ in the formal coefficient gives, at $y=(a_2/a_1)^r$,
$$
       y^{J-\ell/r}P(y)+
       y^{n/r-\ell/r-J-D} P_{\rm rev}(y),\qquad
       P_{\rm rev}(y)=\sum_{l=0}^D c_l y^{D-l}.                    \tag{3}
$$
This follows directly by expanding the two empty powers in the trace. Equal eigenvalues give zero by the coefficient sum and pairs containing zero vanish by the positive gaps. The first term has modulus at most the maximum in (2) plus $O_c((\ell-bm)_+/m)$ by $J-\ell/r\ge1-2(\ell-bm)_+/m$ and $\sup_{0<y<1}y^{1/2}|\log y|=2/e$. For the second, $P_{\rm rev}(1)=0$ gives a bound $C_c(1-y)y^{2L-O_c(1)}=O_c(1/L)$, **uniformly** as eigenvalues coalesce. A nonzero coefficient sum would invalidate this wrap estimate.

As in VH45, use $2|K_{12}K_{21}|\le |K_{12}|^2+|K_{21}|^2$. After summing pairs and dividing by the actual unmarked partition, the remaining factor is bounded by the mean of the two reflected pairings from $KK^* D_0^{n-2\ell}$ and $K^*K D_0^{n-2\ell}$. These are bounded by $C_0$ by ordinary probability Cauchy. This proves (2), also in the stationary limit. No positivity of a signed insertion or pointwise factorization of the translates was used.

## 2. Rational certificates

At $x=\cos\theta$ the squared modulus of the filter on the translation $U^r$ with eigenvalue $e^{i\theta}$ is $(1-x^2)^2$. Let $T_k$ be the Chebyshev polynomial of the first kind. The integer lists below, divided by $N=100000$, are the coefficients $c_l$ in (2), with $D=24$. In increasing order of $l$ they are

~~~text
b=1
-12865 43756 -28326 14713 -34829 9348 -28364 14519 -14453
22119 -2623 23973 1170 17897 -2053 7973 -6853 31 -8589
-3022 -6561 -2328 -3136 -739 -758

b=2
12095 -41685 31251 -22397 32044 8020 4570 16022 -26217
5684 -30449 -2500 -9561 -1897 10563 552 13446 298 5273
-747 -1093 -677 -1851 -172 -572
~~~

For $(a_b,d_b)=(66800,1100),(79200,1050)$ in order, the following three real polynomials are strictly positive on their indicated intervals.
$$
 \begin{split}
 a_b-N(1-x^2)^2+N\sum_l c_l T_{J+l}(x)&>0 & (-1\le x\le1),\\
 d_b\pm N yP(y)&>0 &(0\le y\le1).
 \end{split}                                                       \tag{4}
$$
The [exact certificate](filter46.py) and [log](FILTER46.txt) use integer arithmetic and rational fractions. Substitute $x=2u-1$ in the first, leaving the others in $u=y$. For $\sum_{k=0}^n p_k u^k$ the degree-$n$ Bernstein coefficients are $\sum_{k\le i}p_k\binom{i}{k}/\binom nk$ at index $i$, by the binomial theorem. A positive list certifies positivity since the basis is nonnegative and sums to one. Otherwise split at the midpoint, taking the first and reversed last entries of the successive adjacent averages. These are the subinterval lists by binomial expansion (de Casteljau subdivision). All branches finish at depth at most seven with strictly positive entries. A floating point linear program on a grid suggested the lists. Only the exact polynomial checks enter (4).

Integrating the first inequality against the normalized translation spectral measure of $B$, using the real cosine moments $C_{J+l}/C_0$ and (2)–(4), gives $(a_b+d_b)/N+o(1)$ as claimed. In a search for improved lists, imposing only the transfer bound without the spectral majorant, or treating the two spatial copies as independent, would miss the needed estimate.

## 3. Consequences for the threshold

Apply (1) along the three axes to the **unsmoothed** original mark. Its transverse spans are $m+O(1)$ twice and its bridge-axis span is $2m+b_m+O(1)$ with $b_m=o(m)$. Taking any of the other differences leaves the current width unchanged. The spatial translation averages commute with all three filters and are raw contractions, so apply them last. Then take conditional prediction. This ordering and the possibility of gaining slack already from VH45's single polynomial were also observed by lastcritic46. Let $A$ be the spherical bound of TH46. For its prediction $g_0$,
$$
 \|g_0\|^2\le A^2(0.679+o(1))^2(0.8025+o(1)).
$$
In particular take the fixed constants
$$
 M_1=A^2(0.680)^2(0.805),\qquad M_2=A^2(0.6795)^2(0.804).
$$
Both are admissible eventually and $M_2<M_1<M$ of TH46. For each constant replace $M$ by it in JC46, keeping the exact temporal multiplier. Write $\xi^{(i)}$ for the limiting first root and $\xi_m^{(i)}$ for the finite first root with $M_i$. Existence, uniqueness on the increasing branch, and convergence follow from JC46 (2) and its proof. In fact the strict norm margin also places the limiting first roots below the maximizer. We have $\xi<\xi^{(1)}<\xi^{(2)}<1$, and
$$
  \operatorname{Tr}\Pi_0 R^j-1-r_n^j\ge c L^3 M_2(\xi_m^{(2)})^{j/m}
             \qquad (j\ {\rm even},\ j/m\ge5) .                   \tag{5}
$$
The transfer, volume, filters and calibration in (5) are unchanged. The gain comes from the true translation law entering the initial norm.

For instance let $T=j/m\sim C_*\log L$ with $C_*>0$, and put $\alpha=C_*|\log \xi^{(1)}|$. The only ranges in the following tests have $\alpha>3$. For $\alpha\le3$ a bounded neutral heat is impossible by (5) and the strict improvement to $\xi^{(2)}$. Each of the following would suffice on the original box for [PC46 (12)](compact46.md) and its edge $3/C_*$ and simple vacuum on the matched bounded local completion.

* If $3<\alpha\le6$, require $H\le2+O(L^{3-\alpha})$.
* If $3<\alpha\le9$, require $p\ge1/2-O(L^{3-\alpha})$.

Here $H,p$ are the neutral trace and bounded independent two-circle mean of [SP46](swap46.md). Indeed put $Y=L^3(\xi_m^{(2)})^T=L^{3-C_*|\log\xi^{(2)}|+o(1)}$. The permitted errors are $o(Y)$, and $L^3Y/T$ or $L^6Y/T^2$ diverges in the respective cases, **including the endpoints**. Apply JC46 §2. If $C_*|\log\xi^{(2)}|<3$, the proposed upper tests are themselves impossible. The actual estimate on the two-circle law is still open. The bounded-heat cover test at a fixed physical size is separate. Neither a time translation nor a derivative observation supplies independent replicas. Reuse the [round search](../../../../.claude/science/physics-loops/ym4d-gap-20261215/prior/round46.md). No empirical or formal claim.
