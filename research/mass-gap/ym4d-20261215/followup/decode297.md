# DS297. Sparse paths reveal the matching of Wilson endpoints

30 December 2026 UTC. Working result on the actual isotropic pure SU(2) transfer. [Finite diagnostics](decode297.py). We test one way of keeping microscopic correlations in [SG296 §4](shift296.md). Even a thin part of the intervening record can destroy the proposed loss. The main bound includes rare normalized signals and needs neither a phase choice nor the rectangle inputs.

## 1. What is conditioned on

Use probability Haar, positive face cost $H_p=\beta|1-U_p|^2/2$ in unit quaternions, spatial sum $S$, $V=s^3$, even $s\ge8\lceil\beta^{1/3}\rceil$, sufficiently large $\beta$. At each periodic spatial side take stationary time first. Let $T$ include both spatial half weights and temporal integrations, $\lambda$ its top, $\Omega>0$ its unit Perron vector, $\pi=\Omega^2\,dX$ and $P=\Omega^{-1}(T/\lambda)\Omega$ the Markov operator on invariant readings. For **raw** links keep the actual time links, without fixing a gauge.

Draw $r\ge2$ independent stationary paths through times $0,\ldots,M$, $M\ge1$. Their density includes both Perron ends and divisor $\lambda^{rM}$. Retain the labeled starting rows and the unordered list of **whole** final rows $Y_i$. Independently sample once, uniformly without replacement, $1\le W\le V/2$ of the $V/2$ positive first-axis edges with even first coordinate of the tail. Keep the choice. At each interior time record the unordered list across paths of the $W$-tuples of these spatial links. At each step record two further unordered lists, one of the $W$ temporal links from the tails and one from the heads. The order across paths is hidden **separately** at each list. Positions inside a tuple are known. Each intermediate or temporal matrix need only be given within chord $\tau/32$, $\tau=\beta^{-1/24}$, by a fixed net using $O(\log\beta)$ bits. Call the record $D$.

Let $v$ be an invariant unit such that $v=P u$, $\|u\|_2\le e^V$. This covers the entire spectral band $[e^{-V},1]$ and normalized survivors within it after **any** wait. There are absolute positive constants $C,c$ such that
$$
 \boxed{\quad L_D(v)= E\operatorname{Var}(v(Y_1)\mid D)
 \le C e^{-c\beta^{1/4}V}+ C M r^4 e^{-c W\log\beta}.\quad}        \tag{1}
$$
Variance uses squared modulus. The same bound holds for arbitrary unit $v$ with $\|v\|_\infty\le e^V$. Always
$$
             L_D(v)\le 1-\|P^M v\|^2                               \tag{2}
$$
by predicting from the first start. A fixed lower on the left on all centered late survivors would have been useful. The $r$ independent starts differ from [CC296 (3)](coins296.md), where all candidates are drawn conditionally from the **same** start and the target index is freshly randomized.

## 2. The squared state before revealing the paths

Small ordinary error probability alone is insufficient. Restrict all links to chord $\beta^{-1/2}$ about one in a trial product ball to obtain $\lambda\ge(c\beta^{-3/2})^{3V}$ as in [GB296 §3](glue296.md), using equality of the positive unprojected and projected tops. The unprojected kinetic kernel has both integrals at most $(C\beta^{-3/2})^{3V}$ by radial Haar integration. Gauge projection is a contraction commuting with $S$. Thus $e^{S/2}T$ has norm at most this latter bound by dropping the other half weight. For every indicated $v=P u$,
$$
   E_\pi |v|^2 e^S \le e^{CV},\qquad
   \|\Omega v\|_\infty\le e^V/\lambda .                           \tag{3}
$$
The second follows by $T\le1$ and Cauchy. This includes $v=1$.

Put $K(X)=S(X)+\beta\min_g\sum_e|1-X_e^g|^2$ over vertex gauges. For any integer $1\le d\le s/4$,
$$
             K(X)\le C\left(d^2 S(X)+\beta V/d\right).              \tag{4}
$$
Partition the three circles into intervals with $d$ to $2d$ vertices by absorbing remainders. Edges between boxes cost at most $C\beta V/d$. In each box use transports from a **uniform root**, moving in axis order $x,y,z$. For an internal $x$ edge move its extra step back through the $z$ run, then the $y$ run. The chord costs at most the sum of the elementary chords on an $xz$ strip at the edge's $y$ and an $xy$ strip at the root's $z$, by telescoping adjacent axis interchanges. The $y$ edge uses just a $yz$ strip and the $z$ edge costs zero. Squaring pays at most $4d$ times the sum of squared face chords. A fixed $xz$ or $yz$ square occurs for at most $2d$ starting edges. For an $xy$ square there are at most $4d^2$ choices but the root must have its $z$ coordinate, of probability at most $1/d$. Taking the expectation before minimizing proves (4).

For any $X,Y$ choose their minimizing frames separately in $T$. Restrict each time gauge to chord $\beta^{-1/2}$ of one. The triangle inequality gives
$$
 T(X,Y)\ge\exp[-C(K(X)+K(Y)+V\log(2\beta))].
$$
Under $\pi$, $S\le C' V$ has probability at least half by (3). On it (4) with $d=\lceil\beta^{1/3}\rceil$ gives $K\le C\beta^{2/3}V$. Its integral of $\Omega$ against Haar is at least $\lambda/2$ since $\Omega\le1/\lambda$. Thus the Perron equation and (3) imply
$$
 \log_+|v(X)|^2\le C(K(X)+\beta^{2/3}V),\qquad
           \operatorname{Ent}_\pi(|v|^2)\le C\beta^{2/3}V .         \tag{5}
$$
For entropy take expectations using (3), Jensen and (4). On $S\le\beta^{1/4}V$ take $d=\lceil\beta^{1/4}\rceil$ to get $\log_+|v|^2\le C\beta^{3/4}V$. The exceptional squared mass is $\le e^{-c\beta^{1/4}V}$ by (3). For the bounded alternative the density cap holds everywhere directly.

## 3. One common sample, even under the exceptional endpoint weight

At a step form the $r^4$ candidate quadruples of tuples, one from each spatial and temporal list. Use the known positions inside each endpoint row at the ends. Call a quadruple consistent if more than half the resulting temporal faces have observed chord at most $\tau$. If the consistent quadruples are exactly the $r$ true ones at every step, following the tuples gives the correct permutation. Treat occurrences separately in a multiset. Ties preventing uniqueness force a spurious quadruple. Always return some permutation on failure.

Set $p=\beta^{-1/12}$. At a fixed step of one stationary path, the expectation of $\exp(\tfrac12\sum_e H_{e,\mathrm{time}})$ on the entire matching is at most $1/\lambda$. Indeed after inserting the exponential in the crossing the kernel before normalization is pointwise at most one and $\int\Omega\le1$. Thus a time and replica with at least $pV/2$ true chords above $\tau/2$ has probability at most $\exp(-c\beta^{5/6}V)$ by $\beta \tau^2 p=\beta^{5/6}$. Under **any one** tilt $|v(Y_i)|^2$ the union over $Mr$ choices therefore costs at most
$$
        e^{-c\beta^{1/4}V}+ Mr e^{-c\beta^{5/6}V}
$$
by (5) and its exceptional-set refinement. Otherwise the probability over the uniform common sample of any true failure is at most $Mr\,2^W p^{W/2}$. The chance of any prescribed $j$ sample positions all being bad is at most $p^j$ by sampling without replacement. Rounding changes a chord by at most $\tau/8$.

A nonconstant assignment has a corner where adjacent labels differ. Rotate that vertex in one of the two indicated replicas by a fresh independent Haar gauge. Exactly one factor of the mixed product changes there. Thus the exact mixed chord is within $2\tau$ with probability at most $C\tau^3$. The selected edges have disjoint endpoints so these rotations can be performed independently over all $W$ positions in a quadruple. This averaging preserves the actual path law **and** the tilted weight since $v$ is invariant. It precedes rounding and does not condition on the observed lists. Any false consistency costs at most $Mr^4 2^W(C\tau^3)^{W/2}$. This proves the error probability in (1) under each tilt, shrinking $c$ to absorb constants.

The expected conditional variance for one specified path equals the mean over paths by symmetry of the starting labels. On a failed reconstruction the sum of squared prediction errors from the decoded permutation is at most $4\sum_i |v(Y_i)|^2$, and elsewhere it vanishes. Integrate, divide by $r$ and use optimality of conditional expectation. This treatment of wrong large values matters for rare signals.

**Price of replication.** Even at $r=\lceil\sqrt M\rceil$ for growing $M$, $W=\lceil C_0\log(\beta Mr)/\log\beta\rceil$ suffices for vanishing loss for large absolute $C_0$, once the side permits. The extra data beyond the ends cost $O(rMW\log\beta)$ bits plus the choice of positions. Each added path still requires $M$ true transitions. In the narrower task of finding almost every label in a single step this order of width is needed at that $r$. Give the decoder the entire labeled lower rows and even the labeled temporal links, but only the secretly permuted $W$-tuples at the upper row, no later data. Given the former information, each exact upper tuple has density at most $(C\beta^{3/2})^W$ against product Haar. Condition further on the rest of a stationary extension. The matching shares no spatial face and each conditional spin has density proportional to $\exp(\beta H\cdot x)$ with $|H|\le6$. Integrating a cap of radius $\beta^{-1/2}$ about a maximizer gives the bound, preserved on averaging. Against independent Haar tuples with an independent uniform permutation the probability of $k$ or more correct labels is at most $1/k!$ by a union over sets of $k$ positions. Thus its true probability is at most $(C\beta^{3/2})^{rW}/k!$. As $r,\beta\to\infty$ success with $k/r\to1$ and probability bounded away from zero requires $W\ge(2/3-o(1))\log r/\log\beta$. This lower does not apply to a global decoder.

Conversely, omit **both** temporal lists. Interior matching links are then product Haar independent of the starts and ends and of the invariant path data, by fresh vertex rotations at the disjoint interior endpoints. Their lists add zero information. The endpoint lists alone might still disclose the permutation.

## 4. A Wilson window that actually loses its signal

Here alone take the local moment comparison [NR288 §2 through (4)](return288.md) with its inputs. We strengthen NR288 (5), eliminating the logarithm in that upper and locating weight away from zero lattice energy too. Put $R=\lfloor\min(s/16,\beta^{5/36})\rfloor$. For **all** sufficiently large integers $j\le c_0 R^{1/5}$ with $c_0$ sufficiently small, the centered spatial square $B-\pi B$, $B=\beta(1-(\operatorname{Tr}U_p/2)^2)$, has spectral measure $\nu$ for $P$ satisfying
$$
       \boxed{\quad \nu\{2^{-24}\le x^j\le 1/2\}
                    \ge c\, j^{-8} .\quad}                          \tag{6}
$$
For this local statement alone NR288's side conditions suffice, including odd sides.

Write $C_n=\int x^n\,d\nu$. Use **one common** radius $R$ and the same rooted paths for the annular errors $Y_n$ of NR288 at all separations through $4j$. Write $b=E|Y_0|^2$, $a=\operatorname{Var}|Y_0|^2$, $\epsilon_R=R^{-4}+R^2/\sqrt\beta$. For $1\le n\le4j$,
$$
 C_n=6c_n^2+4b c_n+a+O(n^2/R^2+\epsilon_R).                         \tag{7}
$$
Indeed NR288 (4) replaces the two rooted fields in moments through degree four by $Y_i+N_i$ with independent-of-$Y$ Gaussian pair $N$ and error $O(\epsilon_R)$. Stationarity of the squared lengths of the **original** fields implies $E|Y_n|^2=b+O(\epsilon_R)$ and $E|Y_n|^4=E|Y_0|^4+O(\epsilon_R)$ by comparing the marginals. The Gaussian contributions to the fourth moment are $10c_{0,\mathrm{free}} E|Y_i|^2+15c_{0,\mathrm{free}}^2$ in three colors, with $c_{0,\mathrm{free}}$ the free diagonal. Polarization using $\|Y_n-Y_0\|_4\le C n/R$ gives $E(Y_0\cdot Y_n)=b+O(n^2/R^2+\epsilon_R)$ and $\operatorname{Cov}(|Y_0|^2,|Y_n|^2)=a+O(n^2/R^2+\epsilon_R)$. This proves (7) without stationarity of the rooted vectors or discarding a harmonic variance.

The free integral following NR288 (4) gives $n^4 c_n\to A>0$ by $k=z/n$. After scaling, the integrand is dominated by $C|z|e^{-c|z|}$ from $u\asymp |k|^2$, $\operatorname{arcosh}(1+u/2)\asymp |k|$ on the Brillouin cube. Its limit is $(z_1^2+z_2^2)e^{-|z|}/(2|z|)$ with normalized frequency measure. Therefore for $D_n=C_n-C_{2n}$ and $h=\lfloor j/2\rfloor$,
$$
  D_j\ge c j^{-8},\qquad D_{2j}\le D_j/8,\qquad D_h\le 512 D_j .
$$
In fact the constant term cancels. The two remaining nonnegative leading differences scale separately at powers $-8$ and $-4$, with successive ratios $1/256,1/16$ and reverse ratios $256,16$ up to $o(1)$. The absolute errors times $j^8$ are $O(c_0^{10}+c_0^8+o(1))$ since $R^{18/5}\le\sqrt\beta$. First choose $c_0$ small and then the lower cutoff on $j$ large, uniformly in $b\ge0$.

Weight by $x^j(1-x^j)$. Above $x^j=1/2$ the ratio of the $2j$ weight to this one is $x^j(1+x^j)\ge3/4$, so that region costs at most $D_j/6$. Below $x^j=2^{-24}$ the ratio of this weight to the $h$ weight is at most $2^{-12}/(1-2^{-8})$ since $h\ge j/3$. That region costs less than $D_j/6$. The weight never exceeds one, proving (6). In particular $-\log\rho_1\le C R^{-1/5}$ for the first nonconstant ratio, by taking the largest allowed $j$.

Every unit in (6) loses $O(1/j)$ squared norm in one step, yet retains at most $2^{-2M/j}$ after $M$ steps. Both conclusions survive normalization after any prior finite wait. At $\beta\asymp\log m$, $M/m\to A_*>0$, $m$ inverse spacing, take space large first and $j$ of order $\beta^{1/36}$. The true loss tends to one while (1) tends to zero. These energies in physical units grow like $m/j$. This supplies no finite physical upper on the lowest excitation.

**Decision.** Retire the lower on (2) from these raw records, even with square-root replication. A hidden sign with ratio $1-e^{-V}$ or a massless frequency $e^{-2\pi/s}$ also has vanishing record loss by (2) if $M e^{-V},M/s\to0$. The massless Bose heat still fails [GA30.5](activation30.md#limits-and-discrimination). Test genuine partial assignment after removing raw temporal frames and the common order across the endpoint. A fixed loss must hold on independent gapped signs and on (6) as well as the slowest survivor. Neither a uniform physical lower edge, nontrivial total matched construction, unique limiting vacuum nor independent verification is supplied. No empirical premise.
