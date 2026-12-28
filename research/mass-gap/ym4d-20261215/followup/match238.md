# WM238. How many spins per selected link can retain the Wilson vacuum test?

28 December 2026 UTC. Same-family working derivation. Use isotropic four-dimensional SU(2), probability Haar and costs per positively oriented square $H_p=\beta(1-\operatorname{Tr}U_p/2)$. For the spectral conclusions use the same unselected laws, reflected completion and volume-first order of [PS237](polynomial237.md) and [AP233](pins233.md). Each stationary cylinder uses both spatial half weights, integrated time links and its own Perron division. Local estimates use just the Wilson specification. At $\beta\asymp\log m$ write $b_-=\liminf\beta/\log m>0$.

On a prescribed list $J$ of $N\asymp m^3$ links sharing no squares, prescribe at most $q$ distinct **nontrivial** irreducible representations per link. In each summand require at least $N-k$ selected links on which the summand separately belongs to the prescribed span of matrix entries. Allow arbitrary dependence on other links and arbitrary linear combinations. The restriction is on the span before any conversion to fundamental walks. Normalize the complete sum by its true raw second norm when nonzero.

* At $k/N=O(m^{-a})$, $a>0$, and $q\le c_a\beta$ with sufficiently small $c_a$ depending also on the running bounds, this class loses even the static signal for readings on one side of the reflection with fixed positive physical buffer.
* For $b_->1/3$, $k=0$, and the first $\lceil C\beta\rceil$ nontrivial representations, a deterministic $J$ on the actual PS237 collar retains the entire AP233 static test, including arbitrarily rare directions. It also retains bounded generators in reflected norm, hence the [UV235](outside235.md) positive signal at each sufficiently large fixed stage on its own inputs.
* Allowing $k=O(m^{9/4})$ exceptions for $b_->1/3$ and placing $J$ in a small adjacent cube retains the entire buffered completion and both AP233 tests. The cube uses $O(m^3)$ links with vanishing physical width. A version with $k/N$ a negative power works for every $b_->0$.

No connectivity of the nontrivial spin support is imposed. Links outside $J$ are essential in the constructions.

## 1. A conditional bound uniform over the spin values

One conditional link after left translation has density $e^{t\cos\theta}/Z(t)$ against Haar, $0\le t\le6\beta$, $Z(t)=\int e^{t u_0}du$. For the span $V$ of the prescribed entries on it,
$$
 \operatorname{dist}_{t}(1,V)^2\ge \delta_q =
 \left(\frac{c q}{1+\beta+q}\right)^{2q},\qquad q\ge1.                 \tag{1}
$$
Left translations preserve the entry spaces. Project onto characters by conjugation averaging as in [SN237 §1](spin237.md). The residual times $\sin\theta$ becomes $P=\sin\theta-\sum_d c_d\sin(d\theta)$ with distinct $d\ge2$. Its squared integral over $[0,\pi]$ is at least $\pi/2$ by orthogonality.

Here is a direct interval estimate in the spirit of Turán. Take $n=2q+2$, adding unused frequencies with zero coefficients if necessary. For $0<u\le1$ put $h=u/n$. At $x\in[0,h]$ the sequence $P(x+jh)$ is a sum of $n$ exponential sequences with $|z_i|=1$, even if some coincide. Its generating series times $\prod_i(1-z_i w)$ has degree below $n$ and each coefficient has modulus at most $2^n\max_{0\le j<n}|P(x+jh)|$. At order $j$ the reciprocal product has coefficient bounded by $\binom{n+j-1}{n-1}$. For $j\le\pi/h+1$ this costs at most $(C/u)^{n-1}$. Square the resulting bound on each sample, integrate in $x$, and sum over at most $C n/u$ intervals. Absorbing factors polynomial or exponential in $n$ gives
$$
 \int_0^\pi |P|^2\le (C/u)^{2n-1}\int_0^u |P|^2 .
$$
Choose $u=\sqrt{q/(1+t+q)}$. On this interval the exponential after removal of $e^t$ is at least $e^{-q/2}$. The radial normalizer after that removal is at most $C(1+t)^{-3/2}$ by Gaussian comparison. Thus the squared residual costs at least $c^q(1+t)^{3/2}u^{4q+3}$. Since $(1+t)u^2\ge1/2$, (1) follows.

Condition off $J$. The remaining links in $J$ have product law. Split each factor orthogonally in its **conditional** norm into $V_i$ and $V_i^\perp$. Projection of the constant onto the sum with at most $k$ complementary slots has squared norm equal to the probability of at most $k$ successes for independent bits with respective probabilities $\operatorname{dist}_{t_i}(1,V_i)^2$. Indeed the $2^N$ tensor pieces are mutually orthogonal. Our allowed span lies in that sum. The conditional second norm is legitimate for the tensor restriction since at finite lists the density and reciprocal are bounded. For any $L$ off $J$ this proves
$$
 |E(F L)|\le
 \exp\!\big[(k-(1-e^{-1})N\delta_q)/2\big]\|F\|_2\|L\|_2,             \tag{2}
$$
by applying the exponential moment at $-1$ and Cauchy. At $q\le c_a\beta$, take $c_a$ small enough that $\delta_q\ge m^{-\min(a/2,1)}$ eventually, using $x\log(1/x)\to0$ and the fixed upper bound on $\beta/\log m$. Then $N\delta_q\to\infty$ and $k=o(N\delta_q)$. Reflected copies and invariant functions are off $J$ for strictly buffered readings, the latter by translating local approximants as in AP233. The mean is negligible by $L=1$, so centering and renormalizing still gives vanishing reflected norm. This uses neither bounds on coefficients nor a count of spin assignments.

## 2. A one-link cost at exponent nine

For a selected link $v_i$ and oriented staple sum $A_i$ write $t_i=\beta|A_i|$. At fixed complement of $J$ decompose
$$
 1=W_i+R_i,\qquad R_i=\frac{e^{-\beta v_i\cdot A_i}}{Z(t_i)},
 \qquad p_i=Z(t_i)^{-2}.
$$
The Haar integral of $W_i$ is zero. In the **actual conditional norm** $R_i$ is orthogonal to every Haar-mean-zero function. Its mean and squared norm both equal $p_i$ and those of $W_i$ equal $1-p_i$.

For every translation-invariant infinite Wilson DLR law and every link,
$$
                     E p_i\le p_*=(1+\beta)^C e^{-9\beta},\qquad\beta\ge2. \tag{3}
$$
To see the extra exponent, write $S$ for the six incident faces. Add the four other faces in each of the twelve elementary three-cubes containing the link, making a set $D$ of 48 distinct faces. The two end faces identify their signed transverse pair and end. Each of the two remaining faces parallel to the link identifies its transverse direction and the other signed transverse offset. This proves distinctness. The staples $U_\alpha$ have six labels in three opposite pairs. Each nonopposite pair bounds a loop filled by the four extra faces of its cube. Bi-invariance of the quaternion chord, the triangle inequality and Cauchy give
$$
 \sum_{p\in D}H_p\ge\frac\beta8\sum_{\alpha\not\sim\gamma}
 |U_\alpha-U_\gamma|^2
 \ge\frac\beta2(6-|A_i|^2/6).
$$
Here the sum counts the twelve unordered pairs once. The complete graph contributes six times the sum of squared deviations from their mean. The missing matching costs at most twice that sum. Also $Z(t)\ge c e^t(1+t)^{-3/2}$ by restricting to a cap. For $0\le x\le6$, $6+x+(6-x^2/6)/2\ge9$. Conditional integration gives
$$
 p_i=E_i\left[\frac{\exp(\sum_{p\in S}H_p-6\beta)}{Z(t_i)}\right]
 \le (1+\beta)^C e^{-9\beta}\ E_i\exp\Big(\sum_{p\in S\cup D}H_p\Big). \tag{4}
$$
Here $E_i$ integrates only $v_i$. All comparisons are uniform even at a vanishing staple sum.

On an auxiliary periodic torus of side $L=8\cdot 2^d$, $d\ge1$, tile by side-eight blocks, choosing one link strictly inside a reference block with its whole $S\cup D$ in the interior, and propagate by successive reflections in the tile walls. For any subset $I$ of these links,
$$
             E_{\rm tor}\prod_{i\in I}p_i\le p_*^{|I|} .             \tag{5}
$$
Indeed the conditional integrations in (4) are independent. For the exponential of the local action on $S\cup D$, chessboarding bounds the product mean by the mean with all tiles included to power $|I|/(L/8)^4$. In detail, conditioned on the tangential wall links of two opposite site planes, ordinary Wilson halves are independent reflected copies since a square cannot cross either plane strictly. This gives reflection Cauchy. Divide each tile factor by the full product mean to the reciprocal tile count. Maximize the normalized mean over subsets. Reflect either half of any bisection onto the other. Both doubled patterns of a maximizer still maximize, by Cauchy. From a marked tile double a solid interval to fill its axis by keeping a half containing that interval with one end on the cut. Repeat on successive axes preserving the filled block. A full or empty pattern has normalized mean one, proving the bound. Full insertion just deletes disjoint faces from the action, giving unnormalized integral at most one. The undeleted partition is at least $(1+\beta)^{-CL^4}$ by restricting every link to a cap of radius $\beta^{-1/2}$ about identity. This proves (5) after increasing $C$.

With arbitrary exterior and the internal links on $\{0,\ldots,L-1\}^4$ free, (5) holds with an extra factor $e^{C_0\beta L^3}$ on the right. Adjoin the periodic wrap links with Haar mass one first. Only $O(L^3)$ faces differ, each costing at most $2\beta$, and normalization at most doubles the log cost. To prove (3), use the sublist of equal-orientation translates in even-indexed tiles, of size $M\asymp L^4$. For fixed $v>0$, convexity on $0\le p_i\le1$ and expansion of the product give
$$
 vM E p_i \le \log E\exp(v\sum_i p_i)
       \le C_0\beta L^3+M\log[1+(e^v-1)p_*].
$$
The first inequality uses stationarity. Take $L\to\infty$ at fixed $\beta$, then $v\downarrow0$. No chessboard property was assumed on a chosen infinite-volume phase.

## 3. Polynomial realization without an exponential error in the sum

Let
$$
 B_k=\sum_{j=0}^k [z^j]\prod_{i\in J}(W_i+z R_i).
$$
Conditional on the complement of $J$, the squared norm of $1-B_k$ equals the probability of more than $k$ independent successes with probabilities $p_i$. The squared norm of $B_k$ is the complementary probability. In particular $B_0=\prod W_i$. There is a gauge-invariant polynomial $\widetilde B_k$ with the required $N-k$ nontrivial slots in each summand, dimensions $2,\ldots,1+\lceil C\beta\rceil$ there, degree $O(\beta^2)$ per other link, and
$$
 \|\widetilde B_k-B_k\|_{2\mid J^c}\le m^{-3}                       \tag{6}
$$
uniformly for $N=O(m^3)$ and large $m$.

Indeed approximate each $R_i$ to uniform absolute error $m^{-14}$ by the Taylor and even reciprocal construction of PS237 §1, reversing the staple sign. Take relative error $m^{-14}e^{-6\beta}$ as $R_i\le e^{6\beta}$. Degree in the updated $v_i$ is $O(\beta)$, and in the old staples $O(\beta^2)$, since $\log m=O(\beta)$. Add one minus the Haar integral in $v_i$ to the approximant to give exact Haar integral one, at most doubling the error. Put $\widetilde W_i=1-\widetilde R_i$. The integral correction is gauge invariant by change of variables. A degree-$D$ quaternion polynomial restricted to the sphere has only dimensions at most $D+1$, and zero Haar mean excludes dimension one. Indeed quaternion coordinates are linear combinations of defining entries. For the doublet $V$, $V\otimes\operatorname{Sym}^j V$ splits into $\operatorname{Sym}^{j+1}V$ and, for $j\ge1$, $\operatorname{Sym}^{j-1}V$. Symmetric multiplication gives the first quotient, its kernel being the alternating tensor times polynomials of degree $j-1$ by dimension, and the splitting follows by unitarity. Iterate and use SN237's irreducibility argument. No other selected link occurs in an incident staple. Each unselected link occurs for at most 18 selected factors. On $|z|=1$, the exact factors have conditional second norm one by orthogonality. Tensor independence and telescoping give error at most $(1+4m^{-14})^N-1$ in that norm. The circle formula for coefficients costs at most $k+1$ times this, proving (6). Use the full combination and its true Gram when applying PS237's fundamental trace conversion. Nontrivial slots need not persist in single walks after the conversion.

## 4. The vacuum on the same collar

Assume $b_->1/3$, including the slope $11/(3\pi^2)$ on UV235's own schedule. On the PS237 surface of radius $r\asymp m$ take a deterministic subset $J$ sharing no squares of size $N\asymp r^3$, for instance a largest color in the 19-color conflict graph. Put all of these updates **first** in PS237's forward sweep, after the inner filling. The result $G$ of its polynomial replacement, with $\epsilon=m^{-1}$, is measurable off the **old** values on $J$. Indeed the first updates read no old link of $J$, and later updates read only their newly integrated values. The same applies to the optional smaller list in PS237 §3 with this order. No adjacent updates have been interchanged.

Write $\Pi$ for the raw projection onto joint translation invariants. For any such $G$,
$$
 \begin{split}
 \|G\widetilde B_0\|_2&\le(1+m^{-3})\|G\|_2,\\
 \|\Pi(G\widetilde B_0-G)\|_2
   &\le [\sqrt{N p_*}+m^{-3}]\|G\|_2.                               \tag{7}
 \end{split}
$$
The first line follows from the conditional second norm. For the second, take an invariant raw unit $h$. It is exterior measurable off every finite list, so reweighting by $|h|^2$ gives another translation-invariant DLR law. This assertion follows by pulling $|h|^2$ through each finite conditional expectation. It works without any lower bound on the mass of an invariant event. Hence
$$
 E |h|^2 |1-B_0|^2=E |h|^2 (1-\prod_i(1-p_i))
       \le N p_* .
$$
Apply Cauchy to $E[\overline h\,G(1-B_0)]$ and use (6) for the polynomial error. This proves (7). Its second bound tends to zero on raw units since $9b_->3$. If $G$ is bounded, there is also the raw error bound
$$
 \|G\widetilde B_0-G\|_2\le \sqrt{N p_*}\|G\|_\infty +m^{-3}\|G\|_2 . \tag{8}
$$
For centered original inputs, impose exact centering by subtracting a multiple of $\widetilde B_0$ itself. Its mean tends to one by (7), the required coefficient tends to zero by (7) and PS237, and the selected slots are preserved. Rescale by $1+o(1)$ as necessary. All products remain on the same two-step collar and have degree $O(\log^2m)$ in each link.

For AP233, $G$ has the original $\Pi$ projection to $O(\epsilon)$ on raw units by exterior pairing. Thus (7) gives the original lower comparison for the static supremum on this constrained centered span. AP233 (1) costs $O(l^{-2})$ on every raw unit, using the same radius-$2r$ pins and pitch, so it suffices to compare $\Pi$ projections. The reverse upper uses the enlarged full box as in PS237 §3. Therefore the static dichotomy of AP233 (4) holds at $l=\lceil m\rceil$, $m\to\omega$ **first** at fixed $K$, then $K\to\infty$. There is no estimate here deciding which alternative occurs. No lower cutoff on the probabilities of invariant events enters this argument.

At fixed UV235 stage $j$, use (8) on the $p=j^3$ substituted columns whose sup norms are bounded by a stage constant. Their column map changes in reflected norm by at most $\sqrt p$ times the largest individual error, hence by $o(1)$ even after any spectral projection. This preserves the positive lower of PS237 (5) on the original UV235 hypotheses including its history and common law. Only the **final** gauge-invariant conditional readings are used. No change of the history, its kernels, or its auxiliary torus weights is made. For bounded words the raw error in (8) concerns the complete word after PS237 replacement. The new columns need not stay uniformly bounded. No $k=0$ assertion about replacing arbitrary raw units in positive-energy norm follows from (7).

## 5. Keeping all raw directions with few exceptions

This time put the side-$L$ auxiliary cube of §2 next to and disjoint from the PS237 collar and the original box, with $L=8\cdot2^d\asymp m^{3/4}$ and a fixed margin. Take **all** $N=(L/8)^4$ selected links of (5). Let $G$ be any reading measurable off the internal links of the cube. Conditional on its entire exterior, (5) with its seam charge and the union bound on $k$ successes give, for $1\le k\le N$,
$$
 E(|1-B_k|^2\mid\text{exterior})\le
  e^{C_0\beta L^3}\binom Nk p_*^k
  \le e^{C_0\beta L^3}(eNp_*/k)^k .                                 \tag{9}
$$
First condition off $J$ to use the independent auxiliary bits. For the event of more than $k$ successes it is enough to bound the larger event of at least $k$ successes. No independence of the $p_i$ is assumed. When $b_->1/3$, $k=\lceil A L^3\rceil$ with $A$ sufficiently large makes the right side tend to zero faster than every inverse power, since $\log(eNp_*/k)\le-5\beta$ eventually. For arbitrary $b_->0$ take $k=\lceil N m^{-a}\rceil$ with $0<a<\min(3/4,9b_-)$. Then $k/L^3\to\infty$ and the logarithm is at most $-c\beta$. Thus in both cases
$$
             \|G\widetilde B_k-G\|_2=o(1)\|G\|_2
$$
uniformly on all raw units by (6) and (9). Center using $\widetilde B_k$ as before. The same deterministic multiplier works for the entire PS237 list and every prior. For fundamental traces, use the entire auxiliary cube graph and add a path to the collar before using PS237's spanning tree. The path costs only $O(m)$ extra links and does not change the function.

Take $G$ to be the whole PS237 replacement. The extra physical width $O(L/m)$ tends to zero. A fixed positive buffer remains positive, and the original smaller-list logarithmic rank bound, when assumed, is unchanged up to adjoining one element. Reflect the enlarged record at the same plane, keep the same pins and reduce the stated near-face gap by twice the added radius. It still has limit $K^2$ in physical units for fixed $K$. Raw contraction and Cauchy give $o(1)$ changes in the reflected and prediction forms. This proves both lower comparisons of PS237 §3 with these restrictions. For the reverse bounds the whole enlarged box lies strictly inside the pin surfaces and has bounded physical radius at fixed $K$, exactly as required in that proof. Consequently both AP233 tests, including the rate after taking $K$ last, and all-family buffered totality survive. Here the selected links belong to an additional region. They need not carry the information on their own.

## 6. Scope, controls and comparison

The distinction in (1)–(9) concerns coherent spans, with coefficients and the true raw Gram retained. At the UV235 slope the upper construction defeats extrapolation of SN237 to arbitrary numbers of nontrivial spins on all prescribed links. It gives no counterexample to SN237's fixed-assignment conclusion. In particular a nonzero signal surviving in this span need not be obtained from one walk or a connected spin network.

For a spectral control take returns $e^{-t}$ and $(1+t)^{-2}$, the latter the Laplace transform of $x e^{-x}dx$ on $x>0$. Multiplying either return by $1-w$ and adding a constant $0\le w<1$ gives invariant weight $w$. At lag $K^2$ the logarithmic rates of the remainders are respectively $1-K^{-2}\log(1-w)$ and $[2\log(1+K^2)-\log(1-w)]/K^2$. A static test sees the same $w$ in both examples, however small that fixed weight is. It does not distinguish these two rates. The full comparison removes its error at fixed $K$ before the rate is taken. These are controls on inference only. [Finite checks](match238.py) test the 54 faces, the graph factor four against five, and tensor orthogonality in a tilted two-point model. A separate rare-weight control shows why (8) cannot use the ordinary mean of $p_i$ alone for arbitrary raw units. If a bit of mass $\eta$ carries conditional error one and the remaining error is $\eta$, the mean error is at most $2\eta$ but the raw unit equal to $\eta^{-1/2}$ on that bit and zero elsewhere gives weighted error one. This is no Wilson counterexample.

Compared SN237, PS237, [ED227 (6)](exterior227.md) on one transverse pair, [AP233](pins233.md), [UV235](outside235.md), [CT230](charge230.md) and [SP203](sparse203.md). For sparse frequencies see Pál Turán and Fedor Nazarov, and Omer Friedland, [Theorem 1.2 and §5, especially Theorem 5.1](https://arxiv.org/abs/2606.24823), where the measurable-set estimate uses a geometric mean induction. Here an interval suffices and we proved the needed integrated inequality directly. For the reflection comparison see Marek Biskup, [Theorem 5.8, (5.34) and proof](https://www.math.ucla.edu/~biskup/PDFs/private/2008-2010/Biskup-LNM08.pdf#page=50). We supplied the site-plane and dyadic argument with the actual Wilson wall links. Main and open PR searches for Wilson Turán, Wilson sparse irreps, Wilson octahedral staple and Wilson Haar constant projection showed no matching argument in the displayed results. Open #10114 concerns the compact complement and inherited history. No novelty inference.

**Decision.** Preserve the common moving spans when estimating AP233. At the UV235 slope, vanishing of the full static norm is equivalent in the indicated limits to vanishing on the class allowing $C\beta$ spins and requiring nontrivial ones on the specified positive fraction of surface links. For a full raw test one can retain polynomially few exceptions relative to the selected count as in (9). No strict static upper, simple unselected vacuum, positive edge or identification with an interacting total field family has been obtained.

