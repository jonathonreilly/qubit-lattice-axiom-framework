# CG284. The sampling threshold for a whole Wilson circle

30 December 2026 UTC. Working deduction on [PA283 (1)](pair283.md), [EX283 (1)–(5)](exterior283.md) and [AS283 (6)](assign283.md). [Finite checks](clip284.py). Same family, separate contexts. No empirical input or independent verification.

## 1. One cloud, unequal times

Use ordinary isotropic four-dimensional pure SU(2) with probability Haar, cost $\beta(1-\operatorname{Tr}U_p/2)$ per positive face, temporal links integrated and both spatial half weights in $T$. Take either AS283 geometry at $\beta\sim (11/(3\pi^2))\log m$ with spatial side $s$, $V=s^3$ and even period $M$. Either $s=2M$, $M/m\to A_0>0$ finite, or $L=s/m\to\infty$, $M/m\sim C_*\log L$ with $C_*>0$. Write
$$
 R=T/\|T\|,\qquad Z_d=\operatorname{Tr}R^d,\qquad I_d=\operatorname{Tr}T^d,
 \qquad p(x)^2=T^B(x,x)/I_B,\qquad \mu(dx)=p(x)^2 dx.
$$
Use the even auxiliary period $B$ and decreasing $D_d$ of PA283 with $0<u<v<1/44$. Set $A_d=VD_d$, $W_d=V/d^3$, $a_d(x,y)=R^d(x,y)/(p(x)p(y))$. Here $A_d\asymp W_d$ for all positive integer $d$ by PA283. Use the score
$$
 \bar a_d=T^d/(I_B^{d/B} p p)=Z_B^{-d/B}a_d.
$$
On a list of $k$ steps $1\le b_i\le\beta^u$ summing to $M$, write $W_0=\max_i W_{b_i}$, $W_*=\min_i W_{b_i}$ and $A=\max_i A_{b_i}$. In particular $\log M=o(W_*)$ and $\log Z_B=o(W_*)$ by EX283 §3. In the clipped version set
$$
 K_d=a_d\,1_{|\log\bar a_d-A_d|\le\eta W_d}.
$$
This mask with fixed $\eta>0$ contains the EX283 mask with half the tolerance for all $d\le\beta^u$ eventually. All estimates of absolute trace error use the **original** divisions in $a_d$.

For a nonempty subset $S$ of the $k$ time positions, let $d$ run over successive forward gaps in $S$, measured in lattice steps, including the wrap. A singleton has gap $M$. Put
$$
 \Gamma=\max_{S\ne\varnothing}\frac{\sum_{d\text{ in }S} A_d}{|S|},
 \qquad A/2\le\Gamma\le A.                                          \tag{1}
$$
The two ends of a shortest step give the lower bound. Identical steps give $\Gamma=A$. One shortest step of length one with every other step tending uniformly to infinity gives $\Gamma=A/2+o(A)$. For a repeated list $(b,b,2b,2b)$ with $b\to\infty$ and $2b\le\beta^u$, (1) gives $\Gamma/A\to43/64$. By the repetition argument of §4 it suffices to check the fifteen nonempty subsets of one list with weights $d^{-3}$ in units of $b$, using PA283 (1). The maximizing gaps are $(1,1,4)$. Counting only the original adjacencies would give $2/3$.

Draw one cloud of $n$ independent $\mu$ rows. Average the cyclic product of the $k$ kernels over ordered **distinct** sample indices with denominator $(n)_k=n(n-1)\cdots(n-k+1)$. Set the result to zero for $n<k$. Denote the estimator by $U$, with either $a$ or $K$ at all the steps. For fixed $\epsilon,\eta>0$, some $c>0$ and all sufficiently large $m$,
$$
 \begin{array}{ll}
 \log n\ge\Gamma+\epsilon W_0:&
    \Pr(|U-Z_M|>e^{-cW_*})\le e^{-cW_*},\\
 \log n\le\Gamma-\epsilon W_0:&
    \Pr(U>e^{-cW_0})\le e^{-cW_0}.
 \end{array}                                                         \tag{2}
$$
For the uncut estimator the upper line permits $W_0$ in both places. For $n\ge k$ the uncut average is unbiased by independence, so (2) permits a positive unbiased estimator of the whole heat to be exponentially small with high probability. The lower line concerns this sampling rule only.

## 2. Proof by conditioning on the shared positions

Choose $0<\theta<\epsilon/100$. Let $d_0$ be the least even integer at least $C\min_i b_i$, with $C$ sufficiently large depending on $\theta$. Then
$$
 \sup_{d>d_0} A_d\le\theta W_0,\qquad \log Z_{d_0}\le\theta W_0
$$
by EX283 (1) at $d_0/2$, reserving an exponent between $u$ and $v$ for the fixed enlargement. In either product impose two extra conditions.

* For all forward gaps $d\le d_0$ between any two positions require $|\log\bar a_d-A_d|\le\theta W_d$.
* At every position require $R^{d_0}(x,x)/p(x)^2\le e^{3\theta W_0}$.

The unnormalized true mass lost is at most $e^{-c_1 W_0}$. Indeed each extra pair test on the full path costs at most $e^{-c'W_d} Z_B$ by the single cut of EX283 §§3–4 with half tolerance. Here $W_d\gtrsim_C W_0$. The second test loses at most $Z_B Z_{d_0}e^{-3\theta W_0}$ per position since $R^M(x,x)\le Z_B p(x)^2$. Sum over at most $k^2+k$ tests. The original $K$ masks themselves lose at most $k e^{-c'_{\eta} W_*} Z_B$. These estimates use a union on a single path.

Let $F$ be the product with the extra conditions, $t=\int F\,d\mu^k\le Z_M$. Fix rows at any $q>0$ distinct positions. Integrating all others costs at most
$$
             \exp\{q(\Gamma+3\theta W_0)\}.                           \tag{3}
$$
Indeed keep just the tests at the fixed positions and their mutual gaps. Each intervening chain integrates to at most $a_d$. For $d\le d_0$ its surviving value is at most $e^{A_d+2\theta W_0}$ by $\log Z_B=o(W_*)$. For $d>d_0$ it is at most $e^{3\theta W_0}$ by spectral Cauchy at $d_0$. This includes $q=1$. Keeping only the originally adjacent tests would miss short gaps made by skipping positions.

Expand the even $h$th power of the centered average, using $F-t$ on each of $h$ circles. An index pattern with $q$ identifications, meaning $hk-q$ distinct indices, has at most $(hk)^{2q}$ possible forms by listing each occurrence after the first and an earlier equal occurrence. Each form gets coefficient at most $2n^{-q}$ if $hk^2/n=o(1)$, by the falling factorial denominator. A circle with only singleton indices makes the expectation zero. Thus surviving patterns have $q\ge h/2$ since at most $2q$ positions carry repeated indices. In each term of the centering expansion integrate the retained circles in reverse order. At each removal (3) applies to its indices also present in earlier retained circles. These charges total at most $q$. Circles without shared labels cost at most $Z_M$, as do replaced factors $t$. Consequently for the average $U_F$,
$$
 E|U_F-t|^h\le 2(2Z_M)^h\sum_{q\ge h/2}
     [(hk)^2 e^{\Gamma+3\theta W_0}/n]^q .                            \tag{4}
$$
For $2\le h\le e^{c_2W_0}$ even with sufficiently small $c_2>0$, this is at most $e^{-c_2 h W_0}$ on the upper side of (2). Removing the extra conditions costs $e^{-c_1W_0}$ in expectation by injectivity. Use Markov and the two deterministic biases to get the upper line.

For the lower line take a maximizing $S$ and $q=|S|$. Every surviving tuple has
$$
 \prod_{d\text{ in } S:\ d\le d_0} a_d\ge e^{q(\Gamma-2\theta W_0)}.
$$
For independent rows at these positions the left side integrates to $Z_M$ if every gap is used, and to at most one otherwise by contraction along disjoint paths in $L^2(\mu)$. Thus the probability that **any** injective choice on $S$ works is at most $n^q Z_M e^{-q(\Gamma-2\theta W_0)}$. Off this event $U_F=0$. Apply Markov to the removed mass as before. This proves (2).

## 3. Ordinary matrix products on the same cloud

There is also an upper at $\log n\ge A+\epsilon W_0$ without the distinct-index requirement. Now take $0<\eta<\epsilon/100$. Use $K_d$ with the further row restriction at both ends
$$
      T^j p/(I_B^{j/B}p)\le e^{\eta W_0}\quad(1\le j\le B).
$$
This costs at most $k B Z_B e^{-2\eta W_0}$ in trace by contraction and diagonal monotonicity. Write $\widetilde K_d$ for the result and $P$ for the product in list order of the $n$ by $n$ matrices $(\widetilde K_d(X_i,X_j)/n)_{ij}$. Then
$$
       \Pr\{|\operatorname{Tr}P-Z_M|>e^{-cW_*}\}
                    \le \exp(-e^{c W_0}) .                            \tag{5}
$$
This holds simultaneously over all admissible lists of period $M$ with the same $W_0,W_*$ after decreasing $c$.

Here is the additional moment argument. A chain of any positive number of steps integrated over its internal rows has row and column integrals at most $H=e^{2\eta W_0}$. For total length $j<B$ use domination by $R^j p/p$ in the integral at a surviving endpoint. For $j\ge B$ the kernel itself is at most $Z_B\le H$ by spectral Cauchy. Every such chain has kernel at most $JH$, $J=e^{A+2\eta W_0}$, by bounding its first factor by $J$ and integrating the rest backwards.

Use (4)'s centered expansion with unrestricted indices, denominator $n^{hk}$ and $t$ the independent product integral. Even a circle with internal identifications is allowed. In one centering term keep just the circles represented by their kernels. Their total identifications are at most $q$. Components without identifications cost at most $Z_M$ each. In a connected component with $q'>0$ identifications let $v'$ denote the number of distinct indices used at least twice. Integrate every singleton chain. This leaves an Eulerian multigraph with $v'\le q'$ vertices and $q'+v'$ edges, including loops. Delete one edge, choosing a chain of lattice length at least $B$ if possible. Deletion leaves the graph connected since each edge lies on a closed walk. Integrate a spanning tree at cost $H^{v'-1}$ by successive leaf removals after bounding each of the remaining $q'$ edges by $JH$. The deleted edge costs $H$ when long. Otherwise $2q' B\ge M$, so its extra factor $J$ is at most $e^{\eta q' W_0}$ eventually. The total cost is at most $\exp[q'(A+8\eta W_0)]$. This proves (4) with $\Gamma+3\theta W_0$ replaced by $A+8\eta W_0$. Use an even $h$ of order $e^{c_2 W_0}$ and Markov. The number of lists is at most $2^M$, absorbed because $\log M=o(W_0)$. The argument does not extend this simultaneous conclusion to the uncut $U$ of (2).

### Reversing an edge

For identical lengths $b$, put $D=A_b$, $W=W_b$ and take $k=M/b$ even. Consider this trace or two independent clouds of size $n$ with the same rectangular matrix $Q=(\widetilde K_b(X_i,Y_j)/n)$ reused in $\operatorname{Tr}(QQ^*)^{k/2}$. Both use the same normalization. For $\log n\le D-\epsilon W$ every nonzero trace is at least $e^{k(\epsilon-\eta)W}$ by one surviving summand. Throughout
$$
            D/2+\epsilon W\le\log n\le D-\epsilon W                   \tag{6}
$$
both traces are nonzero with probability $1-e^{-\Omega(W)}$. This remains true if the extra row restriction is omitted or if the diagonal in the single cloud is removed.

Indeed let $\rho$ be the mass of the retained edge set under $\mu^2$. The true circle pair puts mass $1-o(1)$ on it and has density there at most $Z_B J$ by spectral Cauchy on the return. Hence $\rho\ge(1-o(1))/(Z_B J)$. The largest retained degree with the row restriction in $\mu$ is at most $H e^{-D+\eta W}$ by the row integral bound. Split the single cloud into disjoint halves, or use the two given clouds. The number of edges across them has relative variance at most
$$
             C/(n^2\rho)+ C H e^{-D+\eta W}/(n\rho)
$$
by pairing edges sharing zero, one or two endpoints. This is exponentially small in (6). A single edge admits repeated reversals. Without the row restriction the same lower follows by domination. In contrast, for $\log n<D/2-\epsilon W$ there is no off-diagonal edge with high probability by the first moment, since $\int a_b\,d\mu^2\le1$.

For a finite adverse control take two independent uniform colors on $D=2^{24}$ labels each. Refresh one uniformly chosen coordinate. The heat at $k=120$ is $1+2(D-1)2^{-k}<1+2^{-95}$ by splitting into the constant, the two centered single-coordinate spaces and their centered product. The density kernel is $D/2$ times the number of matching coordinates. For two grids of $n=2^{16}$ samples the cross-edge indicators are pairwise independent by constant conditional degree $1-(1-1/D)^2$. Chebyshev bounds the probability of no edge by $1/500$. One reversal gives at least $(D/(2n))^k=2^{840}$. Yet any compatible distinct-index tuple has weight at least $(D/2)^k$, so a union bound using the true heat gives probability below $2^{-839}$ of even one on a single such cloud.

## 4. Calibrating once, then reusing the entire cloud

The value of (1) is unchanged under any number $j$ of whole repetitions of the list. Repeating a maximizing set proves one inequality. Conversely project any subset of the long circle modulo $M$. Its forward gaps give a balanced multigraph on the base positions, so partition the edges into simple directed cycles by splitting walks at repeated vertices. In each cycle the actual gap out of each vertex is at least the distance to the next vertex of this cycle in cyclic order on the base circle. For loops it is at least $M$. Since $A_d$ decreases, every cycle average is at most $\Gamma$. This proves the reverse inequality.

Choose $r=\lfloor e^{\alpha W_*}\rfloor$ for a sufficiently small fixed $\alpha>0$. On the upper side of (2) use $U_j$ for $j$ whole repetitions from the **same cloud** or on the upper side of (5) use $U_j=\operatorname{Tr}P^j$. For some $c>2\alpha$, with probability at least $1-e^{-cW_*}$,
$$
            \max_{1\le j\le r}|U_j-Z_{jM}|\le e^{-cW_*}.             \tag{7}
$$
Indeed $Z_{jM}\le Z_B$ and the single cut for any omitted block is bounded by $e^{-c'W_d}Z_B$ uniformly, since the remaining power is at least $B$. In §§2–3 replace $k$ by $jk$ in the counts and the mass errors, and $M$ by $jM$ in the chain-length argument. The new factors are bounded by fixed powers of $r$ in the loss estimates and inside the square bracket in (4). Choose $\alpha$ small compared with the fixed exponential margins, then sum over $j$. This argument uses the single-cut bounds, without assuming the hypothesis $\log(jM)=o(W_*)$ of EX283 (5) at exponential $j$.

In particular one can remove the unknown Perron power. Use the same estimators $U'_j$ replacing the weight $a_d$ by $T^d(x,y)/\sqrt{T^B(x,x)T^B(y,y)}$, retaining any specified masks. Thus $U'_j=(\|T\|^M/I_B^k)^j U_j$. On the same event,
$$
             \frac{U'_1}{(U'_r)^{1/r}}=Z_M+O(e^{-\alpha W_*/2}).      \tag{8}
$$
Here $1\le Z_{rM}\le Z_B=e^{o(W_*)}$, so the discarded factor is $1+O((1+\log Z_B)/r)$. The **uncut** distinct-index version needs neither $I_B$ nor row restrictions in evaluating its weights. All versions require ideal draws from the $B$-circle marginal and exact short kernels. The matrix version additionally uses $I_B$ and row tests. One implementation uses $O(B n^2)$ scalar kernel queries, $O(Bn)$ row integrals and $O((k+\log r)n^3)$ arithmetic operations for (8) by repeated squaring, before precision costs. Direct enumeration of distinct indices can cost $O(rk n^{rk})$. Section 5 prices those integrals separately.

**A matrix implementation at the smaller threshold.** On the upper side of (2) split the same cloud deterministically into $rk$ disjoint groups of equal size $N=\lfloor n/(rk)\rfloor$, discarding any remainder. Use only the first $jk$ groups for the $j$th estimator, one group at each time, with denominator $N^{jk}$ and no further restrictions on indices. This is a different estimator, equal to the trace of a product of $N$ by $N$ matrices of weights between successive groups divided by $N$, closing back to the first group. It obeys (7)–(8) with **uncut** weights. Indeed $\log N\ge\Gamma+(\epsilon/2)W_0$ for small $\alpha$. The calculation (4) is unchanged with $N$ in place of $n$, since identifications must now respect groups and each pattern costs at most $N^{-q}$. Every path has independent inputs. The lower line of (2) for this estimator at $j=1$ follows by the same union bound. Formula (8) now costs $O(rkN^2)$ weight queries and $O(rkN^3)$ arithmetic operations, without masks, $I_B$, or a row-integral oracle. Reuse each prefix product before closing it to compute all $j\le r$ at this order of work. The centered estimates are required separately at each $j$. Neither independence nor exact reuse of a one-period matrix across repetitions is needed.

For any $l\le r$ sheets, (7) compares **every** weight $\prod_C U'_{|C|}$ of an AS283 permutation with its original weight up to the common factor $(\|T\|^M/I_B^k)^l$ and relative error $O(r e^{-c W_*})$, since each true cycle heat is at least one. Normalized laws thus differ by this order in total variation. This is conditional on one good cloud. It makes no assertion of independent cycles after averaging over clouds. In particular $l=\lceil e^{L^\xi}\rceil$ for $0<\xi<1$ on the second geometry is allowed. If drawing permutations rather than evaluating the law, conditional independent repetitions need new random choices. For $N$ such draws the comparison costs at most $O(Nr e^{-cW_*})$ plus the probability of a bad cloud, and a conditional empirical event frequency has variance at most $1/(4N)$.

## 5. Cost of independent rows and short integrals

In a real arithmetic model with exact Haar and uniform draws, elementary functions and comparisons, independent $\mu$ samples require expected work $e^{o(W_*)}$ **per row**. This cost need not be polynomial. For each fixed $\kappa>0$ one can estimate each of $I_B$, $T^d(x,y)$, and $T^j p(x)$ for $1\le d,j\le B$ with relative error at most $e^{-\kappa W_*}$ and failure at most $e^{-C_0W_0}$ at expected work
$$
                         e^{2\kappa W_*+o(W_*)}                         \tag{9}
$$
per query, for any fixed $C_0>0$, uniformly in boundary links. These bounds include the temporal integrations. Bit precision and a certification of the tuning are outside this model.

Indeed put $l=\lceil(\beta B\beta^{3u})^2\rceil$, split space into cells of side lengths in $[l,2l]$, and keep time intact. Here $s\gg l$. For a closed $B$-circle or a pinned open kernel of length at most $B$, leave out all plaquettes meeting spatial links crossing a cell boundary. On each cell the remaining action is between zero and $C\beta B l^3=o(W_*)$. Sample its free links by independent Haar rejection with the Boltzmann weight, retaining prescribed halves on open boundaries. The crossing links still free are fresh Haar. Accept the joint draw by the omitted weight. There are $O(BV/l)$ omitted plaquettes including the seam or boundary rows. Hence the last acceptance is at least $e^{-C\beta BV/l}=e^{-o(W_*)}$. The number of free links and cells is $e^{o(W_*)}$. The same upper applies to pinned bridge draws. Taking a single row of each independent closed draw proves the claim for $\mu$. The integral is the product of the cell acceptances and the final mean acceptance.

For the row integral multiply by $\sqrt{I_B}$ first, so the free last row $y$ of a length-$j$ path carries the additional factor $\sqrt{T^B(y,y)}$. At fixed $y$, write $T^B(y,y)$ as its cell acceptances times the mean crossing acceptance just proved. Include each cell square root in that cell's rejection step for the open path. Include the square root of the pinned mean crossing acceptance in the last rejection step, by using independent open-cell draws at this $y$ to toss the final pinned crossing coin. Use [Luis Mendo, Algorithm 1, (9), proofs §§7.2–7.3](https://arxiv.org/pdf/1612.08923) at exponent $1/2$ to implement each square root exactly from an acceptance coin of mean $p_0>0$. Toss until success, declaring acceptance then. After the $i$th failure stop and reject with probability $1/(2i)$, otherwise continue. The probability of rejection is
$$
 \sum_{i\ge1}\frac{(1-p_0)^i}{2i}\prod_{a=1}^{i-1}(1-1/(2a))
                   =1-\sqrt{p_0}
$$
by the binomial series. The expected number of tosses equals $1/\sqrt{p_0}$ since the probability of acceptance equals $p_0$ times the sum of the probabilities of reaching each toss. The conditional lower bounds are still $e^{-o(W_*)}$ at every stage. The number of nested rejection stages is fixed.

To estimate an integral with $N=e^{o(W_*)}$ acceptance factors, estimate each factor to relative error $e^{-\kappa W_*}/(10N)$ and include the denominator factors in $N$. For a Bernoulli mean bounded below by $a=e^{-o(W_*)}$, a batch of $O(a^{-1} N^2 e^{2\kappa W_*})$ draws gives failure at most $1/16$ by variance. A median over $O(C_0W_0+\log N)$ independent batches suffices by summing over at most $2^h$ sets of at least $h/2$ failed batches out of $h$. This proves (9), with fresh randomness also for adaptively chosen boundaries.

For example take $\log n=O(W_0)$ in the split implementation or (5). Choose $C_0$ large enough for the $O(B n^2)$ queries and $0<2\alpha<\kappa$. For (5) simultaneous success sandwiches every computed mask between its exact versions at half and double tolerance. Use $\eta<\epsilon/200$ for both kinds of restrictions. In each raw product the multiplicative perturbation on surviving weights is $\exp[O(rk e^{-\kappa W_*})]$. Positivity and (7) for the two deterministic endpoint masks give (8) after decreasing $\alpha$ if needed. The split version uses no mask sandwich, just the relative product bound. Computing masks when needed uses the same real arithmetic convention for $A_d$ or an approximation well inside the tolerance. For instance to approximate $D_d$ uniformly to $o(\beta^{-3u})$ it suffices to omit a ball of radius $\beta^{-1}$ at zero, costing $O(\beta^{-3}\log\beta)$ by PA283's integral, and use a mesh $\beta^{-4}$ outside. The integrand there has Lipschitz constant $O(\beta)$ by the formula for $w$ and $d/(e^{2dw}-1)\le1/(2w)$. Cubes touching the omitted ball may all be discarded.

## 6. Physical distinction and source scope

A bound $\log[U'_1/(U'_r)^{1/r}]\le L^{\delta+o(1)}$, $0\le\delta<1$, with probability bounded below on the second geometry would imply [GA30.5](activation30.md#limits-and-discrimination) by (8). Its physical implication still requires the stated local boundedness or uniform square integrability, dense translated Gram match and relativistic reconstruction. It leaves zero energy untreated. For the full orthogonal complement one can instead ask for (8) below $10/9$ with fixed slack at some sufficiently large fixed $A_0$ on the first geometry. Then [OR263 (1)](orbit263.md) would give relative loss at every larger side and after every earlier wait, with its separate stationary and total matching obligations.

### A surviving gapless control on the same estimation problem

The massless Bose shell of GA30 violates the second-geometry bound. In fact the probabilistic estimates (2), (5)–(8) persist after tensoring Wilson with **any** independent positive semidefinite normalized transfer with nonnegative kernel, positive diagonal on the supported rows, and $\log Z^{\rm aux}_{2b_{\min}}=o(W_*)$, where $b_{\min}=\min_i b_i$. Use the product $p^2$ and scores. Assume the usual spectral diagonal and composition identities for these kernels. This comparison concerns the estimates for ideal draws, separate from §5's Wilson sampling cost.

Indeed every tested pair gap $d$ is at least $b_{\min}$. The auxiliary contribution to $\log\bar a_d$ on the true path for each such tested short gap is at most $\tau W_*$ in absolute value except with unnormalized mass $e^{-\Omega_\tau(W_*)}$, for any fixed $\tau>0$. For the lower tail use $a_d^{\rm aux}<e^{-\tau W_*/2}$, multiply by the return kernel and integrate in the two auxiliary row marginals $\mu^{\rm aux}$. The return integral is at most one. For the upper use spectral Cauchy on the return as in [FW284 §4](winding284.md). It is bounded by $Z_B^{\rm aux}$, and the squared integral of $a_d^{\rm aux}$ in the product marginal is $Z_{2d}^{\rm aux}\le Z_{2b_{\min}}^{\rm aux}$. The shift $(d/B)\log Z_B^{\rm aux}$ is negligible. The same bounds hold with $W_0$ in place of $W_*$ for the extra short gaps in §2. Thus the single cuts on the Wilson factor with half tolerance still suffice. The enlarged $\log Z_{d_0}$ in §2 can be accommodated by first taking $C$ with a factor of two to spare. All remaining estimates are unchanged.

For example a two-state factor $v v^*+e^{-1/m^2}(I-vv^*)$ with $v=(\sqrt{q},\sqrt{1-q})$, $0<q<1$ arbitrarily small, defeats the first-geometry upper but adds at most $\log 2$ to the second log heat. The exact identity gives a second invariant. On the second geometry take one such fair factor with ratio $e^{-2\pi |j|/(Lm)}$ instead for each $j\in\mathbb Z^3$ with $1\le\|j\|_\infty\le L/(12 C_*\log L)$. There are $N\asymp(L/\log L)^3$ factors and their short log heat is at most $N\log 2=o(W_*)$. Yet their log heat at $M$ is at least $N\log(1+e^{-2})$ eventually. This finite-level massless dispersion control defeats GA30.5 while retaining the whole sampling comparison. It is a tensor control, with no claim of Wilson locality or matched continuum reconstruction. No physical Wilson upper, simple vacuum, interacting total match or general-group conclusion follows.

The search for clipped transfer traces on the default branch and kernel sampling of Wilson traces in open PRs returned no hits for those queries. The literature searches covered empirical kernel spectra, trace sampling and random subgraph thresholds. For the first and second moment method compare Béla Bollobás's fixed-subgraph threshold in [Yufei Zhao's notes, Theorem 4.2.10 and proof, pp. 45–46](https://ocw.mit.edu/courses/18-226-probabilistic-methods-in-combinatorics-fall-2022/mit18_226_f22_lec06-07.pdf). That calculation maximizes an edge count per vertex and charges overlaps for independent edges. In (1) the gaps change when positions are removed, all incident weights share a row and the length grows. No random graph theorem enters.

**Decision.** For identical steps below (6)'s upper endpoint, discard the unnormalized matrix estimate with reversals. Above the sampling threshold the outstanding bound concerns the mass of entire cycles after calibration in (8). Counting independent short proposals does not supply it.
