# MT295. One norm estimate for linear combinations of moving SU(2) tubes

30 December 2026 UTC. Working extension of [TW295 (3)–(6)](wind295.md), including its [ST227 (2)](tilt227.md) input. [Finite checks](mobile295.py). Same lineage. No empirical input.

## 1. Different positions and arbitrary cancellations

Use the normalized invariant Wilson transfer $P$, limits and block rotations of TW295. Take a finite catalogue of axis-aligned blocks of that type in the spatial torus. The side parameters $a,b,t$ are fixed, the positions and orientations may differ. Each block has one fixed choice of oriented longitudinal direction, transverse comb convention and imaginary axis. Declare a conflict if two blocks share an internal link or have internal links on the same face. Let $D\ge1$ bound the largest **closed** neighborhood size in this graph. For example the catalogue of all translates in all six permutations of the three positive axes has
$$
             D\le 6(2t+2d+7)^3,\qquad d=\max(a,b),
$$
by counting possible origins of conflicting boxes on the torus.

Specify $H\ge1$ lists, each containing at least $B$ distinct catalogue entries. No joint separation of these lists is required. For list $h$ take arbitrary gauge-invariant row tests $F_h$ which satisfy
$$
                    F_h(T_i x)=-F_h(x)
               \quad\text{for every block } i\text{ on list }h .
$$
This can be tested by the support and outgoing cut rule of TW295 §1. The transformation acts only on the internal links at row zero. A list can use different transverse positions at different sections. No condition is imposed on the readings under rotations off their own lists.

Let $\mathcal L$ be the closed linear span of all these tests. Put
$$
 J=\lfloor B/D^2\rfloor,\qquad L=\lfloor J/(2D)\rfloor,\qquad
 \delta=e^{-C(\beta N/t+Nd^2t)},\qquad N=ab
$$
as in TW295 (4) for the last exponential. If $L\ge2$ and $H\exp[-J/(8D)]<1$, then
$$
 \boxed{\qquad
        \|P|_{\mathcal L}\|\le
            H e^{-L\delta/4}+C H e^{-c L Nt}.
 \qquad}                                                        \tag{1}
$$
The estimate uses the **norm of the combined reading**, with no Gram lower or bound on the number of summands from any one list. In particular it survives exact or near linear dependence between the subspaces. It does not follow by applying the one-tube estimate and a triangle inequality to the summands.

### Fix a separated subcollection before looking at the field

Give each catalogue block an independent uniform priority and keep all strict local maxima. These form a separated set. Within any one list greedily extract $J$ vertices with disjoint closed neighborhoods. Each selection excludes at most $D^2$ vertices at distance at most two. On the extracted vertices the keep events are independent, each with probability at least $1/D$. The chance of fewer than $L$ survivors is at most $\exp[-J/(8D)]$. Indeed apply Markov to $2^{-S}$ for their count $S$, using $(1-\log 2)/2>1/8$. A union bound gives one deterministic separated subcollection meeting **all** lists in at least $L$ positions. Discard surplus positions in each intersection, retaining a set $I_h$ of size $L$ for its argument. A block in several intersections has just one update.

### Pair once before choosing the summand

Condition off the whole fixed separated subcollection. The internal conditional measures are independent. In each use the paired and residual measures of TW295 §4. At fixed exterior the paired part at $i$ integrates any $T_i$-odd test to zero, irrespective of all the other variables. For a finite sum $F$ of the allowed tests and any invariant $g$ on the previous row, the integral of $\bar g F$ therefore vanishes on every product term whose set of paired coordinates meets **every** $I_h$.

For the remaining terms take $|g||F|$ with the sum still combined. Their total conditional density relative to the original is the probability that at least one $I_h$ is missed by independent marks, with the pointwise paired fractions as their success probabilities. In particular at a realization where each $I_h$ has at least $L/2$ good blocks, this density is at most $H(1-\delta/2)^{L/2}$. The events of missing different lists need not be independent. For each $I_h$ the cost of fewer than $L/2$ good blocks in the expectation of $|g||F|$ is at most $C e^{-c L Nt}\|g\|\|F\|$ by the two tails in TW295 §3. Its log scores are the very same single-link scores since no other selected block touches an incident face. Summing these costs proves (1) by duality and closure. Thus the common paired set has a precise price even for strongly overlapping tests.

## 2. Physical size and a concrete family

Take $\beta_m\asymp\log m$, $8\mid s$, $s\ge c_0m$, $Nd=o(\sqrt\beta)$ uniformly, $t=\lceil\sqrt\beta/d\rceil$. Suppose $B\ge s^{1-o(1)}$ and $\log H\le s^{1-\epsilon}$ for any fixed $\epsilon>0$. Then $D=s^{o(1)}$ for the full catalogue above, $L\ge s^{1-o(1)}$ and $\delta\ge s^{-o(1)}$. Thus on this entire span
$$
 \|P|_{\mathcal L}\|\le C\exp[-s^{1-o(1)}].
$$
One may use e.g. the exact upper bound from (1) for the right hand side $\eta_s$. By (2) of TW295, if $M/m\to A>0$ and $v$ is any centered invariant unit prepared by normalization after any prior wait with $q=\|P^M v\|^2\ge1/2$, then
$$
          \|\Pi_{\mathcal L} P^M v/\sqrt q\|\le\sqrt2\,\eta_s .        \tag{2}
$$
All subspaces here are defined on the original probability law at that cutoff. No limit of the projections is needed.

For example take the closed span of arbitrary charged readings on every translate of the entire winding tube of TW295 in all three directions. There are at most $6s^3$ lists at these dimensions. The transverse links remain available. In addition, for any fixed $0<\epsilon<1$, allow a winding route to change transverse rectangle at most $j=\lfloor s^{1-\epsilon}\rfloor$ times. Specify the switch sections and the rectangle at each run, on the circular longitudinal coordinate. Allow arbitrary links on the switch planes to make the connections. On each constant run keep blocks of length $t$ with a three-bond spacing and at least two sections of clearance at either end. The total number of usable blocks is at least $s/(t+3)-C(j+1)=s^{1-o(1)}$ by rounding each run down. For each test require oddness at the outgoing cuts of its usable blocks and no dependence on the lateral exits within them. This includes traces of single paths following these runs with arbitrary transverse detours inside their rectangles and with one positive longitudinal crossing at each station. It also allows multiplying by arbitrary gauge-invariant functions of all internal plaquettes of the runs and of links away from the blocks, subject to the same cut and support conditions.

There are at most $6(j+1)s^{3(j+1)}$ choices of positions for the runs and switches, by listing at most $j$ longitudinal coordinates and $j+1$ transverse origins. Thus $\log H\le s^{1-\epsilon/2}$ eventually, even if **all** runs and their readings are included in one span. One may also take a second return path away from the chosen blocks to have zero global winding. This last support requirement is essential. Two identical signs on a common block multiply to an even test.

## 3. Limits of the inference

The probability bound for hitting all lists has real content. On $b$ independent signs of mean $1-p$, $0<p<1$, allow as readings **all** monomials of degree at least $l$. Each separate monomial has expectation at most $(1-p)^l$. By the orthogonal expansion in TW295 §4, the squared norm of the projection of the constant onto their span is
$$
                     \Pr\{\operatorname{Bin}(b,(1-p)^2)\ge l\}.
$$
With $p=1/4$ and $l=\lfloor b/2\rfloor$ this tends to one. The separate bound tends to zero. The family of all possible sets of $l$ required positions has exponential size. Controlling one list at a time cannot dispose of this example. Similarly, all translates in (2) still leave the independent neutral sign or the genuine massless field of TW295 untouched. These comparisons are not Wilson sectors.

**Decision.** Exclude the simultaneous moving-tube span from the search for a survivor approximable by odd readings. Avoid projecting away the orthogonal complement. Next test a dense set of bypasses at which charge can exchange with the exterior. In the exact pairing argument this requires either a uniform hitting estimate beyond the union bound or a fresh signed cancellation on the missed sets. Ordinary physical heat and the [PM295](pins295.md) vacuum moments remain independent targets. No claim of full matching, unselected uniqueness or a physical lower spectral edge.

The common label and replication comparisons of [TW295 §5](wind295.md#5-source-comparison-and-failure-tests) apply here with the same normalization and sources. No independence of realizations of a shared label is used. The finite checks exhaust the priority choices and the paired masks on small overlapping lists, and test the large-family failure with exact binomial probabilities.
