# CT192. A finite-circle test for smeared lines in a private corridor

26 December 2026 UTC. Working argument, same lineage. Use the ordinary four-dimensional isotropic pure SU(2) Wilson measure on even periodic rectangles with periods at least eight, probability Haar and action $\beta\sum_p h_p$, $h_p=1-\operatorname{Re}U_p$ in unit quaternions, $\beta\ge2$. [TC106 §§1–3](tube106.md) spread a center flip over a winding row tube and controlled arbitrary second-norm tests against the physical transfer. Here the goal is the bounded physical words of [IP191](offset191.md), including contractible loops and spacetime smearing. We use the actual surrounding faces, allow frames built from paths other than a tree and obtain a smaller cost. The physical spectral edge remains open.

## 1. Domain and bounds

Use an embedded straight corridor of length $m$ steps in one coordinate, with transverse vertex box $[0,b-1]^d$ for $d=2$ in a three-dimensional row or $d=3$ in spacetime. For definiteness take each length at most half its period. Choose $2\le L\le m$, put $r=\lfloor m/L\rfloor$, and use $r$ successive length-$L$ blocks. In each block free every internal longitudinal edge and every internal transverse edge at levels $0<k<L$. Keep the common end planes fixed. Let $\mathcal Y$ be the record of exactly the remaining links. No face contains free edges from two blocks. Given $\mathcal Y$ the block densities $p_i$ relative to product Haar are independent factors, with all their incident faces charged.

Use a real $|F|\le1$ such that in **each** block

* internal vertex gauges at $0<k<L$ applied to the free links alone leave $F$ invariant,
* multiplying all longitudinal links of the last step by $-1$ changes $F$ to $-F$.

These are identities of functions. The probability need not have the flip symmetry. A gauge-invariant reading of all internal edges, continued through the ends and using no omitted links incident at interior vertices, has the first property. An odd number of fundamental crossings gives the second for loop products, including arbitrary even corrections. A projected weighted sum of parallel path transports inherits their common central sign if weights are even and the projection is odd, with a covariant path chosen on zero. Induction applies to repeated local staple averages when every replacement has the same cut parity and the entire input stays in the stated support. This holds, for instance, for a long side of a contractible rectangle with enough transverse room for all iterations and the cuts away from both corners. A stencil reading exposed side links or another strand crossing the same cut needs a fresh check. Center-even words are not covered.

There are absolute constants such that for $H>0$
$$
 E\,|E(F\mid\mathcal Y)|^2
 \le \varepsilon=\exp[-r e^{-H}/2]+D/H,\qquad
 D=C(\beta b^2/L+L b^3).                                      \tag{1}
$$
With $L\ge b$, $b\le\beta^{1/4}$ and the rectangle perimeter input below one can use
$$
                   D=C b^2(\beta/L+L\log^C(2\beta)).             \tag{2}
$$
The same right sides bound $|E(FG)|$ for every $\mathcal Y$-measurable $|G|\le1$, hence twice those bounds suffice for centered covariances. In particular a disjoint reflected copy qualifies. For both dimensions there is a stronger tail estimate on the [RC55 §3](rare55.md) input, on its ordinary spatial cube times a temporal circle, with four-volume $V\ge\log\beta$,
$$
 \varepsilon=\exp[-r e^{-H}/2]+\exp(-c r L b^2),
 \qquad H=C(\beta b^2/L+L b^4).                                \tag{3}
$$

Suppose $\beta\to\infty$ and $\liminf(\log m)/\beta>0$. Choose $L$ by rounding up $\sqrt{\beta/b}$ in (1), or $\sqrt\beta$ in (2), and $H=\tfrac12\log r$. Then the predictions and separated returns vanish for $b=o(\beta^{1/5})$ in (1), or $b\le\beta^{1/4-\xi}$ for fixed $0<\xi<1/4$ in (2). In (3) take $L=\lceil\sqrt\beta/b\rceil$. For $b=o(\beta^{1/6})$ the upper is $\exp(-m^{1-o(1)})$. Thus even polynomial total absolute coefficients on both sides, including arrays of time translates, give zero separated covariance in (3) whenever the other side avoids the free links term by term. Here $m$ may be a fixed positive fraction of the physical inverse spacing in lattice units. The running is a hypothesis.

## 2. An overlap that does not require good sets to be invariant

Suppress the block index. Let $T$ be any product-Haar preserving bijection of the free links that reverses the sign of $F$ with all other links fixed. For $p\propto e^{-A}$ put
$$
 q=\min(p,p\circ T),\qquad u=(q+q\circ T^{-1})/2,\qquad
 a=[A\circ T-A]_+ .
$$
Then $0\le u\le p$ and $\int F u=0$ by substitution. Also $u/p\ge e^{-a}/2$. One can average $u$ over a fixed list of twists with probability weights and use the corresponding average $a$ by Jensen. Conditional factorization and expansion, integrating out a factor $u_i$ whenever present, give
$$
 E(F\mid\mathcal Y)=E(FR\mid\mathcal Y),\qquad
 R=\prod_i(1-u_i/p_i)\le \exp[-r\exp(-\textstyle\sum_i a_i/r)/2]. \tag{4}
$$
In particular $E|E(F\mid\mathcal Y)|\le ER$. For general square-integrable odd $F$ the first norm is at most $\|F\|_2(ER)^{1/2}$. Splitting at $\sum a_i=rH$ proves the assertions once we show $Ea_i\le D$ or the indicated tail. There is no independence assumption on the unconditioned costs.

## 3. The twist and a strip estimate

At each interior vertex $v$ let $T_v$ be parallel transport from one common interior root to $v$ on prescribed paths in the interior graph. Use the empty root path. Set $z_k=\exp(\mathbf i\pi k/L)$ in a fixed imaginary unit, $g_v=T_v^{-1}z_kT_v$ at level $k$ and $g=1,-1$ on the initial and final planes. On every free edge replace $x_{vw}$ by $g_v x_{vw}g_w^{-1}$. This is an interior gauge followed by the indicated center flip. The map preserves product Haar even if the paths do not form a tree. Indeed in the interior graph use coordinates consisting of transports from the root on a spanning tree and the remaining edges in those frames. They have product Haar by successive translations. Each prescribed transport is its tree transport multiplied on the left by a function of the framed edges. Thus these prescribed transports can replace the tree transports. The framed edges are simultaneously conjugated by the fixed root $z_{k_*}$, and the prescribed transports change to $z_{k_*}z_k^{-1}T_v$ by telescoping. The edges incident at the end planes undergo fixed translations conditional on the interior. This also gives invertibility.

Fully internal faces are unchanged in real part. A changed face extending outside has one free edge $e$, and there are at most $C L b^2$ such faces. In spacetime these edges are tangent to a transverse boundary face of the corridor. In a row all free edges may be exposed. For $Y_e=T_v x_{vw}T_w^{-1}$ on interior edges,
$$
 |x'_e-x_e|\le\pi/L+2|Y_e-1|.
$$
At an end edge $\pi/L$ alone suffices by centrality. Since $2h_p=|U_p-1|^2$, the positive increase per such face is bounded by $C\beta(h_p+L^{-2}+|Y_e-1|^2)$, omitting the last term at the ends.

Use [UT188i (2)](uniform188i.md) for $E h_p\le C/\beta$. Also for any $1\times t$ axis strip
$$
                     E|W_{1,t}-1|^2\le C t/\beta.                 \tag{5}
$$
This is the implication of [E. T. Tomboulis and L. G. Yaffe, Appendix I, (A1.3), pp. 330–331](https://scispace.com/pdf/finite-temperature-su-2-lattice-gauge-theory-530spmhqyk.pdf#page=18). Here is a direct normalization check. Take the long direction as time, period $N$. On the unprojected row space use the positive operator $U=D C D$ with spatial half weights and product crossing $C$ of [OL188i §1](link188i.md). It commutes with vertex gauge projection $P$. In temporal gauge put the seam outside the $t$ steps. The four real coordinates $X_j$ of the short link act by multiplication. With $w_t=E\operatorname{Re} W_{1,t}$,
$$
 w_t=\sum_{j=1}^4\operatorname{Tr}(P U^{N-t} X_j U^t X_j)/
                                     \operatorname{Tr}(P U^N),\quad 0\le t<N .
$$
The one remaining integration over seam gauges is precisely $P$. In a simultaneous eigenbasis this is a positive mixture of $(\lambda_\ell/\lambda_i)^t$ with weights $\lambda_i^N|\langle i,X_j\ell\rangle|^2/\operatorname{Tr}(PU^N)$ for invariant $i$ with $\lambda_i>0$. They sum to one since $\sum X_j^2=1$. Thus $w_t\ge w_1^t$ by Jensen, giving (5) since $0\le w_1\le1$.

Choose a corner line as spine, starting at level one. Follow it to each interior level and use transverse paths in coordinate order. Each $Y_e$ after common-prefix cancellation is a product of at most three conjugated strips of length at most $b$, by commuting one edge through the remaining runs. The triangle inequality and (5) give $E|Y_e-1|^2\le C b/\beta$. Summing proves (1).

## 4. Two ways to improve the estimate

**Short rectangle perimeter input.** Assume $E|1-W|^2\le C s\log^C(2\beta)/\beta$ for axis rectangles of longest side $s\le 2b$, as in [MV40 (1)](margin40.md) on its inputs and period margins. We use only $b\le\beta^{1/4}$, also within [SR40](surface40.md). Split the interior longitudinal levels into chunks of $b$ vertices and a possible shorter last chunk. Reach each chunk's first corner by the common longitudinal spine. From this corner to a vertex, take successive lower corners of the nested dyadic cubes containing the vertex in chunk coordinates, starting at the dyadic ceiling of $b$ and ending at side one. Join successive corners in coordinate order. These monotone paths stay in the chunk.

For an exposed interior edge within a chunk, let $s$ be the smallest common dyadic cube side for its endpoints. After deleting the common prefix, the two paths to the upper endpoint, one with the positive edge appended, are monotone from the same corner and have $O(\log(2b))$ runs. Sorting each to canonical coordinate order uses $O(\log^2(2b))$ swaps of adjacent runs. Each swap changes the product by a conjugated rectangle of side at most $s$. For edges joining chunks use the earlier chunk's first corner, the intervening spine and $s=2b$ in the same argument. Thus $E|1-Y_e|^2\le C s\log^C(2\beta)/\beta$. For each dyadic $s$ there are $O(L b^2/s)$ such exposed edges provided $L\ge b$. In a row, within a chunk they cross a grid plane of spacing $s/2$ in one of three directions. In spacetime count on each of the six boundary faces separately in its three tangential directions. Chunk joins contribute $O(L b)$ edges. Sum over scales and absorb the logarithm to obtain (2) for $L\ge b$, as used above.

**An exponential tail in both geometries.** Average the twists of §3 over a uniform transverse spine vertex $u$, still using coordinate order. Number the longitudinal coordinate zero and the transverse coordinates $1,\ldots,d$. For each charged discrepancy the squared triangle bound costs $C b$ times the sum of $h_p$ on its strips. A given face on a strip in directions $i<j$ has expected multiplicity at most $b$ at the corresponding step or level. Indeed, commuting the positive edge in direction $i$ past the run in direction $j$ fixes transverse coordinates $1,\ldots,j-1$ of the edge base and $j+1,\ldots,d$ of the spine. Thus at most $b^{d-j+1}$ candidate edges are charged with probability at most $b^{-(d-j)}$ each. Backtracking cancels when the spine is away from a corner. The sum of the expected multiplicities over all faces per block is at most $C L b^3$, since each of $O(L b^2)$ exposed edges uses $O(b)$ faces. Including mixed faces and bounded incidence, we have deterministic weights
$$
 \sum_i a_i\le C\beta(r b^2/L+\sum_p w_p h_p),\qquad
 0\le w_p\le C b^2,\qquad \sum_p w_p\le C r L b^4 .
$$
[RC55 §3](rare55.md) gives $E\exp[(\beta/12)\sum_{p\in S} h_p]\le\exp[(62+6\log\beta/V)|S|/6]$ for any set $S$. This also holds for weights in $[0,1]$ with $|S|$ replaced by their sum, by convexity of the log moment generating function applied to the integral over threshold sets. Apply this to $w_p/(C b^2)$. Exponential Markov at a sufficiently large multiple of $r L b^4$ for $\beta\sum w_p h_p$ gives (3).

## 5. What remains

The mechanism differs from multiplying conditional single-link estimates on a straight bare side, as in [Sourav Chatterjee, Lemmas 12.2–12.3](https://arxiv.org/pdf/2006.16229#page=32), and from the single-section products of [PF106 §1](period106.md). Neither (4) nor the perimeter input controls a decoder using only center-even shapes. An exposed side link also breaks the argument. A path exiting the channel can bypass its selected cut and a closed path crossing twice has positive flip parity. In a separate control append a stationary sign with transition $\Pi+e^{-aE}(I-\Pi)$ at spacing $a$, $\Pi$ uniform refresh. The tube argument survives unchanged. The centered sign has return $e^{-ajE}$, with limit $e^{-tE}$ for fixed $E>0$ and one for $E\to0$ at $aj\to t>0$. Thus vanishing of these tests can coexist with both spectral behaviors. Next test center-even relative loop shapes and smearing with width comparable to a physical distance. A positive separated lower, total matching, unique vacuum and physical gap are open.

[Finite checks](corridor192.py) test field-dependent frames, center parity, a side-link failure, the averaged strip multiplicities and the overlap algebra. No independent verification. Searches on main and open PRs for Wilson tube smearing, corridor center twists and dyadic gauge, and a targeted literature search on reflection positivity and perimeter bounds, identified no further input used here. No priority claim.
