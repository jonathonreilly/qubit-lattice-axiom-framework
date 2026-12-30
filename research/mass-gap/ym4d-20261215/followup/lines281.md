# LP281. Complete long line readings miss every inner Wilson event

30 December 2026 UTC. Working estimate on the ordinary SU(2) Wilson DLR property of [AR281 §1](annuli281.md). [Finite checks](lines281.py). No heat or AD164i estimate enters. Keep the unselected law, probability Haar, one face cost $\beta(1-\operatorname{Tr}U_p/2)$ and $\beta\asymp\log m$. Use fixed $K,T$ and the actual inner and outer surfaces in AR281. This estimate concerns which measurements can transmit a signal. It leaves the unrestricted interface open.

## 1. Ordered products

Let $X$ be the entire inner surface. Query products of outer links or their inverses, allowing the next word and stopping to depend on previous product answers and an independent seed. For each query require at least $h$ distinct links occurring exactly once in this word, absent from all earlier words, with no two of these chosen links on a common elementary square. Later words may reuse them without restriction. No restriction across the chosen sets of different queries is needed. There are at most $M=O_{K,T}(m^3)$ queries by counting the outer links. Let $Y$ be the whole transcript including the seed. For each fixed $\epsilon>0$,
$$
 \boxed{\quad h\ge(6+\epsilon)\beta\log m
 \quad\Longrightarrow\quad
 \sup_{f,g}|\operatorname{Cov}(f(X),g(Y))|=o(1),\quad}               \tag{1}
$$
where the supremum is over all real unit-variance readings. The error is uniform over the annuli, policies and inner event probabilities. For every nested pair $D\subseteq B$ of inner events of masses $0<z\le w\le 1/2$, any decision $H$ from this transcript has
$$
 \Pr(D,H=0)+\Pr(B^c,H=1)\ge (1-o(1))z .                             \tag{2}
$$
At $h\ge(12+\epsilon)\beta\log m$ the transcript law given **any** positive-probability inner event has density $1+o(1)$ uniformly against its ordinary transcript law.

For example, take $h$ equal to either threshold rounded up. In every axial direction partition every maximal straight run of tangential edges into segments of lengths between $h$ and $2h$ with integer rounding. On a cubical surface an axial line with any tangential edge runs the full side length. Distinct collinear edges never share a square. The resulting list uses **every outer link**, including ridges, once. All joint functions of these products are covered. Cumulative prefixes ending at the same cuts instead of individual segments also qualify, as does attaching long routes from previously queried links. In particular approximating the AR281 explicit rule to disagreement $o(z)$ uniformly over retained thresholds by such transcripts on a positive fraction of the shells would suffice for the edge implication there, even for nonrare pairs.

## 2. One step after all earlier answers

At a fixed query and choice of its $h$ links, condition on all other raw links. The chosen links are independent since no face uses two. Earlier answers and the inner event use none. Each conditional density is a left translate of the central density
$$
       k_a(u)=e^{a\cos\theta}/Z_a,\qquad
       0\le a\le6\beta,\qquad \cos\theta=\operatorname{Tr}(u)/2 .
$$
This follows by summing the six quaternion staples. Inversion preserves that class. The word law is therefore a translate of the convolution of those $h$ central densities since fixed rotations can be moved past central factors. Conditional on just the earlier answers, possibly also a specified inner event, the law is a mixture of these translated convolutions. For adaptive policies fix the seed and partition by the countably many lists of word indices through the current query. Choosing this list depends only on earlier answers. This justifies the conditioning even though the chosen links can vary.

For the dimension-$l$ representation, $l\ge1$, the scalar Fourier coefficient of $k_a$ is $I_l(a)/I_1(a)$ for $a>0$, by integrating $\sin(l\theta)/[l\sin\theta]$ with Haar radial factor $2\sin^2\theta/\pi$. Indeed integration by parts gives
$$
 \int_0^\pi e^{a\cos\theta}\sin\theta\sin(l\theta)\,d\theta
       =\pi l I_l(a)/a.
$$
See [NIST DLMF 10.32.2–3](https://dlmf.nist.gov/10.32#E2) for the two integral representations. For real $a>0$ and integer $l\ge1$, integrate the derivative of $(1-t^2)^{l+1/2}e^{at}$ on $[-1,1]$ to see $I_{l+1}/I_l$ is the mean of $t$ with density proportional to $(1-t^2)^{l-1/2}e^{at}$. This lies in $(0,1)$ and increases with $a$ by the variance identity. Hence every nonconstant multiplier is bounded by
$$
 q=I_2(6\beta)/I_1(6\beta)=1-(1+o(1))/(4\beta).
$$
At $a=0$ the nonconstant multipliers vanish. For the asymptotic set $s=a(1-t)$ with $l=1$. The mean of $s$ tends to $3/2$ by dominated convergence against $s^{1/2}e^{-s}$ with extra factor $(2-s/a)_+^{1/2}$. Also $\|k_a\|_2^2\le\|k_a\|_\infty\le C(1+\beta)^{3/2}$ by integrating on a cap of radius $(1+a)^{-1/2}$.

The elementary SU(2) character expansion (equivalently orthogonality of the sine functions with the displayed Haar weight) thus gives for the one-answer density $k$
$$
 \|k-1\|_2^2\le C(1+\beta)^{3/2}q^{2(h-1)}=:\delta,\qquad
 \|k-1\|_\infty\le C(1+\beta)^{3/2}q^{h-2}=:\rho.                   \tag{3}
$$
For the first bound start with one factor and contract the centered part $h-1$ times. For the second leave one factor at each end and use convolution Cauchy with the intermediate $h-2$ contractions. Both bounds survive mixtures. This argument uses the scalar action of a central convolution on each irreducible space, by conjugation invariance and taking the trace.

## 3. The rare normalization

Use the same policy with fresh independent Haar answers for a reference $Q$. Stop normally, or pad both laws with independent Haar answers after stopping. Successive conditional integration of the squared likelihood yields, uniformly for every inner conditioning,
$$
       \int (dP/dQ-1)^2 dQ\le (1+\delta)^M-1=:d_*.
$$
At the first threshold $M\delta=o(1)$, so $d_*=o(1)$. In particular the two conditional transcript laws given $D$ and $B^c$ have total variation distance at most $\sqrt{d_*}$. As $1-w\ge z$ this proves (2). At the second threshold $M\rho=o(1)$, so multiplying the lower and upper density factors $1\pm\rho$ and dividing by the ordinary comparison proves the pointwise claim.

For (1) write $k_x$ for the conditional transcript density given $X=x$, $k_0=E k_X$. The same bounds hold for almost every $x$ by the step proof. On $G=\{k_0\ge1/2\}$ the integral of $(k_x-k_0)^2/k_0$ is at most $8d_*$. The complement has $Q$-mass at most $4d_*$ and thus conditional probability at most $6d_*$ for each such $x$ by Cauchy. For centered unit-variance $g$ under the actual transcript law, the centered conditional expectation of $g1_G$ has norm at most $\sqrt{8d_*}$ by the first bound. The uncentered conditional expectation of $g1_{G^c}$ has squared norm at most $6d_* E[g^2 1_{G^c}]$ by conditional Cauchy. Centering can only decrease it. This proves (1) without assuming a lower density everywhere.

## 4. Where the read fails

Long words without the new-link condition can retain the entire outer record. For any oriented outer edge $e$ choose a long straight run $W$ arriving at its tail, reversing directions where necessary or following a different incident surface line. Read both $W$ and $W U_e$. Their quotient recovers $U_e$ exactly. Both lengths can exceed the second threshold simultaneously on the whole surface. Thus no general dimension reduction follows from word length or coverage alone. The bound concerns raw long products, without the iterative blocked experiments of HM273.

As a coefficient control, for the separate product law of independent central links all at $a=6\beta$ the fundamental cosine has mean $q^h$ on a word of length $h$. With $M$ disjoint words their sum has variance at most $M$ under either this law or independent Haar words, with means $M q^h$ and zero. At $M\asymp m^3/h$, $h\sim(6-\eta)\beta\log m$, $0<\eta<6$, Chebyshev at half this shift separates the two laws with vanishing error. A fair hidden input choosing between these two experiments can therefore be recovered with vanishing error. Thus the first coefficient cannot be improved by only assuming the one-step conditional mixture bound of §2. This is not a lower on a Wilson posterior.

Compared [WA115 (13)](area115.md), which distributes a geometric derivative over private links, and [CY252 (1)](cycle252.md), which uses a common reference in reverse divergence. Here the product list can be adaptive and each selected link need only avoid earlier words. Default code and open PR searches for Wilson SU(2) adaptive holonomy products found no hits. No new spectral or vacuum assumption is imposed. The remaining question is whether the actual threshold rules admit such approximations, or require many short or overlapping products. No Wilson edge, unselected vacuum result or nontrivial total match is asserted.


## 5. Aligned straight cuts reduce both coefficients by four

For each coordinate take a single partition of the full side into intervals of lengths $h$ to $2h$, including both endpoints. Use the same cuts on every tangential line in that direction. Observe all the resulting segment products. In this nonadaptive family (1)–(2) hold already at $h=\lceil(3/2+\epsilon)\beta\log m\rceil$. The uniform pointwise conclusion holds at $h=\lceil(3+\epsilon)\beta\log m\rceil$. These are sufficient coefficients. The independent control of §4 does not obey separate vertex gauge invariance.

Condition on any inner event. Write $M$ for the number of segments and expand the answer density against product Haar in the orthonormal matrix entries $\sqrt{l}\,U^{(l)}_{ab}$, $1\le a,b\le l$ in dimension $l$. The density exists and is bounded at fixed parameters by §2. Let $J$ be the nontrivial support, $k=|J|>0$. In the graph whose edges join the actual segment endpoints, the subgraph on $J$ has no vertex of degree one for a nonzero coefficient. Indeed a gauge rotation there multiplies just that one representation on one side and averaging annihilates it. The inner event is disjoint and a segment through such a vertex without ending there is unchanged.

Join two segments in a second graph if they share an endpoint or have links on a common elementary square. Its maximum degree is at most $C h$ since every link belongs to six squares and the segments partition all tangential edges. Each of the $r_*$ connected components of $J$ in this second graph contains a simple cycle in the endpoint graph. Choose one per component. Each has length at least four. In fact in an endpoint component every coordinate not at a partition point is frozen, since it cannot change along an incident segment. All other coordinates move to consecutive partition points. Thus this is a subgraph of a rectangular grid, with no parallel duplicate edges or triangles. In that component parallel noncollinear segments have transverse separation at least $h$. Perpendicular segments can share a face only within one step of endpoints by the same grid property. Deleting the first and last link of every selected segment therefore leaves at least $h-2$ eligible links per segment, with no common face **simultaneously** on all chosen cycles. Distinct second-graph components do not conflict by construction.

Put $b_l=I_l(6\beta)/I_1(6\beta)$, $q=b_2$. Any fixed matrix coefficient is at most
$$
   \left(\prod_{i\in J}\sqrt{l_i}\right)
               \prod_{i\in I} b_{l_i}^{h-2}
$$
in absolute value whenever the selected segments $I\subset J$ permit these simultaneous marks. Condition on all remaining links and apply §2 in each selected representation, using operator norm one of fixed rotations. Other segments contain no selected links. In addition to the cycles one can use any of eight classes of segments determined by axis and parity of the sum of the other three coordinates. Parallel neighboring lines have opposite parities. Thus every segment occurs once in these eight bounds, independently of the cycle selection.

Interpolate by taking the cycle bound to power $1-\tau$ and the eight bounds each to power $\tau/8$ for fixed $0<\tau<1$. For $a=2$ sum squared coefficients to bound squared second norm of the density minus one. For $a=1$ sum absolute coefficients times matrix-entry suprema to bound its uniform error. Either sum is bounded by
$$
   \sum_{J\ne\varnothing} q^{4a(1-\tau)(h-2)r_*}
             \left(\sum_{l\ge2} l^3 b_l^{a\tau(h-2)/8}\right)^{k}.       \tag{4}
$$
Here one can extend the upper sum to all supports after the leaf condition has been used. The parenthesis is $O(\beta^3 q^{a\tau(h-2)/8-4})$. Indeed $\sum_l l^2 b_l^2=\|k_{6\beta}\|_2^2=O(\beta^{3/2})$ by Parseval, so $\sum_l l^3 b_l^4=O(\beta^3)$ by bounding each factor $l b_l^2$ by the same sum. This gives polynomial decay in $m$ after the displayed exponential factor.

There are at most $M^{r_*}2^k(C h)^{2k}$ supports at these sizes, by choosing ordered roots, composing $k$ into component sizes and recording depth-first tree walks of length twice the number of tree edges. With $\tau$ sufficiently small at the respective thresholds, $M q^{4a(1-\tau)(h-2)}=o(1)$, and $(C h)^2$ times the parenthesis tends to zero as well. Summing both geometric bounds gives $o(1)$ in (4), uniformly under inner conditioning. For $a=1$ absolute uniform convergence identifies the density by the same Fourier coefficients. Apply §3 to finish. The result also applies to deterministic changes of the output list by taking further products or selecting cumulative prefixes. No analogous leaf cancellation for arbitrary adaptive word choices is required.

### Additional raw readings in the adaptive case

In §§1–3 one may first give a deterministic forest of outer raw links. Conditional on the inner record this forest is exactly product Haar by independent gauge rotations at its vertices, which are disjoint from the inner surface. Root each tree and expose each fresh child rotation once. Treat forest edges as previously seen and require the selected links of every subsequent answer to be outside it. Include the forest in the reference law. The one-answer and successive conditional estimates are unchanged. One complete axial direction consists of disjoint open lines, hence forms a forest. By axis symmetry one quarter of the links may therefore be supplied raw and the rest read as long straight segments at the adaptive thresholds. This does not assert the improved coefficients of §5 in the presence of the forest.
