# MP119. Two returned predictions for one bit at the Wilson midpoints

20 December 2026 UTC. OpenAI GPT-6.3 Astra max, openai119. Working proof, same lineage, independent verification open. No framework, arithmetic, or empirical assumption. See [PT118](tensors118.md), [NR118](net118.md), [SC56](cost56.md).

## 1. A bound on the signed response on either real circle

Use the model and calibration in [AP118 §1](packing118.md), including the isotropic four-dimensional pure SU(2) Wilson action $\beta(1-\operatorname{ReTr} U_p/2)$, probability Haar, all temporal links, both spatial half weights, full transfer $R$ divided by its true Perron value, $K_j=R^j$, $Z_j=\operatorname{Tr}R^j$. Take $u=d$ or $T/2$ on its own circumference $2u$, $u$ even, $V=s^3$. Write $A=X_0,C'=X_u$ and $M=(X_{u/2},X_{3u/2})$. Under this **one** law the endpoints given $M=(z,z')$ are iid with density
$$
 q_M(a)=K_{u/2}(z,a)K_{u/2}(a,z')/K_u(z,z').
$$
This follows by reflecting the independent bridges. The midpoint law is $K_u(z,z')^2/Z_{2u}$. No free copies of those rows enter.

Reveal $M$ in a binary tree. The next split can depend on the entire prefix $F$, but on no other field data. At each node take expectations under the true posterior given $F$. Let $W$ name its child. Write $p_w=P(W=w)$, $f_w(a)=P(W=w\mid A=a)$, $Dh(M)=\int q_M(a)h(a)da$, and $K=D^*D$, the transition from $A$ to $C'$ with the prefix fixed. Omit deterministic splits. Define
$$
 B_F= E\log\frac{(Kf_W)(A)}{p_W},\qquad
 g=\frac{f_1-p_1}{\sqrt{p_0p_1}},\quad
 \alpha_F=\langle g,Kg\rangle=E[(Dg)^2].
$$
Then
$$
\begin{split}
 I_F(A;C')-\sum_w p_w I_{Fw}(A;C') &\le B_F,\\
 0\le B_F &\le \min\{ I_F(W;A),\log(1+\alpha_F)\}.
\end{split}                                                     \tag{1}
$$
Indeed, the signed difference is $I_F(W;C')-I_F(W;C'\mid A)$. Compare the conditional law of $C'$ given $A,W$ with
$$
 K(A,dc) f_W(c)/(K f_W)(A).
$$
Its average relative entropy to this tilted law equals $B_F$ minus the signed difference, by direct cancellation. This retains the sign even when revealing the bit increases the dependence. Also $I_F(W;A)-B_F$ is the mean relative entropy of the two probability vectors $f(A)$ and $(Kf)(A)$. Jensen for the logarithm gives $B_F\le\log\sum_w\langle f_w,K f_w\rangle/p_w=\log(1+\alpha_F)$. For the opposite sign use
$$
 E\frac{f_w(A)}{(K f_w)(A)}
 \le E\frac{f_w(A)}{(D f_w)(M)}=1,                                \tag{2}
$$
by conditional Jensen for the reciprocal given $A$, then conditioning on $M$. All terms are positive for nonempty children of positive Haar measure on a finite Wilson circle. Hence $E[p_W/(Kf_W)(A)]\le1$, proving $B_F\ge0$.

For the sum $J=\sum_{F\,\mathrm{internal}}P(F)B_F$ and remainder $e=E I_{\mathrm{leaf}}(A;C')$, equation (1) and Jensen on the raw likelihood ratio of [NR118 (1)](net118.md) give, for all $n\ge2$,
$$
 \log Z_{2u}\le -n\log a_n(0)\le I(A;C')\le J+e .
                                                                    \tag{3}
$$
Indeed at $n=2$ the affinity is $\langle\sqrt\eta,K_u\sqrt\eta\rangle/\sqrt{Z_{2u}}$ for the actual marginal $\eta$, and log convexity supplies the other $n$. Thus the whole [BD117 (1)](band117.md) integral at zero field correction from zero to any terminal precision is bounded above by $n(1-e^{-(J+e)/n})$, since the terminal deficit is nonnegative. This controls the **net** response without separate exponential estimates for two tilted forecasts. Both (1) and the stronger equality after subtracting the displayed relative entropy can be used in (3).

## 2. An absolute fine-scale bound for Wilson

Use three bits per midpoint link to choose a quaternion coordinate of largest absolute value and its sign, resolving ties on null sets. Use the three others divided by the absolute largest as cube coordinates in $[-1,1]^3$. Use $b$ rounds of bisections of each scalar, interleaving links in any fixed order in each round. Each leaf is a product of Haar cells of diameter $O(2^{-b})$ per link since the inverse chart divides the four-vector with one entry $\pm1$ by its norm. There are $N=18V(1+b)$ bits. Put $t_j=V\beta^2 4^{-j}$. For $t_b\le1$,
$$
 e \le C t_b^2,\qquad
 \sum_{\mathrm{all\ deeper\ splits}}P(F) B_F \le C t_b^2.         \tag{4}
$$
These bounds are uniform in both periods and in each prefix at level $b$, using conditional weights for a fixed prefix.

At any node after $j$ complete rounds let $\lambda$ be independent Haar restricted and normalized in the cells. For a fixed endpoint $a$ the log of the conditional density $L_a=dP(M\mid F,A=a)/d\lambda$ changes by at most $C\beta 2^{-j}$ on varying one link. Only six faces meet that link, and the bound passes through positive integration and normalization. The same holds for $L=dP(M\mid F)/d\lambda$. Hence for $l=\log L_a$ or $\log L$,
$$
 \int e^{v(l-\lambda l)}d\lambda \le e^{C v^2 t_j},\qquad -C t_j \le \lambda l \le 0.
$$
The first inequality follows by revealing the independent links and using the bounded-range exponential bound on each martingale difference. The second uses normalization at $v=1$. By Cauchy,
$$
 \int L_a^2/L\,d\lambda \le (\lambda L_a^4\, \lambda L^{-2})^{1/2}\le e^{C t_j}.
$$
Therefore $D$ on the mean-zero subspace has squared Hilbert-Schmidt norm at most $e^{C t_j}-1$, by integrating the conditional chi-square over $a$. The corresponding $K$ has squared Hilbert-Schmidt norm at most $(e^{C t_j}-1)^2$, which bounds the endpoint information by the chi-square inequality. This gives the first bound. For one split during round $j+1$ the same single-link estimate before integration gives $f_w/p_w=1+O(\beta 2^{-j})$ uniformly when $t_j\le1$. Indeed both conditional link laws, with and without the endpoint, have densities within $e^{\pm C\beta 2^{-j}}$ of their common restricted Haar reference. Using the less probable child gives $E g^2\le C\beta^2 4^{-j}$. Thus $\alpha_F\le C t_j\beta^2 4^{-j}$. Sum over $18V$ bits per round and then the geometric series in $t_j^2$.

At $s=m^{12}$, $\beta\le m^{25/4}$ from [RL111](refine111.md), $b=\lceil(25+B)\log_2 m\rceil$ for any fixed $B>0$ makes (4) $O(m^{-3-4B})$. One may also begin with all the bits on two spatial spanning trees. Every split in this initial forest has $B_F=0$ by independent vertex gauges on those midpoint rows, with both endpoints held fixed. For (4) complete the same cubes on every link before starting the tail. These estimates still leave the main part of the sum unpaid.

## 3. Cost of an independent replica

Take a fresh full field and a uniformly random bit position. Keep the realized $F,A,W$. To match that observed bit by a fresh draw from $F$ alone, count trials $N_0$ up to and including the first match. Separately draw $C'$ from $F,A$, then a bit from $F,C'$ by a **new** field. Repeat this two-stage trial independently, including a new $C'$ each time, to the first match at $N_1$. Do not keep the original endpoint $A$ in the second conditioning. With $H_k=\sum_{j=1}^k 1/j$ and $H_0=0$,
$$
 N (H_{N_0-1}-H_{N_1-1})
$$
has expectation $J$. Indeed the respective success probabilities are $p_W$ and $(Kf_W)(A)$. For geometric waiting time of parameter $v$ the expected harmonic sum is $\sum_{j\ge1}(1-v)^j/j=-\log v$. See Bas van Opheusden, Luigi Acerbi and Wei Ji Ma, [inverse binomial sampling, (14) and pp. 12–13](https://www.cns.nyu.edu/malab/static/files/publications/2020%20Van%20Opheusden%20Acerbi%20Ma.pdf#page=8).

Conditionally on $F$ alone, both mean trial counts are at most two by (2) and summation over children. As $H_{k-1}^2\le C k$ the estimator has second moment $O(N^2)$. The mean number of fields per such estimate is at most seven, including the original one. At accuracy $\epsilon$ and failure probability $\zeta$, $O(N^2/(\zeta\epsilon^2))$ independent repetitions suffice by Chebyshev. Small conditional probabilities can make the trial count large for individual $F,A,W$. To estimate the exact signed difference use instead the four log probabilities for $W$ conditional on neither, each, or both endpoints with prefix $F$. Each inverse trial count has mean at most two after averaging over its observed data. All four terms need fresh continuations.

A restricted chart can be sampled at constant expected proposal count by the uniform rectangle and rejection with density $(1+|x|^2)^{-2}$ in cube coordinates, between $1/16$ and one. This is the square root of the determinant of $(1+|x|^2)^{-1}I-(1+|x|^2)^{-2}xx^\top$ on this chart. Incomplete chart tags use the equal chart masses by Haar symmetry. Thus in [SC56 §2](cost56.md)'s local operation model all these Wilson draws have expected cost $O((u+b+1)V)\exp(69\beta V)$ each, uniformly in the realized restrictions and fixed pins. The bisection proof uses only product reference laws at singletons, at most $24a^3$ omitted faces at longest side $a$, and $\sum a^3\le (27/19)s^3$ on any branch, with $48\cdot27/19<69$. This prices the independent restarts. No efficient physical simulation follows.

## 4. The physical thresholds and adverse tests

It suffices to prove on [AP118 §1](packing118.md)'s one calibrated sequence
$$
  J_d\le S^{\delta+o(1)},\qquad
  \limsup J_{T/2}<\log 2.                                         \tag{5}
$$
Use (3)–(4) at the indicated precision. This gives the two heat inequalities and, taking the early cap $n\ge\max(2,J_d+e)$ of order $S^{\delta+o(1)}$, the [NR118](net118.md) margins. With AP118's other hypotheses and its allowed range of $\delta$, the conclusion would be a simple vacuum and edge $(3-\delta)/C$ on the entire matched buffered completion of bounded raw second-norm families. After matching, every further physical delay $t$ contracts the centered norm by at most $\exp[-(3-\delta)t/C]$, uniformly after arbitrary earlier waits, by spectral calculus. Nontriviality uses the moving reading and identification with an interacting continuum theory remains separate.

* On a massive Gaussian oscillator circle write $\rho_j=1/\cosh(u\omega_j/m)$ as in NR118. Each standardized endpoint pair given the midpoints is $\sqrt{\rho_j}L_j$ plus independent errors of variance $1-\rho_j$, with $L_j$ the standardized conditional mean, standard normal. This follows by the Gaussian bridge reflection and total covariance. Reveal the independent $L_j$ by successive conditional median splits on each coordinate. Conditional on a prefix the relevant coordinate is a standard normal restricted to an interval. For a split on this coordinate $\alpha_F\le \rho_j E g^2$. Indeed on functions of that coordinate's endpoint alone, Gaussian differentiation of $v(l)=E[h(A_j)\mid L_j=l]$ gives $|v'|^2\le\rho_j \operatorname{Var}(h(A_j)\mid l)/(1-\rho_j)$ by Cauchy. The interval normal has Poincaré constant at most one. To see this on a finite interval solve $w''-xw'=v-Ev$ with zero endpoint derivatives by integrating against the normal density. Squaring and integrating gives $E(v-Ev)^2=E[(w'')^2+(w')^2]$. Also $E(v-Ev)^2=-Ev'w'$ by parts. Approximation covers unbounded intervals and bounded tests. Total variance now gives $\operatorname{Var}v\le \rho_j\operatorname{Var}h$. Other modes stay independent and $g$ uses only this one. For a fair split $E g^2\le2 I_F(W;A)$ by the binary entropy inequality. Hence the entire sum costs at most
$$
                 2\sum_j\rho_j I(L_j;A_j)
                     =-\sum_j \rho_j \log(1-\rho_j).
$$
  There is no factor for the number of bits. The remainder vanishes as the median bits resolve each coordinate at fixed finite cutoff, since $I(A;C'\mid F)\le I(A;L\mid F)$ and the latter tends to zero by the information chain rule and convergence under refining partitions. Any unused midpoint contrasts add zero. Thus mass $M>3/C$ gives vanishing scores on both periods by the momentum sum in [BD117 §3](band117.md). With the zero mode removed at mass zero, a shell of order $(S/\log S)^3$ bounded-exponent modes gives that order of lower bound already for $\log Z_{2d}$. This violates the early test.
* For a reversible binary reset $R=\lambda I+(1-\lambda)\psi\psi^\top$ with unit positive $\psi$, take $\lambda=e^{-E/m}$ and $\psi_1^2=o(\lambda^{2u})$, $\lambda^{2u}\to0$. The extra heat is $\lambda^{2u}$. A rare midpoint bit $W$ read first has $p_1\sim\lambda^{2u}$. The joint probability that a specified endpoint and that midpoint are both rare is $K_{u/2}(1,1)K_{3u/2}(1,1)/Z_{2u}\sim\lambda^{2u}$. Two opposite endpoints are likewise both rare with probability asymptotic to $\lambda^{2u}$. Standardized rare indicators therefore agree in second norm up to $o(1)$, giving $\alpha_F\to1$ at the root. The unweighted overlap alone loses the strict late margin. The full $J$ for both binary midpoints is at most their entropy, hence vanishes. For a collapsing rate $E=S^{-2}$ the late heat tends to two and (3) prevents the margin irrespective of how rare the stationary bit was.

The physical task left by (5) is to control the sum before the fine rounds. Specifically, bound the squared conditional predictions $E[(Dg)^2]$ averaged over the **same** prefix, keeping $B_F$ itself on rare or nearly readable splits. On any set of nodes one can retain the signed subtraction in (1). Neither a bound on the accuracy of the final midpoint chart nor the cost of drawing a posterior implies the size of this sum.

## 5. Sources and finite checks

I used [the earlier reading](reading-openai.md), [TP117 §4](tensor117.md) and [PT118 §5](tensors118.md), reread the five cited primary steps in PT118 and read the following continuations directly in the original OpenAI LaTeX at d8a83e95f2784780115951f4e26343f0de305676 through the GitHub connector. No mirror was needed for any of these five. These are comparisons of methods, with no claim of verifying the manuscripts.

* [Euclidean geometry, width.tex 400–455](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/Euclidean-geometry-in-the-asymptotic-spectrum-of-tensors-November-24-2026/build/width.tex#L400-L455). Taylor expansion of the width exponent for each type in a fixed finite menu charges the rounded width and amplification in the same ratio. A strict exponent margin is used to pay separately for control and tag copying. In §3 the trial cost and the work to produce a trial also require separate bounds. No width discount for fresh fields enters.
* [Arithmetic tensor geometry, main.tex 3307–3383](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/Arithmetic-tensor-geometry-December-11-2026/build/main.tex#L3307-L3383). In the estimate after a fixed number of blocks, each new load has a bounded list of contributors, each with bounded multiplicity of reuse. Cauchy then charges the squared excess over a threshold to the initial excesses. Importing the corresponding bounded-use premise here would be wrong. The same cell can require arbitrarily many independent continuations. The reciprocal inequality (2) controls the mean of those waiting times under the actual distribution.
* [Adelic comparison, main.tex 14405–14465](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/Adelic-comparison-for-tensors-and-Hodge-filtrations-December-11-2026/build/main.tex#L14405-L14465). The upper bound for linear digit readings packs disjoint translates of a sum of two difference boxes. Enlarged boxes give a common statistic with bounded conditional ambiguity. Counting the joint fibers bounds mutual information by its entropy up to a bounded error. In §1 the corresponding common variable is the exact pair of midpoint rows. Paying their entropy would discard the second prediction and even a fixed additive constant matters at the late test.
* [Simultaneous comparison, main.tex 4929–5159](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/Simultaneous-adelic-comparison-and-arithmetic-tensor-geometry-December-14-2026/build/main.tex#L4929-L5159). The one-cut proof first fixes an odd modulus and then places the steep tap. For a uniform centered lift only the forbidden end strip of length equal to the coordinate magnitude produces a carry. Recording the event before its sign gives the $O(L e^{-L})$ entropy charge. The reduction common to all target homomorphisms is taken after constructing integral representatives. In (1) the entropy charge for rare bits precedes replication, with actual posterior probabilities in place of equal counts.
* [Dedekind zeta application, main.tex 7485–7541](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/The-extended-Riemann-hypothesis-for-Dedekind-zeta-functions-December-11-2026/build/main.tex#L7485-L7541). After division at the final place, the first two precision blocks are summably small while the last is paid by a geometric sum and a separate lattice-point bound for the residual. Removing the final copies leaves the earlier independent factors in place, allowing two nonnegative losses to be bounded individually. Here (4) pays the precision tail, and the residual from the tilted law in (1) must retain its sign. These mechanisms provide no Wilson estimate in the intervening scales.

Main code and open PR searches used “midpoint prediction”, “posterior forecast midpoint” and “conditional replica”. No main matches were returned. The last PR query also returned #10128 and #10114. The Gaussian-replica and inverse-binomial literature search supplied the estimator cited in §3. [The exact finite test](openai119.py) enumerates nonuniform and symmetric normalized two-state circles at two lags. It compares the two derivations of the overlap, verifies (2) and the logarithm arguments in the signed identity, and catches reuse of the forecast or omission of the tilted residual. It also checks the ancestor projections in §6, their case-control sampling path and the error from using an ancestor law at a descendant. Revealing first whether the two symmetric middle signs agree gives zero root score with strictly negative signed loss. This measures no Wilson integral. No priority or independent check is claimed.

## 6. A finite test using one endpoint only

One can pay the unknown two-endpoint overlaps in (1) using only **one-endpoint** forecasts with nested prefixes. Keep the tree of §2 but take $b=\lceil(44+B)\log_2 m\rceil$, $B>0$. Write $\pi_F=P(F)$, $\mu_F=P(A\in\cdot\mid F)$, $g_F=g$ at that split, $b_F=\int g_F^2\,d\mu_F\le1$. Write $F\preceq H$ when $H$ extends $F$, including equality. For any set $\mathcal G$ of internal nodes,
$$
 0\le \sum_{F\in\mathcal G}\pi_F\alpha_F
 -\sum_{H\ \mathrm{internal}}\pi_H
       \sum_{F\preceq H,\ F\in\mathcal G}
       \left(\int g_F g_H\,d\mu_H\right)^2
 \le C t_b\sum_{F\in\mathcal G}\pi_F b_F .                          \tag{6}
$$
For each $F$ expand $Dg_F$ on its descendants as a midpoint martingale. Its conditional mean at $F$ is zero. At $H$ the centered unit bit is $(1_{\{W=1\}}-p_1)/\sqrt{p_0p_1}$ using the split at $H$. The projection coefficient is the expectation of $Dg_F$ times that bit under $H$. Conditional on $M$ replace $Dg_F$ by $g_F(A)$ inside this expectation. Then condition on $A,H$ to obtain the integral in (6). Orthogonality leaves only the mean of the conditional variances of $Dg_F$ at terminal leaves. Each such variance is at most $Ct_b$ times $\operatorname{Var}(g_F(A)\mid\mathrm{leaf})$ by §2's bound on $D$ at that leaf. Average and sum to obtain (6).

Take $\mathcal G$ to consist of nodes with both branch probabilities at least $m^{-40}$. All other nodes together cost at most $O(Nm^{-40}\log m)$ by binary entropy in (1). As $t_bN=O(m^{-7/2-2B}\log m)$, the finite sum on the second line of (6), plus $o(1)$, bounds $I(A;C')$ at either period. It suffices to prove (5) for these two sums. This version keeps the same posterior weights in each ancestor reading. A separate sufficient estimate uses the operator on $L^2(\mu_H)$
$$
 L_H=\sum_{F\preceq H,\ F\in\mathcal G}
       |g_F-\mu_H g_F\rangle\langle g_F-\mu_H g_F|.
$$
The inner sum in (6) is at most $b_H\|L_H\|$. The diagonal contribution for $H\in\mathcal G$ is exactly $b_H^2$. A bound on the norms of the individual forecasts need not control the sum.

**Adverse family on ordinary circles.** Let the row be $n$ independent uniform signs under the reference, $n$ odd, and $h$ their majority sign. Use the symmetric positive semidefinite transfer of kernel $1+\lambda h(x)h(y)$, $0<\lambda<1$. Its nonzero eigenvalues are $1,\lambda$. On period $2u$ put $\lambda^{u/2}=r$ for fixed $0<r<1$. Read the two midpoint rows bit by bit in a fixed order. Then
$$
      \log Z_{2u}=\log(1+r^4),\qquad
      \sum_F \pi_F b_F^2=O_r(n^{-1/2}).                           \tag{7}
$$
Indeed the four quarter rows have density proportional to the product of four factors $1+r h(x)h(y)$, bounded above and below by positive constants depending only on $r$. Under the independent reference, at a split in one row with $k$ other signs left unread, write $P_*$ for the probability these signs exactly cancel the earlier partial sum in that row. Flipping the split sign can change its majority only on this event. On integrating the density given the split and prefix, also with the endpoint fixed, the two integrals therefore differ by $O_r(P_*)$. The uniform lower bounds on the integrals give $p_w$ bounded away from zero and $|f_w-p_w|\le C_r P_*$. Thus $b_F^2\le C_r P_*^4$. The largest binomial atom gives $P_*\le C/\sqrt{k+1}$, while its reference expectation is the tie probability on $n-1$ signs, at most $C/\sqrt n$. The true prefix law has bounded density relative to this reference. Sum over both rows and $k$ to get (7). All these nodes eventually pass the branch cutoff. The argument works for a fixed $u$ and for growing $u$ with the indicated choice of $\lambda$. Two independent copies with $(1+r^4)^2>2$ even violate the strict late bound while their diagonal sum vanishes. This example is outside Wilson theory. It tests the removal of cross terms, not the signed Wilson estimate.

The next physical estimate is to bound the ancestor products in (6), or the norms $L_H$ with their actual weights, without replacing the law of a descendant by the law at its ancestor. Many weakly informative earlier bits can add in one common direction. Quantifying that contribution on Wilson remains open.

### Sampling the one-endpoint sum without knowing any probability

Define $v_F=1-p_0^k-p_1^k$ with $k=\lceil m^{42}\rceil$. Multiply every squared term in (6) by $v_F$ and use **all** ancestor slots. For $F\in\mathcal G$ the loss factor is at most $2e^{-m^2}$. All added terms are nonnegative. By (6) and $\alpha_F\le1$ the loss costs at most $2Ne^{-m^2}$. Thus the resulting sum still bounds the information up to $o(1)$, and almost deterministic branches receive little weight.

Choose the bit position uniformly and its prefix from a fresh true law. With $k$ fresh trials from $F$ test whether both children occur. Conditional on $F$ this indicator has mean $v_F$. Independently, for each $w=1,0$ perform the following steps, always sampling a new field subject only to the listed conditions.

1. Draw an endpoint $A$ given $F,W=w$.
2. Draw a terminal leaf $L$ given $F,A$.
3. Draw a fresh endpoint $A'$ given $L$.
4. Draw a bit $W'$ given $F,A'$.

The difference of the two final bits, in order $1$ minus $0$, has mean equal to the whole contribution for that ancestor divided by $\pi_F$, before weighting by $v_F$. Indeed step 2 followed by step 3 uses the reversible transition $Q_{\mathrm{leaf}}$ from an endpoint to a leaf and back under $F$. The difference of the two initial endpoint densities relative to $\mu_F$ is $(f_1-p_1)/(p_0p_1)$. Hence the expectation is
$$
 \langle g_F,Q_{\mathrm{leaf}} g_F\rangle_{\mu_F}
   =E[(E[g_F(A)\mid L])^2\mid F],
$$
exactly the sum of descendant projection squares from (6). The notation $Q_{\mathrm{leaf}}$ here denotes this auxiliary transition, distinct from transfer powers. Multiply by the independent indicator and $N$. Each estimate is bounded in absolute value by $N$ and uses at most $k+9$ exact fields. Therefore $O(N^2/(\zeta\epsilon^2))$ independent repetitions suffice at additive error $\epsilon$ and failure probability $\zeta$. Each field still costs the surface estimate in §3. Imposing even a very improbable child only fixes product chart restrictions in step 1. Retaining the initial sampled bit in step 2 would give the wrong law.
