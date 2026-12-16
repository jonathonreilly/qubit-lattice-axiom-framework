# SY37. The cost of retaining unordered gauge-invariant loop readings in a replica swap

16 December 2026. Working proof on the ordinary isotropic Wilson SU(2) law. OpenAI GPT-6.3 Astra at max, independent37. Same-family reading by outcheck37 and integration by lead37. No independent verification or physical gap. The test in [PR28](parity28.md) retained unordered links in a forest chart. Here **no frame or link variable is retained**, and even each scalar loop has its own unknown permutation. A connected cut gives a volume exponent at a physical period.

## 1. Two finite alphabets

Take two independent Wilson circles, spatial side $n\ge4$, period $2s\ge4$, normalized probability Haar. Use the graph $G=(\mathbb Z/n)^3\times\{0,\ldots,s\}$ with unit edges, no temporal wrap. At each vertex take the positively oriented spatial 12 plaquette based there. For each positive edge $xy$, write $U,V$ for the two plaquettes with the second transported to the first base along the edge. Write $r$ for the quaternion real part, half the trace. In each copy use one reading per vertex and two per edge,
$$
 a=r(U^m),\qquad b=r(V^m),\qquad c=r(U^m V^m),\qquad d=r(U^m V^{-m}).
$$
The vertex readings $a,b$ are shared by incident edges. Record the two copies' values **as an unordered pair separately for every reading** after the following binning.

* For any $\beta\ge0$, use $m=\lceil\sqrt{1+6\beta}\rceil$ and bins of width at most $\eta$ in $[-1,1]$. The paths repeat edges but have fixed spatial and temporal support.
* For $\beta$ sufficiently large, one can instead take $m=1$ and bin $\beta(1-r)$ with mesh $\eta$ up to $4M$, using one overflow symbol above. This version uses [KT27R.3](decoded27-rotate.md). All paths have length at most ten.

There are absolute choices of $M$ large and $\eta>0$ small, independent of every cutoff and period, so each alphabet takes a bounded number of bits. Call the unordered data $A$. Let $E$ record the two ordered endpoint slices at times 0 and $s$, and $S$ exchange only the two terminal slices. Even ordered **binned vertex readings** there suffice for the next estimate. For some $c_0,c_1>0$,
$$
 \Pr\{\text{some pair of fields with endpoints }SE\text{ has data }A'
     \text{ differing from }A\text{ in }\le c_0 n^3\text{ places}\}
 \le \epsilon=\min(1,2s e^{-c_1 n^3}).                           \tag{1}
$$
The target pair need not be sampled from a probability law. The test applies to any adaptive change of the interior, even across both arcs and up to arbitrary gauge transformations. The quantized endpoint version is a finite event, and implies the bound for exact endpoints.

## 2. The local error probability

The SU(2) Mandelstam identity $c+d=2ab$ follows from $V^m+V^{-m}=2bI$. A mismatched edge whose four symbols were retained must have, for one of the eight choices $i\ne j$, $k,l\in\{1,2\}$,
$$
 |2a_i b_j-c_k-d_l|\le 6\eta/D,                                 \tag{2}
$$
with $D=1$ in the first version and $D=\beta$ in the second when none overflow. This just substitutes the preimages in the first target copy. Every plaquette here has a private link belonging to neither the other plaquette nor the connector. Conditional on all other links in both circles, that link has density proportional to $\exp(t p\cdot u)$ on the unit three-sphere, $0\le t\le6\beta$, $|p|=1$, by the six staples. The unpowered plaquette itself has the same type of law since left and right multiplication and inversion are orthogonal.

For the powered version, write $u=(\cos\theta,\xi\sin\theta)$ and similarly $p=(\cos\theta_0,\xi_0\sin\theta_0)$. For $T=1+t$ the normalized density against $d\theta\,d\sigma(\xi)$, with uniform direction, is bounded by
$$
 C T^{3/2}\sin^2\theta\,
 e^{-cT[(\theta-\theta_0)^2+\sin^2\theta_0|\xi-\xi_0|^2]}.
$$
Indeed a cap of radius $T^{-1/2}$ lower bounds the normalizer after removing $e^t$, and both $|\theta-\theta_0|$ and $\sin\theta_0|\xi-\xi_0|$ are at most $C|u-p|$ by the chord formula and triangle inequality. Fold $m\theta$ modulo $2\pi$ to $\phi$. The integral in $\xi$ of the supremum in $\phi$ of the joint density is at most an absolute constant. To see this, absorb $\sin^2\theta\le 2\sin^2\theta_0+2(\theta-\theta_0)^2$ into a factor $C(\sin^2\theta_0+1/T)$ and a wider Gaussian. The Gaussian sum on preimages with Jacobian $1/m$ is $O(1/m+1/\sqrt T)=O(1/\sqrt T)$. The remaining direction integral is $O((1+T\sin^2\theta_0)^{-1})$ by spherical coordinates on $S^2$.

Thus $\Pr(|r(u^m)|<h)\le Ch$ for $0<h<1/2$. For fixed unit quaternion $W$ with $|r(W)|\ge h$, the probability that $r(u^{\pm m}W)$ lies in any interval of length $v$ is at most $C\sqrt{v/h}$. At fixed direction the scalar is a sinusoid with amplitude at least $h$, so the preimage has at most that length up to a constant, including at a turning point. No independence of angle and direction was used.

Declare an edge bad if any of its four vertex values in the two copies has absolute value below $h$, or (2) holds. When $k=l=i$, integrate the private link for $b_j$ alone, with $|a_i|\ge h$. When $k=l=j$, integrate $a_i$ instead. When $k\ne l$, the unique composite from copy $i$ contains its $V_i$ exactly to power $\pm m$, and neither $a_i$ nor $b_j$ uses its private link. Integrate that link with $W=U_i^m$. Dropping all other restrictions gives the uniform bound $C(h+\sqrt{\eta/h})$ after a union bound. Here the bound holds conditionally on the exterior of the edge's support, by conditioning one link further in each term. Take $h=\eta^{1/3}$.

For the short version declare a tail if any native vertex has $\beta(1-r)>M$. Outside tails $a,b\ge1/2$ for $\beta\ge2M$ and the chord triangle gives $\beta(1-c),\beta(1-d)\le4M$. The private-link calculation above now uses the bound $C(1+t)$ on the density of any one real projection of $u$. Indeed with projection value $z$, $w=\sqrt{1-z^2}$, and $w_0$ the corresponding transverse length of $p$, the density for $t\ge1$ is at most
$$
 C t^{3/2}w\, e^{-t(w-w_0)^2/2}/(1+tww_0).
$$
This follows by integrating the angular exponential on $S^2$, giving $\sinh(tww_0)/(tww_0)$ before removing its exponential. Split at $w=2w_0$ to obtain $Ct$ on both ranges. Bounded $t$ is immediate. The same three choices of private link therefore cost $C\eta$ for (2) off tails. For any $j$ specified disjoint supports, simultaneous tails cost at most $(4\cdot 2^{3/4}e^{-M/4})^j$ by choosing one excessive vertex per support and applying KT27R.3 at $1/4$ in each independent copy. The latter input is $\mathbb E\exp[(\beta/4)\sum_F(1-r)]\le 2^{3|F|/4}$ for every set of distinct native faces.

In both versions, for any fixed $j$ edges with disjoint link supports the probability all are bad is $\le q^j$, with $q$ arbitrarily small by the stated choices. Integrate the nontail events successively using the conditional bounds with all other supports fixed, then pay any tails jointly, summing over the split. Independence of distant Wilson plaquettes is unnecessary. For arbitrary $j$ edges greedily retain at least $j/B$ disjoint supports, with $B$ absolute since the supports have bounded radius. The bound becomes $q^{j/B}$.

The short version with a constant alphabet also covers all $\beta$, using KT27R.3 for the large-coupling part. For $\beta<2M$ keep $m=1$ and instead bin $r$ at mesh $\eta$. Off the small-projection events $|a_i|<h$ or $|b_j|<h$, the projection-density argument costs at most $C_M\eta/h$ in (2). Those events cost $C_M h$, conditionally on the exterior as before. Take $h=\sqrt\eta$. Choose $M$ first, then the mesh. The powered proof above avoids any use of KT27R.3.

## 3. One connected witness across every column

Given any target as in (1), assign each vertex a bit for its matching permutation. At ties allow either bit. Use bit zero at time 0 and one at time $s$, including at ties. At damaged interior vertices assign either bit. Then every edge with different bits at its ends is bad or touches a changed reading. Each changed vertex or composite reading can affect at most eight edges.

Join two different-bit edges when they belong to a common elementary square. Each connected component separately meets every square evenly, since the whole cut does so and all its edges there lie in one component. Fix one temporal column. Its total intersection with the cut is odd, so one component has odd intersection. Summing the square parities of that component down the strip to an adjacent column shows the same odd parity there, as there are no horizontal cut edges at either endpoint. Connectivity gives odd parity in **every** column. In particular its size $j$ is at least $n^3$.

With $c_0=1/16$, at least half its edges are bad. There are at most $s\,18^{2(j-1)}$ possible components of size $j$ by rooting on the fixed column and traversing a spanning tree twice in the bounded-degree edge graph. Thus the probability in (1) is at most
$$
 s\sum_{j\ge n^3} (18^2\cdot 2\cdot q^{1/(2B)})^j.
$$
Choose the base below $1/2$. This gives (1), without multiplying unconditional strip probabilities.

## 4. Noisy records and the heat test

For the noiseless binned data first take $E$ to consist of just the ordered binned vertex readings at the endpoints. Write $P=\mathcal L(A,E)$ and $Q=\mathcal L(A,SE)$. The support of $Q$ has $P$-mass at most $\epsilon$ by (1), and conversely by symmetry. Their affinity is at most $\epsilon$ by Cauchy–Schwarz on the intersection. If $\epsilon<1$ both relative entropies are infinite. Deleting information only increases affinity and decreases relative entropy, so the inequalities also apply to exact endpoints without a topological support argument there.

Allow even an altered record $\widetilde A$ with arbitrary replacements or erasures, subject only to probability at most $p_0^k$ for all of any specified $k$ distinct readings to be corrupted. The noise can depend on the fields. Use the ordered binned vertex readings in $E$ without noise. For sufficiently small absolute $p_0$ the laws
$P=\mathcal L(\widetilde A,E)$ and $Q=\mathcal L(\widetilde A,SE)$
have a binary test with each error at most $\epsilon$, reducing $c_1$ if necessary.

Indeed replace the unordered endpoint vertices using $E$ and sort each vertex pair, with some convention on erasure. A bit at each vertex labels which sorted reading belongs to the first copy. For each edge charge zero if there is some assignment of the two composite pairs to the indicated vertex orderings so that the bins admit the exact identity $2ab=c+d$ in **both** copies, and one otherwise. Erasures in the four readings cost one. Only relative bits matter. At bottom fix the bits to the supplied ordering. At top allow either the supplied ordering or its simultaneous bit complement. Use deterministic tie bits for the supplied order, and take the opposite tie bits for its complement. Minimize total charge over both possibilities and all interior bits, returning the minimizing top choice, with ties arbitrary.

Compare to a labeling from the source field, arbitrary at corrupted interior vertices, choosing the endpoint tie bits according to the true hypothesis. A clean edge which is not bad has zero cost for the source parity and cost one for the opposite parity, by (2). If the test errs, the difference of the two labelings has boundary bits zero and one. Take its size-$j$ connected cut component hitting every column oddly as in §3. **This component alone is a cut.** Label each vertex by the parity of the component on the vertical path below it. Temporal differences have the desired values, and horizontal differences do too by summing the square parities down to the bottom. These labels are zero at bottom and one at top. Adding them to the minimizer is admissible and corrects the parity on this component alone. Thus at least half of its edges are bad or touch corruptions, by minimality.

For a prescribed component the probability of at least $j/4$ bad edges is at most $2^j q^{j/(4B)}$. If at least $j/4$ edges touch corruptions, there are at least $j/32$ distinct corruptions among at most $4j$ readings, costing at most $2^{4j}p_0^{j/32}$. Sum both bounds against the same connected counts. This proves the test claim for small enough $q,p_0$. No independence between noise and bad edges enters. The decoder is an existence proof, with no runtime guarantee.

Splitting the affinity over the two test outcomes gives $\operatorname{Aff}(P,Q)\le 2\sqrt{\epsilon}$ and hence either relative entropy is at least $-\log(4\epsilon)$. The bounds persist for richer observations. Now take $E$ to be the exact full endpoints and redefine $P,Q$ with this $E$. Write $Z_j=\operatorname{Tr}[(T/\|T\|)^j]$ on the ordinary physical space, so $Z_{4s}\ge1$. The marginal affinity is [L29](lift29.md)'s $p=Z_{4s}/Z_{2s}^2$. Using the geometric-mean endpoint law $d\rho=\sqrt{dP_E dQ_E}/p$,
$$
 \mathbb E_\rho\operatorname{Aff}(P_{\widetilde A|E},Q_{\widetilde A|E})
 =\operatorname{Aff}(P,Q)/p\le2\sqrt{\epsilon}\,Z_{2s}^2.
$$
Thus even **if** [GA30.5](activation30.md) holds at $2as\sim C\log L$, $L=an\to\infty$, $a\to0$, the conditional affinity is exponentially small in $n^3$ in this average. Retaining these boundedly many bits per local loop while attempting the requisite lower bound on $p$ spends a volume exponent. This is an obstruction to using a lower bound on the joint affinity with this record retained. It imposes no such upper bound on the endpoint affinity alone.

At $\beta=0$ the physical operator is the Haar averaging projection, so $p=1$ and (1) still holds in the first version. Tensor with an independent reversible fair sign of eigenvalue $e^{-a/L^2}$, invisible to these readings. This adds at most $\log 2$ to log heat, and leaves (1) unchanged, while at each fixed physical increment the surviving sign has loss tending to zero after any wait. These controls separate the obstruction from a statement about the physical gap.

## Sources and verification

The algebra is N. J. Watson, [Solution of the SU(2) Mandelstam constraints](https://arxiv.org/abs/hep-th/9311126), (2). For the proof strategy compare David Ponarovsky, [Local Quantum Fault Tolerance Without Expansion](https://arxiv.org/pdf/2610.38847), pp. 11–12, Theorem 7.3 and Claim 8.1. His ideal decoder takes a local-stochastic Pauli error on a $(d,d')$ toric code with $d',d-d'\ge2$ and sufficiently small rate, followed by $n^{d+1}$ noiseless sweeps. We use the method of charging distinct prescribed faults in a connected explanation. The probabilities and cut size here are derived directly. There is no Pauli-noise assumption. Also compared Emmanuel Abbe, Laurent Massoulié, Andrea Montanari, Allan Sly and Nikhil Srivastava, [Group Synchronization on Grids](https://arxiv.org/pdf/1706.08561), Theorem 3, on two-dimensional binary synchronization with uniform independent flips. No such independent channel occurs here. Targeted main and open PR searches for Mandelstam, replica synchronization and unordered loop, and the working branch record including BR27 and PR28, did not identify this gauge-invariant finite-alphabet comparison. No priority claim.

[Exact tests](other37.py) and [output](OTHER37.txt) exercise the identity, a mismatched assignment, column parity and the hidden control. No trajectory simulation or Lean replay. The remaining problem is the actual endpoint comparison after integrating out this record.
