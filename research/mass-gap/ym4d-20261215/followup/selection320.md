# IS320. How much a diagonal selection can see on the Wilson pins

31 December 2026 UTC. Working argument with [exact finite controls](selection320.py). In [DT320 (1)](diagonal320.md), take the first breakpoint as the primary target. The normalized empirical diagonal is estimated below in total absolute error, which is insufficient by itself to resolve an arbitrarily small excess at the second breakpoint. No independent verification.

Use [SL319 §§1–5](labels319.md) on its entire ordinary isotropic Wilson SU(2) transfer at finite cutoff. Use both spatial half actions, integrated temporal links, probability Haar and the actual Perron normalization. Take even $k\ge2$, $t'=kb$, $W=M^k/\|M^k\|_{\rm HS}$. Use the population table or its symmetrized empirical version. For $p=k,2k$ write
$$
 j_p=pb/2,\quad \mu_p(dx)=R^{j_p}(x,x)dx/Z_{j_p},\qquad
 A_*=Z_{t'/2}/\sqrt{Z_{t'}},\qquad \nu(dx)=Q(x,x)dx/z,\quad
 u_p(x)=\frac{d\mu_p}{d\nu}(x)=\frac{zR^{j_p}(x,x)}{Z_{j_p}Q(x,x)}.
$$
These are ordinary circles at **different periods**, all at the same spatial side. The weights have mean one and $0\le u_p\le z_0=z/Z_{t'}\le z$ by $R^{j_p}\preceq R^l$, also on diagonals by continuity. Define $A_*$ independently of the matrix data. It is at least one.

## Trace norm comparison on the original labels

Set $L=H^{1/2}F$, $D=L^*L$, $Y=\sqrt{Z_b}M$, $S=R^{b/2}$. Suppose
$$
 \|Y-D\|_{\rm HS}+\|LL^*-S\|_{\rm HS}\le e,\qquad
 E=2k e(1+e)^{2k-2}(\sqrt{Z_b}+e)\le1/2.
$$
SL319 §2 bounds the RMS of that sum by $4z/\sqrt r$, with the additional $\sqrt{Z_b}\,r/\sqrt n$ for $n$ independent empirical validations by (9). This proof uses the bound on the sum, since an arbitrary spectral isometry may rotate the label coordinates. Then
$$
 \sum_i |(W^2)_{ii}-u_{2k}(t_i)/r|\le 2E,\qquad
 \sum_i |W_{ii}/A_*-u_k(t_i)/r|\le 4E.                              \tag{a}
$$
Indeed every operator $Y,D,LL^*,S$ has norm at most $1+e$ and Hilbert–Schmidt norm at most $\sqrt{Z_b}+e$. Telescope $Y^p-D^p$ in trace norm, using the difference and one other factor in Hilbert–Schmidt norm. For $D^p-L^*S^{p-1}L$, telescope inside the two outer factors and use
$\|L^*XL\|_1\le\|LL^*\|_{\rm HS}\|X\|_{\rm HS}$ by Schatten Hölder. Together these give
$$
 \|Y^p-L^*S^{p-1}L\|_1\le E .
$$
Similarly $|\operatorname{Tr}Y^p-Z_{j_p}|\le E$ by telescoping and $\operatorname{Tr}D^p=\operatorname{Tr}(LL^*)^p$. The comparison diagonal is exactly $Z_{j_p}u_p(t_i)/r$ by composition of the columns. The sum of absolute diagonal errors is at most the trace norm error. Divide first by $Z_{j_p}$. Passing from $Y^{2k}/Z_{t'}$ to $W^2$ costs at most $E$ more in first norm by positivity. Passing from $Y^k/Z_{t'/2}$ to $W/A_*$ multiplies by $(Z_{t'}/\operatorname{Tr}Y^{2k})^{1/2}$, differing from one by at most $2E$ on a positive matrix of trace at most $1+E$. This proves (a) simultaneously for all coordinate selections, including selections made after seeing the entire matrix.

For example, with any fixed $c\ge0$, on this event the positive-part sum
$\sum_i[(W^2)_{ii}-c W_{ii}/A_*]_+$ differs by at most $(2+4c)E$ from $r^{-1}\sum_i[u_{2k}(t_i)-c u_k(t_i)]_+$. The latter has mean $\int (d\mu_{2k}-c\,d\mu_k)_+$ and variance at most $z_0/r$, since each positive part is at most $u_{2k}$. In particular this applies at $c=dA_*$ for deterministic $d$, including one fixed threshold tuned to the desired purity. Even if $A_*$ grows, $A_*\le z$ and $zE=o(1)$ at the scales of SL319 §4 with $e=e^{-h}$ and $k=O(m)$.

## A bound on local and adaptive selection

Let $O_i=O_i(t_i)$ be prescribed observations of individual pins, with standard Borel ranges. They need not be identical. Use total variation as supremum over events, and put
$$
 \delta=\frac1r\sum_i d_{\rm TV}\big((O_i)_*\mu_{2k},(O_i)_*\mu_k\big).
$$
A selector may see the entire list $O=(O_i)_i$, use random coins, and obtain additional information about all pins. Write its final vector as $J\in[0,1]^r$, and charge
$I=I(J;(t_i)_i\mid O)$ in nats. In particular a single message choosing from $N$ possible decisions given $O$ and independent public coins costs at most $\log N$, even when the message depends on the full table. Public randomness here is independent of the pins prior to choosing that message. Put
$$
 m_0=\sum_i J_i(W^2)_{ii},\qquad a_0=\sum_i J_i W_{ii}.
$$
Write $\gamma$ for an upper bound on failure probability of the event in (a), using deterministic $e,E$. Then
$$
 \mathbb E[(m_0-a_0/A_*-\delta)_+]
 \le 6E+\gamma+\sqrt{z_0/r}(1+\sqrt{I+\log2}).       \tag{b}
$$
The expectation includes the selection and any additional randomness. There is no bound on the complexity of the decision as a function of the observed list.

To prove this let $U_i=u_{2k}(t_i)-u_k(t_i)$, $v_i=E[U_i\mid O_i]$. The mean of $(v_i)_+$ is the projected total variation by conditional expectation of the two densities. The independent average of $(v_i)_+$ has mean $\delta$ and variance at most $z_0/r$ by $(v_i)_+\le E[u_{2k}\mid O_i]$. Write $B'=1_{\{\sum_i J_i U_i>r\delta\}}$, $J'=B'J$, $I_i=I(J'_i;t_i\mid O)$. Conditional independence of the pins gives
$$
 \sum_i I_i\le\sum_i I(J';t_i\mid O,t_1,\ldots,t_{i-1})
 =I(J';(t_i)_i\mid O)\le I+\log2 .
$$
Indeed adjoining earlier pins to the observation $J'$ can only increase the information on $t_i$, and by conditional independence those earlier pins alone contribute zero. On conditioning on $O,t_i$ the change in the mean of $J'_i$ compared with conditioning on $O$ alone is at most the total variation of the two conditional laws of $J'_i$. Its expected square is at most $I_i/2$. For the constant, projecting relative entropy onto an event decreases it by Jensen. Binary relative entropy as a function of its first probability has second derivative $1/[p(1-p)]\ge4$ and vanishes to second order at equality, giving twice the squared probability difference. Take the supremum over events. Therefore
$$
 E[J'_i(U_i-v_i)]\le\sqrt{E[U_i^2]I_i/2}\le\sqrt{z_0 I_i}.
$$
Here $E[U_i^2]\le z_0 E[u_{2k}+u_k]=2z_0$. Also $\sum J'_i v_i-rB'\delta\le(\sum (v_i)_+-r\delta)_+$. Summing, dividing by $r$ and using Cauchy proves (b) after adding the $6E$ error from (a) on the good event and using $m_0\le1$ on its complement. The flag charges the positive part even for an oracle allowed to see all pin data.

For every $d\ge0$ there is a deterministic inequality
$$
 m_0-da_0\le (1-dA_*)_++(m_0-a_0/A_*)_+.                           \tag{c}
$$
For $dA_*\le1$ expand in $m_0$ and $m_0-a_0/A_*$ with weights $1-dA_*,dA_*$. Otherwise use $a_0\ge0$. The bound even allows choosing $d$ after selection. The full selector attains the first term up to $O(E)$ for $dA_*\le1$ since $\operatorname{Tr} W/A_*=1+O(E)$, and the empty one attains zero. For the original (13) write $F(m,a)=[m^4-(a^2-m^2)^2/2]_+$. Then
$$
 F(m_0,a_0)\le F(1,A_*)+7(m_0-a_0/A_*)_+ .
$$
Indeed at $m'=\min(m_0,a_0/A_*)$ the value is at most $F(m',A_*m')=(m')^4 F(1,A_*)$. The positive region has $a_0^2\le(1+\sqrt2)m^2$ and derivative $2m(m^2+a_0^2)\le7$ for $0\le m\le1$. Thus a nonvanishing improvement in either test requires real distinguishability of the two physical row laws or sufficient extra information from the individual pins.

## The two actual Wilson circles

Assume $\beta\asymp\log m$, $s=2t$, $t/m\to B_*>0$, $t'=kb\sim t$, taking $8\mid s$ and periods $t'/2,t'$ divisible by eight for the cited reflection inputs (choose $k$ a multiple of four at $b=4l+4$). Set $B=\lfloor\beta^{1/29}\rfloor$. On the local inputs of [LL247 §§3–5](local247.md), for observations of any $n_0$ prescribed spatial links or all links of a prescribed spatial box of side $a$, respectively, at arbitrary specified locations for each pin,
$$
 \delta\le C n_0^{9/2}/B^2,\qquad \delta\le C a^2/B^2 .             \tag{d}
$$
The same proof gives $C\sqrt{h_0}a^2/B^2$ for $h_0$ such boxes with centers separated by at least $5B$ in maximum norm and $a\le B/100$. No stationarity limit or bound on the thermal heat is used for (d).

Here is the period check. Do **not** invoke LL247 (1) for these finite thermal laws. Restore the temporal links. Both laws have the ordinary Wilson specification in disjoint four-boxes of side between $B$ and $2B$, and the same two local inputs as LL247 (3). Translation invariance and [DA33.1](divergence33.md) give mean cell action at most $9/2+O(B^{-4})$, using the total six-orientation action per site. The twist-free single-face exponential estimate of [CE287 (1)](critic287cube.md) gives $O(\beta^{-30})$ tails at sufficiently large multiples of $\log\beta$. Both periods and all three sides exceed the box scales. In LL247 §§3–4 the small-chart comparison and conditional Gaussian mean estimate then give expected squared harmonic shift at each face at depth $l_0$ of order $O(l_0^{-4})$ on good exteriors, and exceptional mass $O(\beta^{-24})$ per occupied box. There is no tilt to shift back. Use exactly the same deterministic boxes, forests and centered Dirichlet curl laws for both periods. As in LL247 §5, for $n_0\le B^{4/9}$ choose the grid shift keeping the observed endpoints at depth $\gtrsim B/n_0$. Loop fillings of first norm $O(n_0^2)$ and bounded inverse covariance cost $O(n_0^9/B^4)$ in squared Hellinger distance to the common law. For a dense box the cutoff primitive on its concentric four-box gives $O(a^4/B^4)$. For separated boxes the conditional fillings are independent given the common exterior within each experiment. Squared Hellinger errors add before marginalizing that exterior. The orbit comparison lifts to raw links by common independent Haar vertex gauges, since the laws are gauge invariant and the compact group acts transitively on each orbit. The triangle inequality and $d_{\rm TV}\le\mathsf H$ prove (d), with trivial bounds outside the useful ranges.

Consequently for $n_0=o(B^{4/9})$, $a=o(B)$ or $h_0 a^4=o(B^4)$ respectively, no selection using the whole observed list plus $I=o(r/z_0)$ nats improves either diagonal lower by a fixed amount with nonvanishing probability at the SL319 scales. The assertion includes all measurable computations on these observations, even of extremely rare events. It concerns access to individual pin data. It places no restriction on a proof controlling the complete powered diagonal, or a selector accessing global row information.

## A competition among ordinary pins that uses no calibrated likelihood

For $0<d\le1$ let $c=dA_*$, $P=\mu_{2k}$, $Q_0=\mu_k$, and $\mathcal E_c=\int(dP-c\,dQ_0)_+$. Hide a single period-$t'$ pin at a uniformly chosen index among $n-1$ independent period-$t'/2$ pins. All $n$ rows are independent given the index. From the shuffled list name $j$ indices, $0\le j\le n$. Write $H_{n,j}$ for the optimal probability of including the hidden index. **Any** rule using the observed rows gives a lower bound by its own success probability. The optimal rule ranks the ratios $T^{t'}(x,x)/T^{t'/2}(x,x)$ in decreasing order, with arbitrary tie breaking, since the missing normalization is the same for every index. Put $X=dP/dQ_0$ and $\alpha=Q_0(X>c)$. Then
$$
 0\le \mathcal E_c-\max_{0\le j\le n}(H_{n,j}-cj/n)
 \le A_*\sqrt{\alpha(1-\alpha)/n+1/(4n^2)}
 \le \sqrt{A_*/(dn)+A_*^2/(4n^2)} .                            \tag{e}
$$
Thus $n\asymp A_*$ with a sufficiently large constant depending on the fixed slack and $d$ suffices. There is no need for an absolute threshold on any individual row or a common lower bound on stationary overlaps. An upper on $A_*$ is still needed for a valid lower after paying $cj/n$.

Indeed under $n$ independent $Q_0$ draws, write $X_{(i)}$ for the decreasing rearrangement of their scores. Changing measure at the one hidden index gives $H_{n,j}=n^{-1}E\sum_{i\le j}X_{(i)}$. Optimizing the count **inside that expectation** after subtracting $cj/n$ gives $\mathcal E_c$ exactly. This is the expectation under the reference product $Q_0^{\otimes n}$, not a random count charged under the hidden-index law. To bound the loss from choosing the count in advance, note $0\le X\le Z_{t'/2}/Z_{t'}=A_*/\sqrt{Z_{t'}}\le A_*$ by diagonal monotonicity, and $c\le A_*$. If $K$ scores exceed $c$, selecting the nearest integer to $n\alpha$ instead costs at most $A_*|K-j|/n$. Use the binomial variance and $\alpha\le1/c$. With a fresh independent list for each validation, the validation success has variance at most $1/4$ per list. Repeating the decision on one common list gives no independent validation. If every pin is a copy of the same row, the index is unobservable when the row is drawn independently of it.

This work changes the comparison from a calibrated local likelihood to a bounded classification task on physical circles. The score of **any** proposed classifier using the same coarsening $O$ of each row satisfies
$$
 H_{n,j}(O)\le j/n+d_{\rm TV}(O_*P,O_*Q_0).
$$
Replace the hidden row by one more independent $Q_0$ row conditionally on its index. The remaining law is unchanged, and the index in the replacement experiment is independent uniform. In particular no number of competitors rescues the small regions in (d). The claim is specific to one cold index. Repeating independent cold draws with the same unknown index is a different experiment.

The order in (e) is necessary for this **fixed-count** method even on gapped positive transfers. Take a diagonal top $1$ and $N$ levels $N^{-4/(3t')}$, adding the same strictly positive perturbation and dividing by the top as in the order test below. For $t'\to\infty$, $N\to\infty$, $Z_{t'/2}\sim N^{1/3}$, $Z_{t'}\to1$, $A_*\sim N^{1/3}$, and purity tends to one. The first state alone gives $\mathcal E_c\ge1-d-o(1)$, since its normalized diagonal weights are asymptotic to $1$ at $t'$ and $1/Z_{t'/2}$ at $t'/2$. But if $n=o(A_*)$ and $0<d<1$ is fixed, every positive $j$ costs more than one, so the best net value is zero. In the opposite direction a collapsing sign has almost identical normalized pin laws and prevents a ranking gain for every $n$.

The remaining positive target is a global rule whose success exceeds the required lower **after** paying $cj/n$ on the true Wilson circles. No such success probability follows from symmetry of the experiment.

## Sharp order and physical controls

The order $r/z_0$ cannot be improved for general strictly positive transfer kernels. Take $t'=kb\to\infty$, $b=4l+4$ with even $l$ and even $k\to\infty$. Let $N\to\infty$ satisfy $\log N=o(t'/l)$. On $N+21$ states start with the diagonal entries
$$
 1,\quad (3/100)^{2/t'}\quad(20\text{ times}),\quad
 e^{-1/l}\quad(N\text{ times}).
$$
Add $(Nt')^{-3}$ times the orthogonal projection onto the constant unit vector and divide by the new top. This is strictly positive and positive definite. Its distance from the diagonal in operator norm is at most $2(Nt')^{-3}$, hence the trace-norm errors for all powers through $t'$ are at most $2(N+21)t'(Nt')^{-3}=o(1)$ by telescoping. Thus $z\sim N/e_{\rm Euler}$, $Z_{t'/2}\to1.6$ and $Z_{t'}\to1.018$. Take $r$ so large that $r/z\to\infty$ and (a) holds with errors tending to zero in probability, possible by SL319. With no observations the full selector gives limit $1-1.6d/\sqrt{1.018}$ for $m_0-da_0$. Retaining only labels with the first state as pin instead gives $1/1.018-d/\sqrt{1.018}$ by (a) and variance $O(z/r)$ of each weighted mean. At $d\in[.32,.33]$ this is above $.65$ while the full value is below $.50$. In (13) the selected value exceeds $.92$ and the full lower is zero. No fast-state label contributes positive limiting mass in either diagonal including under arbitrary subsetting, by nonnegativity and Markov's inequality.

With high probability at most $50r/z$ indices have pins among the first 21 states, by the independent binomial count with mean $(21+o(1))r/z$. Prepare $\lceil 2^{60r/z}\rceil$ independent fair binary vectors of length $r$ before seeing the pins. Each matches the desired keep/drop decision on all those indices with probability at least $2^{-50r/z}$ conditional on the pins on that event. The conditional probability that none works is at most $\exp(-2^{10r/z})$. Send the index of a successful vector, using any index on failure. The message costs $O(r/z)=O(r/z_0)$ nats and recovers the improvement. This is an order test on positive controls, with no assertion that any such coding scheme works for Wilson fields.

A second control uses $R=vv^*+\rho(I-vv^*)$ in two dimensions with $v=(\sqrt p,\sqrt{1-p})$ and $0<p<1$. Put $x=\rho^{t'/2}$. The diagonal at the first coordinate of $R^{t'/2}/\sqrt{1+x^2}$ is $(p+(1-p)x)/\sqrt{1+x^2}$ and that of $R^{t'}/(1+x^2)$ is $(p+(1-p)x^2)/(1+x^2)$. Reverse $p,1-p$ at the other coordinate. As $x\to1$, the two normalized row laws converge to the same uniform law even when $p$ tends to zero arbitrarily fast. Purity tends to $1/2$. As $x\to0$ purity tends to one, again without distinguishability of the row laws. Thus the absence of diagonal improvement alone supplies no loss. For independent replicated systems $A_*$ multiplies, the laws tensorize and $z_0$ multiplies. A single frozen list or repeated use of the same pins gives no new independent pin count. At $q$ independent copies of a fixed observed row law, squared Hellinger distance grows at most $q$-fold by multiplication of affinities. The observations in (d) stay indistinguishable while $q$ times their squared Hellinger upper tends to zero.

## Scope of the reading

Continued [the earlier tensor reading](reading-openai.md). These are comparisons of methods. The proof uses no theorem on number fields.

* In [OpenAI's Euclidean geometry, lines 45–130](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/Euclidean-geometry-in-the-asymptotic-spectrum-of-tensors-November-24-2026/build/intro.tex#L45-L130) a common label and three separate edge labels have different costs. In [arithmetic geometry, lines 432–533](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/Arithmetic-tensor-geometry-December-11-2026/build/main.tex#L432-L533) one block survives squared error before a divisible minor is used. [Its code formula](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/Arithmetic-tensor-geometry-December-11-2026/build/main.tex#L6991-L7075) treats abelian subgroup support. In our order test one common message records simultaneous decisions at the rare positions without identifying those positions. An exact support price is blind to how rare they are. In (a) retaining the outside factors permits an estimate on every selected block at once. No divisibility of real Wilson weights is available.
* [Adelic comparison, 365–469](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/Adelic-comparison-for-tensors-and-Hodge-filtrations-December-11-2026/build/main.tex#L365-L469) bounds the total expected local losses by a height. [Its transitivity argument](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/Adelic-comparison-for-tensors-and-Hodge-filtrations-December-11-2026/build/main.tex#L560-L690) fixes the outer blocks before selecting inner errors and coarsenings. [Simultaneous comparison](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/Simultaneous-adelic-comparison-and-arithmetic-tensor-geometry-December-14-2026/build/main.tex#L910-L1022) keeps the normalized entries when changing the placement of a contraction. Here the common information cost has a precise replacement in the chain inequality above. It would be invalid with repeated copies of one pin treated as independent. Neither an arithmetic height nor an expectation over places is assumed for the Wilson ensemble.
* [OpenAI's Dedekind zeta manuscript, 5805–5875](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/The-extended-Riemann-hypothesis-for-Dedekind-zeta-functions-December-11-2026/build/main.tex#L5805-L5875) charges possible locations of rare activations, then [6030–6170](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/The-extended-Riemann-hypothesis-for-Dedekind-zeta-functions-December-11-2026/build/main.tex#L6030-L6170) uses the same near-optimal sector at all places, choosing the minimizing clause after lowering and a maximizing facet before it. Here a full specification of the rare positions could cost order $(r/z)\log z$ nats. The matching argument shows why that cost cannot be claimed for selection alone. The conditional information estimate in (b) is related to [Daniel Russo and James Zou, Appendix B.A, proof of Proposition 1](https://arxiv.org/pdf/1511.05219#page=12), which compares a selected statistic's conditional law with its unselected marginal by relative entropy and an exponential moment. The conditional and positive-part costs here were derived above.
* A separate search for a weak-coupling four-dimensional Wilson input included [Mir Faizal and Arshid Shabir, §10.2 around (10.56)–(10.57)](https://arxiv.org/pdf/2606.19362#page=122). In that passage the scale is $\mu_k=\mu_0 b^{-k}$, $b>1$, and $g_k\downarrow0$ is compared to a positive continuous solution of $dg/d\log\mu=-\beta_0 g^3+O(g^5)$, $\beta_0>0$. Such a solution staying small eventually has $dg/dk\ge(\log b)\beta_0 g^3/2>0$ at this scale, so cannot have ratio tending to one with those $g_k$. A comparison restricted to compact subsets away from zero, also mentioned there, would not establish this identification along the sequence approaching zero. No claim about a repaired argument or the whole manuscript. This proposed identification was not imported.

## Decision

At the compact aspect use the two independent thermal laws for a global decision in (e), with the full charge $cj/n$. At an exact period $t'=t$, set $d=d_*$ from DT320 at $.79$ and require success minus this charge to exceed $c_*$. More generally use $t'\le t$ and monotonicity of purity. This targets the full spectrum through DT320, SD311 and UD311 on their stated inputs. Retire efforts to gain a fixed margin by ranking the local patches in (d) alone. The vanishing bound on those patches still permits global slow states, including a collapsing sign that passes the GA30 log budget. The massless oscillator comparison fails the required compact bound as in DT320 §4. The global advantage, the physical contraction after arbitrary waits, total interacting matching and uniqueness remain open.

