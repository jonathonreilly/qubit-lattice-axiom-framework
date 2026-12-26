# WL207. Expensive boundary data and distant pairs in the Wilson count experiment

26 December 2026 UTC. Same pure four-dimensional isotropic SU(2) Wilson transfer and ordinary two-cut experiment as [PC207](poisson207.md), $\beta\ge1$. Link counts, including their no-mark weights, always have the law in PC207 (1). All information is in nats. These are finite estimates before any matching assumption.

The first estimate removes interactions between distant **displayed** positions at a quantifiable cost by choosing the order. The second removes the external histories themselves. They solve different problems. Neither drops a remote part of a Gibbs field on the ground that it looks small.

## 1. Pricing an entire boundary once

Partition the spatial torus into boxes of sides in $[r,2r]$, $2\le r\le s$, cutting every temporal layer identically. For instance divide each axis into $\lfloor s/r\rfloor$ almost equal pieces. Assign raw links by initial vertex. A crossing display whose spatial edge has endpoints in different boxes will be called a rim display. Keep its full counts when indicated. There are $O(N/r)$ such edges. There are $O(BN/r)$ plaquettes whose assigned variables span distinct boxes. In taking the frames of PC207 choose the original temporal variable and a new independent Haar at each vertex, so a display off the rim uses only variables of its own box. This gives the two independent gauge integrations in the original measure before weighting.

There exists a **discrete** random wall $W$ with
$$
 H(W)\le C (BN/r)\log(2+\beta)                                     \tag{1}
$$
conditional on which the raw variables of the boxes are independent. Interior displays in each box can then be generated locally. The same assertion at cost $CBr^2\log(2+\beta)$ applies to just one box and its complement.

Indeed expand each spanning plaquette half trace in four quaternion coordinates. Choosing the first three basis units determines the only fourth unit giving nonzero real part. There are 64 signed monomials $\epsilon x_1x_2x_3x_4$ including inversion signs. For each take eight independent Poisson counts conditional on the raw field, indexed by sign tuples with $\prod \sigma_i=\epsilon$, of respective means
$$
                 2\beta\prod_{i=1}^4(1+\sigma_i x_i/2).
$$
Choose them independently also of the original displays given the field. The rates sum to $16\beta+\beta\epsilon\prod x_i$. Every nonconstant monomial of the signs except their full product has zero average. Conditioning on these counts cancels the original spanning weights exactly and leaves only positive **one-link** factors on each side. No face interaction is counted twice. All means are bounded by $11\beta$. The entropy of a nonnegative integer of mean $b$ is at most $\log(1+b)+1$ by comparison to a geometric law of that mean, including $b=0$ by continuity. Subadditivity proves (1). The original display counts on the rim have total entropy $O((N/r)\log(2+\beta))$ as well. Their uniform times given counts are independent ancillary data.

## 2. A distance bound with a chosen order

Take $s=2^k$ in this paragraph only. Read the $A$ links in **any** deterministic order, and the $C$ links by recursively reading all children of every dyadic cube consecutively, using the starting points. Let $A_i,C_j$ now denote whole eight-counter links, and set
$$
 d_{ij}=I(A_i;C_j\mid A_{<i},C_{<j}).
$$
Then $\sum d_{ij}=I(A;C)$, and for every $r=2^b\le s$ in this one order,
$$
 \boxed{\quad\sum_{\operatorname{dist}_\infty(i,j)\ge r} d_{ij}
              \le C N B\log(2+\beta)/r.\quad}                      \tag{2}
$$
Here use periodic distance between starting vertices. The same bound up to a constant works at arbitrary real thresholds by rounding down. In particular for each $0<p<1$ the sum weighted by $\operatorname{dist}_\infty^p$ is at most $C_p NB\log(2+\beta)$ by geometric summation. This holds for the actual conditional information cells. By the martingale proof in PC207 §3 applied inside each cell it also bounds, up to an absolute factor, the corresponding sum of $\beta^2$ times the integrated squared conditional covariances. Inside one cell expose just its two links from zero to one, retaining the indicated prefixes. At a fixed prefix the intensities are again posterior means in the same bounded range.

For a dyadic box $D$ of side $r$ let $P,Q$ be respectively the $C$ groups preceding and following $C_D$. Put $E_D=(A_{D^c},C_{D^c})$. For each $A_i$ starting in $D$, let $a_i$ be its earlier $A$ list inside $D$. Summing over $P$, then over $Q$, gives respectively
$$
 I(A_i;P\mid A_{<i})\le I(A_i;E_D\mid a_i),\qquad
 I(A_i;Q\mid A_{<i},P,C_D)\le I(A_i;E_D\mid a_i,C_D).
$$
In each case enlarge the observed variable by the outside data that had been conditioned on and use the chain rule. Sum over $i$ in the inherited order, obtaining at most $2 I(A_D,C_D;E_D)$. Delete the rim at this box, paying at most the joint entropy of the deleted counts on both sides by the chain rule. The remaining inside and outside groups are conditionally independent given the one-box wall, so their information costs at most its entropy. Summing the one-box estimates proves (2). At $r=1$ simply use the total count entropy. This proof needs contiguity on **one** cut. It does not apply to arbitrary simultaneous observation on both.

## 3. A small spatial experiment with bounded degrees

Return to arbitrary $s$ and the boxes of §1. Retain only nonrim displays $A_D,C_D$. In the conditional Wilson law of box $D$ given the wall, read every retained link simultaneously as in PC207 §3. Use the wall only once for the **whole** box, with its original marginal. Stop each link's observation separately at its $k$th mark among its eight types or at time one, whichever comes first. At each of the two cut times $u,v$ denote by $\mathcal D$ the two stopped prefixes in the box and the wall. Write $a_i(u)$ and $c_j(v)$ for indicators that the links of the two types $i,j$ are still active just before the given times. In particular a terminated link has likelihood (1) of PC207 with its actual stopping time in place of $u$ or $v$.

Fix $q\ge1$, $k=\lceil C_1(\beta+q)\rceil$ with sufficiently large absolute $C_1$. Write $g_D=1$ if no component of the wall touching the box has count greater than $k$, else zero. Define
$$
 U(r,k)=\beta^2\sum_D\int_0^1\!\int_0^1\sum_{i,j\ {\rm in}\ D}
      E\big[g_D a_i(u)c_j(v)
           \operatorname{Cov}(D_i,D'_j\mid\mathcal D)^2\big]\,du\,dv .
$$
The functions inside the covariance are still the two factors of PC207, each valued in $[1/4,9/4]$. The prefix need contain **no raw links at all**. All factors on any one boundary or interior link now have total polynomial degree at most an absolute constant times $k$, in addition to the residual Wilson interactions. The wall outside the incident plaquettes can be ignored after conditioning, by the product proof in §1. With $I=I_P(A;C)$ of PC207 on the entire uncut torus,
$$
 c U(r,k) - N e_r\le I\le C U(r,k)+N e_r,\qquad
 e_r=C\log(2+\beta)\left[B/r+(1+Br^2)e^{-q}\right].              \tag{3}
$$

First remove the two rims at the entropy cost in §1. Changing mutual information to conditional mutual information given $W$ costs at most $H(W)$ in absolute value. This follows by writing their difference as the difference of two informations with $W$. By conditional independence the new quantity is exactly a sum over boxes. This change of test avoids any claim about the far pairs of a fixed parallel schedule. Alternatively the **unconditioned** sum of the local box informations without any wall is within the same order of error. Indeed the difference from the global nonrim information is the total correlation of the box pairs minus the two marginal total correlations. Total correlation is relative entropy to the product of the individual marginals. The marginal costs are each bounded by the joint cost. The joint cost is at most the sum over boxes of information with the complement, bounded in §2 without using a reveal order for that step.

Here are the stopping details. Every link total rate is at most $17\beta$, every wall component rate at most $11\beta$. The probability of reaching $k$ is at most $e^{-q}$ by the exponential moment at one, even with the field fixed. Given the stopped data, the only additional information from a stopped link is its remaining count vector: future arrival times given these counts are independent uniform order statistics on the remaining interval. This follows by splitting the joint Poisson density at the observed last point, also conditional on all the raw variables. Each remaining count has conditional mean at most $17\beta$, even after mixing over the conditional field. Thus the information cost of restoring all links is $O(N e^{-q}\log(2+\beta))$, by conditioning on the stopped lists and summing the entropy bound over the known terminated links. This is an expected local cost, without a factor for a union over the volume. Given any wall, each box information is bounded by $C |D|\log(2+\beta)$ by the full counts. The probability of a bad wall at this box is $O(Br^2 e^{-q})$ by the union bound. Removing it costs the last term in (3).

Finally apply the same likelihood and conditional-variance identities as in PC207 §3 in each retained conditional law. A stopped link has zero further intensity in **both** forecasts. Every active link has the same two bounds as before. The martingale variation of its estimate along the opposite cut stops for each opposite link at that link's own stop. These indicators are predictable, hence the two activity factors in (3). Conditional on the raw field the clocks on opposite cuts are independent, as required. No division by a new tail probability occurs. This proves (3).

## 4. The surviving estimate

For $s=mL$, $B\sim C_*m\log L$ even at each fixed large $m$, choose any $0<d<1/C_*$, $r=\lceil e^{dB/m}\rceil$ and $q=4\log(2+r)+\log(2+B)$. Then $e_r\le e^{-d B/m+o(B/m)}$ at fixed coupling. In the setup of [OC207 §2](critic207.md) the test
$$
          U(r,k)/N\le e^{-\gamma B/m+o(B/m)},\qquad \gamma>0,       \tag{4}
$$
would give the physical exponent $\min(d,\gamma)$, under the same sector and matching assumptions there. Conversely a rate on $G_B/N$ and the two-step-earlier heat gives the same implication for (4), capped by $d$, by OC207 (2) on the count transfer. Thus this spatial reduction has a specified price even for a tiny positive rate. At the level of one pair chosen uniformly among all ordered retained pairs within common boxes, (4) requires that the mean active squared covariance be at most $C e^{-\gamma B/m+o(B/m)}/(\beta^2 r^3)$. The $r^3$ cannot be dropped in this sufficient bound. At the indicated scaling the number of such pairs is comparable with $Nr^3$.

The distinct massless diagonal in PC207 §4 has $\log\beta=O(\log m)$ and $B/m$ of order $\log^2 m$. All boundary and truncation costs are $o(B^{-3})$ per link, hence $U(r,k)/N\ge c B^{-3}$ on those Wilson inputs. No choice of the displayed positive rates passes there. Independent massive binary sites with the PC207 factorization have zero interbox cost. Their stopped unconditioned information is bounded by the full information, which is exponentially small per site by (3) of PC207. A spatially constant frozen bit, in contrast, can cost just one bit across a whole wall. A density calculation on its own cannot prove vacuum simplicity.

To sample a given box draw the ordinary field once, including the auxiliary gauges, and generate only the incident wall and its interior lists. There are $O(Br^2+r^3)$ counters with $O(\beta)$ expected marks each, independent conditionally on that field. For the stopped interior times simulate at most $k$ marks per link. Skip failed tests before drawing posteriors. On the retained event, four independent local posterior draws suffice for the unbiased paired read in PC207 §4. The conditional trial cost per draw by Haar rejection is at most $\exp[C(\beta Br^3+k Br^2+k r^3)]$ by the oscillation of the remaining action and the positive factors. The cost of the first ordinary field remains. For the mean $U(r,k)/N$ the bounded read has absolute value at most $C\beta^2r^3$, giving a sufficient independent sample count $C\beta^4 r^6/(\epsilon^2\zeta)$ for additive error $\epsilon$ at failure probability $\zeta$.

**Decision.** Long-distance entries of the contiguous scan, exterior histories for the revised test and all very high counts are now priced. The surviving conditional covariance on a single random box is open. Seek a bound inside that box by time evolution with both local end likelihoods present. A pointwise estimate at arbitrary walls is stronger than (4). No ordinary large-time Wilson bound on this residual or nontrivial total matched construction at the interacting calibration is claimed. [Finite checks](walls207.py) test the wall identity and the two chain rules.
