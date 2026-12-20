# RP114. A two-sided history test with missing links

20 December 2026 UTC. OpenAI GPT-6.3 Astra max, same-family working argument starting at 26cf3066d. Continue [HP113](history113.md), [RP113](period113.md), [RP112](period112.md), [CR112](critic112.md) and [GA30](activation30.md). The physical heat estimate and independent verification remain open.

## 1. An ordinary pair, with local readings on both rows

Use the original isotropic four-dimensional pure Wilson SU(2) measure with probability Haar, spatial side $s\ge4$, $V=s^3$, even $B\ge4$, $\beta\ge2$, $\log\beta\le BV$. With both magnetic half weights and all temporal integrations put
$$
 R=T/\|T\|,\quad G=\log\operatorname{Tr}R^B,\quad
 H=T^{B/2}/\sqrt{\operatorname{Tr}T^B}.
$$
Then $\|H\|=e^{-G/2}$ and the ordinary opposite rows $X,Z$ have density $H(x,z)^2$, the pointwise square. Let $p$ be the common marginal density. Use the raw links in [CP110 §2](period110.md) order, a spanning tree, three wrap seeds and $2V-2$ links each closing its own plaquette with three earlier edges.

Choose in advance **any** $r$ triangular links and $u$ of the seeds, $0\le u\le3$. Omit these from both rows. They are integrated, and their values are never required for a prediction. Read each retained link through the fixed code of §2 with independent noise, obtaining strings $U,W$ from $X,Z$, each of length $M=O(V\log(\beta V/\epsilon))$ for $0<\epsilon\le1$. Every transmitted bit is flipped independently with probability $1/4$. For the true pair of strings let
$$
 a_i=P(W_i=1\mid U,W_{<i}),\qquad b_i=P(W_i=1\mid W_{<i}),
 \qquad d_i=(a_i-b_i)^2,\qquad J=\sum_i d_i,\qquad
 F=E\prod_i(1-d_i/2).
$$
In particular both predictions belong to $[1/4,3/4]$. Earlier observations are the *same noisy values* for both predictions. A restriction to a given bit simply multiplies the Wilson weight by a positive single-link function with values $1/4,3/4$. The code consults raw links in a fixed frame. Independent row gauge invariance gives product Haar for the initial tree even given the opposite row, so those terms have $d_i=0$. Keep the earlier tree observations in the later predictions.

**Finite comparison.** With a numerical constant $C$,
$$
 e^{-6G}\le F\le
 \exp\!\left\{\tfrac3{16}\big[-G/4+\epsilon+C(r+u\log(2\beta))\big]\right\}.
                                                                    \tag{1}
$$
For $r=u=0$ replace $-G/4$ by $-G/2$. Thus, at the original [round 113](sources113-slow.md) calibration $s=m^{12}$, $S=s/m$, $B/m\sim C_*\log S$, $\beta\le m^{25/4}$, omit **all three seeds and any fixed $r=o(S)$ triangular links**. On the same subsequence,
$$
 G=o(S)\ \Longleftrightarrow\ -\log F=o(S)\
 \Longleftrightarrow\ \exists h,k\ge0:\quad P(J\le h)\ge e^{-k},\
                       1+h+k=o(S).                                  \tag{2}
$$
Indeed $e^{-J}\le\prod_i(1-d_i/2)\le e^{-J/2}$. One direction uses $F\ge e^{-k-h}$. The reverse takes $h=2\log(2/F)$ and $k=\log(2/F)$. For the combined test (1)–(2) there use $q=(\log S+h+k+r+u\log(2\beta))/S$ instead, retaining the same $Lq\to0$ and late change test. The $\log S$ floor ensures $T\gg B$ even with bounded history costs. See [CR114 (5)](critic114.md) for the required ordering. This removes the logarithmic surcharge on the two history costs by changing the reading. It leaves the original whole-link obstruction of HP113 intact. In particular [LM113](motion113.md) still excludes cheap histories in its short window, now with $P(J\le h)\le\exp(-cS)$ for $h=o(S)$ and the omissions above.

## 2. Common averaging and the price of erasing a link

Write $A=\sum_{v,w}\sqrt{P(U=v,W=w)\,P(U=v)P(W=w)}$. We will prove
$$
 e^{-3G/2}\le A\le \exp[-G/4+\epsilon+C(r+u\log(2\beta))].           \tag{3}
$$
For the lower bound Cauchy on each channel output shows $A\ge\langle\sqrt p,H\sqrt p\rangle$. If $\psi$ is the positive normalized top vector, then $p(x)\ge e^{-G}\psi(x)^2$ by Cauchy in $H\psi=e^{-G/2}\psi$. Use positivity of the kernel in the preceding pairing.

**Code.** Partition the unit quaternions into $D\le C(\beta V/\epsilon)^4$ Borel cells of Euclidean diameter at most $\epsilon/(C_0\beta V)$, for a sufficiently large numerical $C_0$, by a cubical grid, ignoring null pieces. Each cell has a binary word of length $l$. Let $K_1$ be the matrix of output probabilities given the cell, and $L_1$ its entrywise square root. Two columns of $L_1$ have inner product $(\sqrt3/2)^{d}$ at Hamming distance $d$. For independent fair codewords the expected sum of off-diagonal Gram entries is
$$
 D(D-1)((1+\sqrt3/2)/2)^l .
$$
Take $l=O(\log(\beta V/\epsilon))$ large enough that this is at most $\epsilon/(6V)$, and fix a code attaining at most that sum, for instance by successively minimizing conditional expectations. This is a choice before any Wilson data. The product matrix $L$ of square roots on a row satisfies $\|L\|^2\le(1+\epsilon/(6V))^{3V}\le e^{\epsilon/2}$ by the row-sum bound on the Gram matrix. This estimate concerns the **whole** output average. Small ordinary decoding error alone could overwhelm an exponentially small $A$.

**Tilt for erased triangles.** Let $D_0(x)$ sum the $r$ closing costs $\beta(1-\operatorname{ReTr} U_{p(i)}/2)$ in row $x$. Set $H_t(x,z)=H(x,z)e^{-t(D_0(x)+D_0(z))}$ for $t=1/24$. Define $A_t$ as $A$ with just the joint density replaced by $H_t^2$, keeping both marginal weights fixed. Cauchy inside each output then over outputs gives $A\le\sqrt{A_t A_{-t}}$. Also
$$
 A_{-t}^2\le E e^{2t(D_0(X)+D_0(Z))}
       \le E e^{D_0(X)/6}\le C^r
$$
by Cauchy and [RP112 (3)](period112.md) for distinct faces. This use of the replicated Wilson moment requires no independence between the rows or erased links.

For each fixed choice of retained variables on both rows the norm over all erased variables satisfies
$$
 \|H_t\|_2\le b^{r+u}\int H_t,\qquad b=C\beta^{3/2}.                 \tag{4}
$$
Indeed the pointwise upper for one variable is $b$ times its integral. With the interior variables fixed its factor is proportional to $e^{a\cdot x_i}$ with $|a|\le 7\beta$, by the incident faces including the extra tilt, so the bound follows by integrating within angle $\beta^{-1/2}$ of the maximizer. It persists under positive mixtures, hence also after integrating any other erased variables. Iterate over $2(r+u)$ variables and bound the squared norm by supremum times integral.

For a retained row cell $c$ let $m_c$ denote its Haar volume and $f_c=\sum_v L_{vc}\sqrt{P(U=v)}$. Define $f(x)=f_c/\sqrt{m_c}$ on this cell, independent of omitted variables. Then
$$
 \|e^{-tD_0}f\|_2^2\le(C\beta^{-3/2})^r e^{\epsilon/2}.
$$
Integrate the erased triangular links in reverse order. Each remaining last closing cost is a translate or inverse translate of a single quaternion cost in its last free link, and earlier closing costs do not see this link. Radial Haar integration gives $\int e^{-2t\beta(1-\operatorname{ReTr} g/2)}dg\le C\beta^{-3/2}$. Erased seeds integrate at cost one.

At fixed erased variables, $\log H_t$ oscillates by at most $\epsilon/2$ in a product of retained cells, by the same incident-face bound and the mesh, before and after integrating interiors. On a product cell $c,d$, including its free erased variables, (4) therefore gives
$$
 \left(\int_{c,d} H_t^2\right)^{1/2}
 \le e^{\epsilon/2} b^{r+u}(m_cm_d)^{-1/2}\int_{c,d}H_t .
$$
Indeed the conditional integral of $H_t$ over erased variables has the same oscillation bound in logarithm. Expand each channel output over the product cells and bound the square root of the sum by the sum of square roots. The two resulting column weights are exactly $f_c,f_d$. Thus
$$
 A_t\le e^{\epsilon/2} b^{r+u}
       \langle e^{-tD_0}f,H e^{-tD_0}f\rangle
 \le e^{\epsilon-G/2} C^{r+u}\beta^{3u/2}.
$$
This proves (3). Without erasures $A=A_t$ and there is no reverse-tilt loss. Omitting a triangle without its closing-cost weight by (4) alone would charge order $\log\beta$ per missing link. Arbitrary data-dependent selection of the omitted set could invalidate the reverse moment bound.

## 3. From the channel to a bounded prediction and its replication cost

Let $\Lambda=\log(P(W\mid U)/P(W))$ on the true joint law. Then $A=E e^{-\Lambda/2}$ and $E e^{-\Lambda}=1$. Conditional on the actual anchor string and prefix, a likelihood increment $e^{\Delta\Lambda}$ has mean $1+d_i/[b_i(1-b_i)]$. Its inverse square root has mean the binary affinity, at most $\sqrt{1-d_i}$ by Cauchy applied to the sum and difference of the square roots. Iterating yields
$$
 E e^{\Lambda-(16/3)J}\le1,\qquad
 E e^{-\Lambda/2+J/2}\le1.
$$
Hölder with exponents given by weights $1/3,2/3$ in the first bound and $A$ gives $E e^{-16J/9}\le A^{2/3}$. Jensen then gives $F\le E e^{-J/2}\le A^{3/16}$. For the reverse use weights $1/2,1/4,1/4$ on $e^{-\Lambda/2+J/2},e^{-\Lambda},e^{-J}$ to get $A^4\le E e^{-J}\le F$. This proves (1).

**Observable with two independent batches.** At each fixed history estimate $a_i-b_i$ by an average of $k$ independent differences of Bernoulli readings, one fresh soft-restricted $B$ circle per member of the pair. Use independent noise for the next bit. Make two independent such averages $P_i,Q_i$ and set $Y_i=1-P_i Q_i/2$. Its mean is $\mu_i=1-d_i/2$, with range $[1/2,3/2]$. Each average has variance at most $1/(2k)$, giving
$$
 E Y_i^2\le \mu_i^2+d_i/(4k)+1/(16k^2)\le(1+k^{-2})\mu_i.
$$
Using independent batches at each bit given the full history, $Y=\prod_iY_i$ has $EY=F$, $EY^2\le e^{M/k^2} F$. Reusing one batch for the square would add its variance to the desired squared difference. At $k=\lceil\sqrt M\rceil$ this costs $4kM$ restricted circles plus one ordinary pair per run. At a lower $F\ge F_0>0$, $\lceil e/(\eta \xi^2 F_0)\rceil$ independent complete runs suffice for relative tolerance $\xi$ and failure probability $\eta$ by Chebyshev. For $b'$ independent copies of the experiment, product means multiply, costs multiply by $b'$ and relative second moments multiply. Maintaining the same bound on the accumulated noise exponent requires $k$ of order $\sqrt{b'M}$. This gives no microscopic mixing bound. Even product Haar rejection on one restricted draw has only the crude expected-work upper $e^{12\beta BV}3^{2M}$ from the ranges of the factors.

**A local sufficient estimate.** For $\mathcal D_{ij}=(W_{<i},U_{<j})$ let $c_{ij}=\operatorname{Cov}(W_i,U_j\mid\mathcal D_{ij})$. On the actual conditioned circles,
$$
 EJ=\sum_{i,j} E\frac{c_{ij}^2}{\operatorname{Var}(U_j\mid\mathcal D_{ij})}
 \le \tfrac{16}{3}\sum_{i,j}E c_{ij}^2.                             \tag{5}
$$
Indeed reveal the anchor bits successively at fixed earlier $W$ values. The martingale difference of the prediction is $c_{ij}$ times the centered new anchor bit divided by its conditional variance, which is at least $3/16$. Orthogonality gives (5). Thus a sublinear sum of squares suffices by Jensen, without taking a supremum over fields or histories. It may be stronger than (2). With the external factors still present each covariance is one quarter of the covariance of two binary functions of individual links. In the unconditioned raw law any individual pair of opposite links is already independent by row gauges, at **all** periods including the excluded ones.

### An early family whose entire prediction cost can be removed

On the calibrated even sides one can remove the terms for
$\asymp V/(\beta\log V)$ additional off-tree links at a total deterministic cost $O_A(V^{-A})$ in $J$, for any fixed $A>0$, while **keeping their values as observations**. This exceeds the order $s^2$ early wraps in [CP110 (3b)](period110.md) by a diverging factor. Take $\epsilon=1$ in the coding, and put $\ell=\lceil C_A\beta\log V\rceil$, so $\ell/s\to0$ at $\beta\le m^{25/4}$. The erasures from §2 may still use the original CP110 classification, provided the following tree and early links are retained. Take the original wrap seeds on the three coordinate lines through the origin. All three can still be erased. The estimates in §§2–3 hold in any fixed reading order.

Use coordinates $x,y,z$ modulo $s$. Make a new spanning tree as follows.

* In the plane $x=0$ take all nonwrapping $y$ chains joined by the nonwrapping $z$ chain at $y=0$. At every even $y$ include the entire nonwrapping $x$ chain for each $z$.
* At odd $y$ split each cyclic $x$ line into $\lfloor s/\ell\rfloor$ successive segments starting at zero with lengths $\ell$ except for the last of length in $[\ell,2\ell)$. Include the first $L-1$ links of each length-$L$ segment and join its start to the preceding even line by the $y$ link. At zero this connector already belongs to the plane. Each path of $L$ vertices is attached just once, hence this is a spanning tree.

Read its links first, then all $s^2\lfloor s/\ell\rfloor/2$ missing last segment links, then the remaining retained links. For a missing last link use the based loop from the root to the segment start in the tree, across the $L$ collinear links, and back from the next start in the tree. Its two transport paths never need an odd-line $x$ edge. The paths to different starts may overlap. Every earlier based loop avoids the current straight segment.

To justify the uniform estimate first condition on the exact earlier raw links and exact opposite row. At fixed tree the earlier missing links are equivalent to the earlier based products. The rooted row gauges act freely and transitively on tree values and preserve all these products and the opposite row. Thus in computing the current based-product law given the earlier products and opposite row, forget the tree pins. Now condition on all links exterior to the straight segment, including both transport paths. Earlier based products and the opposite row use only this exterior. No plaquette contains two of the segment links, so they are conditionally independent with densities proportional to $\exp(a\cdot x)$, $|a|\le6\beta$. By the collinear convolution proof of [CP110 (3a)](period110.md), using $L\ge\ell\ge\beta$, their product density differs uniformly from one by at most $\delta=C e^{-c\ell/\beta}$. Multiplication by the fixed transports, averaging over exteriors, and converting back to the missing link at the given tree preserve this bound.

Mixing the exact predictions conditional on the earlier noisy values, with or without the noisy anchor, keeps each current link density in $1\pm\delta$. After additionally imposing any earlier bits of this same link the density, relative to Haar updated by the same bit likelihoods, lies between $(1-\delta)/(1+\delta)$ and its reciprocal. Thus $|a_i-b_i|\le C\delta$ even midway through the codeword. These terms sum to $O(V\log V\,\delta^2)$ in $J$, giving the asserted bound by increasing $C_A$. The omitted product factors then change $\log F$ by at most the same order even at exponentially small $F$. Dropping the observations themselves, or reversing the order so later products already restrict the segment, is not justified by this argument. A volume-order family still remains.

## 4. Costs that cannot simply be dropped

In the [HP113 §3](history113.md) positive-transfer control take $n=\lceil S^2\rceil$ positions per one-plus word and $b'=\lfloor S/\log S\rfloor$ independent words. At the projection limit the true pair repeats the same uniform position in each group. Then $G=b'\log n\sim2S$. Give each individual letter only $d=o(\log S)$ outputs, with arbitrary fixed binary encodings of that letter and independent $1/4$ flips. With respect to the all-minus output law on one row let $\ell_i$ be the likelihood for changing position $i$ to plus. The $\ell_i$ are independent, mean one, at most $3^d$ and have second moment at most $3^d$. The two-row likelihood for one group against the product reference is $n^{-1}\sum_i\ell_i(U)\ell_i(W)$, hence its variance is at most $(9^d-1)/n$. Across all groups the chi-square divergence is at most $\exp(b'9^d/n)-1\to0$. Thus the pair and the product of its marginals approach one another in variation, so $A,F\to1$. By finite continuity take the strictly positive perturbation in HP113 sufficiently small at each size to preserve both limits and $G\sim2S$. The number of letters fits within $V$. This rules out sublogarithmic redundancy for this class of independent local noisy encodings on general positive transfers, even though (1) works with logarithmic redundancy. It says nothing against joint encodings.

For a normalized symmetric sign transfer with eigenvalues $1,e^{-E/m}$, $G=\log(1+e^{-BE/m})$. On a product of $O(S^3)$ signs with $E\ge\mu>3/C_*$ one gets $G\to0$ and $F\to1$. A lone sign with $E=S^{-2}$ also passes (2) although its physical contraction tends to one. For one sign for each nonzero momentum $j$ with $|2\pi j/S|\le m/B$, take $E_j=|2\pi j/S|$. Already these levels give $G\gtrsim(S/\log S)^3$, violating (2), as do the full nonzero massless oscillators of GA30 by the same count. For the finite sign products the proof with singleton cells, no erasures and a code at the actual number of letters applies verbatim. The oscillator comparison uses log heat alone.

[Finite checks](period114.py) · [output](PERIOD114.txt). These check the channel and prefix algebra in small controls, without claiming a four-dimensional simulation.

## 5. Source checks and decision

[Levent Alpöge's account with Claude](https://alpo.ge/remark.pdf#page=4), pp. 1, 3 n. 4, 4 items 8–10, 12 and 14–16, distinguishes theta-chain multiplicity of order $\sqrt X$, lift costs and divisibility, a common Bessel period and extra character averaging. In the [November mirror][nov], DecoratedLatticeProofs/IteratedThetaUnfoldingOfWeilDatumDescent.lean 15–16 uses the double step and rank-zero last steps. UnfoldingsOfChain.lean 23–28 supplies descent and collects the laws. TwistedOperators/BesselPeriodAscentOfTowerRungs.lean 15–41 requires a tower and three rung hypotheses, alternating the intermediate and Bessel steps to reach the even top. DecoratedLatticeProofs/SeeSawDoubleStepLinearRelationsPeriods.lean 82–149 keeps the two input normalizations, span, decay and local finiteness. It rewrites the double lift with two kernel factors and another scalar before exchanging finite sums and applying vanishing for each translate. Here averaging all output columns requires the Gram bound in §2, independently of the replication budget in §3.

Separately [the December distribution](https://math.mit.edu/~drew/alpoge-anon-claude/source/index.html) and [Andrew Sutherland's report](https://math.mit.edu/~drew/alpoge-anon-claude/project-zeros/index.html) identify the Alpöge–Anonymous–Claude release received 12 December. In the [December project-zeros mirror][dec], M40988.lean 12–16 defines the integrated fourth-power profile. M29208 18–39 separates weighted full and displaced comparisons. M71675 81–109 includes a joint auxiliary construction and the six premises for the scale step. M56340 291–350 first bounds a singleton, then uses nonnegative shares for the sum and their unit upper for separate errors. M62381 21–49 takes a ceiling square root with strict $\delta<1/2$ slack. M17011 11–86 bounds the cubic difference and integrates a majorant. M98999 12–109 retains nonnegative weights and separately charges displacement and the tail above the cutoff. M13249 24–37 assembles further inputs. Selected mirror readings only, no archive comparison or Lean replay. The two separate errors here are the multiplicative mesh loss and the erasure tilt. No arithmetic bound supplies either.

Targeted main and open-PR searches for Wilson and binary channels found no matching heat estimate. For the general filtered-measure background compare Yu. M. Kabanov, R. Sh. Liptser and A. N. Shiryaev on [predictable absolute continuity and singularity criteria](https://doi.org/10.1070/SM1979v035n05ABEH001615). The finite likelihood inequalities are derived above.

**Decision.** Keep (2) for rare histories. Test (5) at the actual crossing with both earlier soft restrictions still present, paying for each missing triangle but no logarithm on that count. A bound on the bare one-link correlation would pass even in the forbidden window. Neither the necessary early estimate nor the later vacuum test or interacting construction is established.

[nov]: https://github.com/homeowmorphism/riemann-hypothesis-original/tree/dfb571ff830b527224f1af09b00c7cccfc3b7ab3/src/Development/AbelianVarietyTheory/Proofs
[dec]: https://github.com/Deicyde/alpoge-dec14/tree/e4d4ff2f8631c051f6ddfc27bb8e47996bd4ff92/Arithmetic/project-zeros/src/P
