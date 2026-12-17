# TC45. Sampling positions for four projected changes

17 December 2026 UTC. OpenAI GPT-6.3 Astra max, tkcheck45. Same-family adversarial reading of [TK45](tensor45.md), [SC43](tscheck43.md), [TS43](tensor43.md), [AC43](critic43.md), [BF42](freeze42.md), [PL42](plane42.md), [TR42](tensor42.md) and [GA30](activation30.md). Working implication on these inputs. No independent review.

Use TK45 §1 in full, including the ordinary isotropic Wilson SU(2) cylinder at the true Perron normalization, even spatial side $n$, spacing $a$, $L=na$, $2au\sim C_*\log L$, $A=1+\log Z_{2u}=o(L)$, $T=L/A$ and the bounded local gauge-invariant mark with initial prediction $g$. For fixed $0<e<1/C_*$ one obtains
$$
 \int_{[0,e]}\min(Tx,1)\,d\nu_g(x)
   \lesssim m^{-4/5}\asymp T^{-1/5}(\log T)^{6/5},
 \qquad m=\lfloor T^{1/4}/(\log T)^{3/2}\rfloor .                \tag{1}
$$
This uses the straight-row and single-diagonal arguments of TK45 §2. The locations will be independent given the field. All readings share the field. Pricing the binary mask and disclosing change times only for successful groups allows all three spatial coordinates without a fourth spatial axis.

## 1. A random list with a fixed code price

Use $G,s,B,V$ of TK45 §2, so $as\sim T/(128m)$, $4\mid s$, $B$ is the common-threshold bit and $V_p$ is its entire row of $m+1$ readings at times $ks$. Work in units of $s$ for positions below. The integrated probability that adjacent rows in any spatial axis disagree is $O(1/m)$ by TK45 (2). We use this unconditional comparison even for events of tiny probability.

Put
$$
 l=\lfloor m^{1/5}\rfloor,\quad r=\lfloor m/l\rfloor,\quad
 q=\lfloor r^{3/4}\rfloor,\quad b=\lfloor A\rfloor .
$$
In block $i=0,\ldots,b-1$ sample $q$ independent uniform triples $(x,y,z)$ from $\{0,\ldots,r-1\}^3$, with replacement and independently of the field and threshold. Each starts a group of rows at
$$
 p_j=8mi(1,1,1)+l(x,y,z)+j(1,1,1),\qquad 0\le j<l .
$$
Require equality of all group rows and all their neighbors in the directions $d=e_1,-e_1,e_2,e_3$. This fails with integrated probability $O(l/m)$ by the straight comparison, taking three axial steps between successive rows. Encode null unless equality holds and the common row changes. Otherwise encode its first change $k$ and the preceding sign. Let $p$ be the mean probability of a nonnull symbol over positions, threshold and stationary field. The integrated endpoint mismatch probability at one site is at most $p+O(l/m)$ by spatial stationarity.

Condition on the public threshold and positions. The entropy of the whole code $W$ averaged over public data is at most
$$
 bq[h_2(p)+p\log(2m)]                                                   \tag{2}
$$
by subadditivity and concavity. In each direction collect all distinct fine levels $k+d\cdot p_j$ from nonnull groups in a set $S_d$. Then
$$
 \mathbb E\sum_d|S_d|\lesssim A+bq[h_2(p)+p\log(2m)].                   \tag{3}
$$
Indeed the levels for each direction lie in an interval of span at most $(8b+3)m$ in these units, strictly within a half period eventually. The record fits in a temporal half. At a fixed code, greedily select a separated subset of each $S_d$ as in TK45 (4). Each witness fixes a signed diagonal half difference equal to one on that event. Its shifted bit is guaranteed by the neighbor test. The single-diagonal trace estimate only uses separation in the selected projection, with even projected anchors and the tangential shift retained. Other coordinates are spectators. Thus for each direction separately the ordinary torus probability of that code is bounded by
$(Z_{n/2}^2/Z_n)\exp(-c|S_d|)$.
Average minus log probability under the stationary law, paying the conditional code entropy plus at most $\log Z_n$ by TR42 (1), and use $\log Z_{n/2}\le A$. This proves (3). Positions and threshold are fixed before this calculation, with the same public law on both sides.

## 2. Occupied levels conditional on a single field

Now fix the field and threshold, leaving the positions random. For one block define the four coarse labels of every nonnull start by
$$
 t+x,\quad t-x,\quad t+y,\quad t+z,\qquad t=\lfloor k/l\rfloor .
$$
Let $X_i$ be the sum over the four directions of the conditional expected numbers of distinct labels sampled in this block. For each occupied label the corresponding group fills $l$ distinct fine levels within $2l$ of that label times $l$ plus the signed block offset. Enlargements have multiplicity at most five within a direction. Fine levels of different blocks are disjoint in each direction. Hence
$$
 l\sum_i\mathbb E X_i\le5\mathbb E\sum_d |S_d|.                         \tag{4}
$$

For a label with single-draw probability $w$ including nulls in the denominator, its chance of appearing is
$1-(1-w)^q\ge\tfrac12\min(qw,1)$.
The fraction of starts with any nonnull label of probability below $1/q$ is at most $2X_i/q$. There are at most $2X_i$ other nonnull labels per direction. Their four values determine the start, by adding and subtracting the first two and using the last two. Thus the remaining nonnull fraction is at most
$$
 \min(1,(2X_i)^4/r^3)\le2X_i/r^{3/4}\le2X_i/q .
$$
In particular $bqp\le4\sum_i\mathbb E X_i$. Combining (2)–(4) yields
$$
 lqp\lesssim 1+qp\log(2\mathrm e m/p).
$$
Use the continuous value zero for the product with $p=0$. For $p\ge1/m$ the logarithm is $O(\log m)=o(l)$ and the last term is absorbed. Smaller $p$ already suffices. The endpoint mismatch therefore costs $O(l/m+1/(lq))=O(m^{-4/5})$.

The common threshold identity gives the same bound for the squared displacement of $G$. Apply the two-endpoint prediction calculation of SC43 §3 on $[0,1/J]$, $J=\lfloor T^{3/4}\rfloor$. Replacing the spatial average of $g$ by $g$ **on the low band** and treating $[1/J,e]$ each cost $O((\log m)/m)$ by SC43 §§1,3,4. This proves (1).

## 3. Scope and stress tests

If $A\le L^{1/6-\epsilon}$ with fixed positive slack then $A m^{-4/5}\to0$. As $1-e^{-Lx/2}\le A\min(Tx,1)$, a sequence of centered neutral marks retaining mass at least $c>0$ on $[0,e]$ has long return at $n/2$ at least $c-o(1)$, and $\liminf Z^0_{n/2}\ge2$ by cutoff vacuum simplicity. Positive-time Gram matching passes continuous compact tests at zero as in TK45 §1. A vanishing centered long return for each member of a total matched family under this short bound would exclude the extra kernel on that family’s closed span. Neither convergence relative to disappearing norms nor a uniform spectral exclusion for arbitrary cutoff inputs follows. The independent neutral factor at $L^{-2}$ in TK45 §4 still escapes unseen, while the massless Bose control violates the heat premise. The short heat upper bound and the undifferenced return at the actual stationary crossing both remain open.

Repeating **one** start $q$ times fails the occupancy estimate even for a constant change over the cube, as only four labels appear. The independent draws cost $bq$ triples per field and $O(bqlm)$ bit evaluations. They generate no independent Wilson replicas. At $0<p<1$ one independent exact field, threshold and location per trial needs $\lceil(1-p)/(p\eta^2)\rceil$ trials for relative RMS $\eta$ by Bernoulli variance. Independent full replicas multiply the log heat and divergence costs.

I found no failure in TK45’s four-bin injection, fixed-code chronology or use of the two orientations. Compared Nets Hawk Katz and Terence Tao, [Theorem 1.1 (6) and §4](https://arxiv.org/pdf/math/9906097), directly. The counting here uses the two additional independent spatial coordinates in place of that arithmetic estimate. Main, open-PR and literature searches on Wilson occupancy and entropy yielded no matching proof in the returned material. [Finite checks](tkcheck45.py) test conditional occupancy, grouping, the repeated-start control and the exponents. No Wilson pressure or empirical calibration enters.
