# Recovering the prediction score from quantized adjoint data

OpenAI Codex lead with the audit worker, 15 December 2026. This extends the [exact sign switch](color7.md) to a finite observation of a genuine Wilson slab. The approximation error for the continuous links is paid through a connected set probability. Simply replacing every link by a nearby element in the action would instead incur a volume factor in its exponent. There is no change to the Wilson dynamics.

## Statement

Use the even tori, action, slab $[-j,j]$, and conditions $1\le j<\min(m,n^2)$ of (C7.1), now with $\beta\ge2400$. On the adjoint group take the quotient of the unit three-sphere distance by antipodes. Partition this space into finitely many Borel cells with lifts of diameter at most
$$
                     \delta=\frac{1}{200\sqrt\beta}.
$$
A net of covering radius $\delta/2$ with lifts nearest each cell center suffices. Record the cell of each slab link. Optionally erase each observed cell independently with probability $p\le2^{-90}$ and record the mask. Call this observation $B_j$. A version with tree gauge chosen before binning is described below.

For every real Hilbert-valued $F$ of norm at most one on a slice, invariant under all flat sign changes,
$$
 \mathbb E\operatorname{Var}(F(X_0)\mid B_j)
 \le \mathbb E\|F(X_0)-F(X_j)\|^2 +72 n^3\,3^{-j}.                  \tag{B7.1}
$$
For the score $s$ of [(S1)](rare.md), $\widehat s=\mathbb E[s(X_0)\mid B_j]$ therefore satisfies
$$
 \mathbb E|s-\widehat s|^2
       \le 8(1-e^{-2jG/m})+72 n^3\,3^{-j},\qquad
 G=\log(M_m/M_{2m}).                                               \tag{B7.2}
$$
Indeed $s$ is flat-sign invariant, its variation is at most twice the norm variation of the unit prediction by total variation, and (R2) applies. At **each fixed physical shape** with bounded $G$ and $m/n$ bounded below, take $j=\lceil 6\log n\rceil$. The error vanishes. The number of spatial sites has not been removed from the observation. The width in physical units goes to zero. The estimate controls a conditional expectation, with no efficient reconstruction algorithm asserted.

## Why approximate observations still allow an exact switch

Use two conditionally independent copies given $B_j$. Write each slab link in each copy as a sign times the chosen lift, using an arbitrary common section on erased edges. The relative sign bit on each edge is $a_e$, and $d=\delta_{\rm cob} a$ records face discrepancies in these signs. All orientations refer to positive edges, with inverses taken in plaquettes. Reveal the masks first. The interchange of **only the two lifts** at any edge preserves its observed bin and the conditional product Haar reference. Both sign bits may be flipped simultaneously without changing $a$. The observed cells do not determine $a$.

Call a face active if it touches an erased edge or $d_f=1$. For each remaining slab face the pair weight, dropping a common constant, is
$$
             W=\exp(\beta \sigma(t_1+t_2)),
$$
where $\sigma$ is the common face sign and the $t_i$ are half traces of the lifted holonomies. Split it into an inactive weight $W_0$, its minimum over all lift exchanges on the four edges, and an active weight $W-W_0$. This gives an augmented probability measure by multiplying the chosen terms. At a fixed pair the extra marks are conditionally independent with probabilities
$$
 (W-W_0)/W\le 4\beta\delta^2\le\alpha,\qquad \alpha=16/200^2.
$$
Indeed, comparing a swap of subset $S$ to the original pairing gives a rectangular mixed difference of the half trace in the variables $S$ and $S^c$. A unit quaternion product, with conjugation for inverses, is real multilinear in its entries and bounded by the product of Euclidean norms. Telescoping in the two disjoint sets gives $|S|(4-|S|)\delta^2$ since a chord is no longer than its geodesic. This cancels the first-order cost in $\delta$. An inactive factor is invariant under **any** subset of lift exchanges with face signs unchanged.

Join active faces sharing an edge or in a common elementary three-cube of the slab. The degree is at most 24, counting at most 20 edge neighbors and four opposite faces. Select all components containing a spatial edge at time zero. Declare the pair exceptional if any selected component has at least $j$ faces. Otherwise no selected component touches a spatial boundary edge, since a path of $k$ faces starting on a spatial edge at zero stays within times $[-k,k]$.

Within each selected component the restriction of $d$ is closed by the cube rule, as every face with nonzero $d$ is active. It has support of size below $n^2$ and vanishes on the ends. Use the relative primitive in [the sign argument](color7.md#local-switching), propagating spatial edge bits from the bottom and removing the top gradient. The top flat assignment cannot wind since it has fewer than $n^2$ edges. Thus the summed primitive $b$ extends by zero, has zero spatial boundary values, and has coboundary exactly the selected part of $d$.

On a nonexceptional pair do both operations below.

* Exchange the lifts on every edge of a selected component and every other spatial edge at time zero.
* Multiply the two copies by the same signs $(-1)^{b_e}$, using a deterministic choice of primitives depending only on the active set and $d$.

The active set is held fixed in the augmented measure. The relative sign bits stay fixed and this map squares to identity. Conditional on these bits and the mask, it preserves the product reference measure. Each selected active face exchanges the two complete face contributions, since unequal face signs are reversed in both copies and equal ones stay fixed. No unselected active face has an exchanged lift. The inactive minima are invariant. The two exteriors and spatial boundary configurations are untouched. This checks invariance of the augmented weight, without needing invariance of the individual marking probabilities. At time zero the lifts have all exchanged and the residual signs $a+b$ are flat there. Hence $F(X_0)$ exchanges but $F(X_j)$ remains fixed. Leave exceptional pairs unchanged.

## Probability of a long component

Mark full four-cubes now at **half trace at most $1/2$** on some face. By the reflection proof in (C7.2), the probability of all cubes in any prescribed set of size $r$ being marked is at most $e^{-\beta r/16}$. In fact the all-marked action is at least $\beta(2mn^3)/8$ by face incidence, and the partition cost per site $48+4\log(3\pi^3/8)+6\log\beta$ is below $\beta/16$ at $\beta=2400$ and grows slower thereafter. This estimate uses the unconditional marginal of a replica, which is Wilson for any fixed mask after averaging the bins.

An unerased odd face has one actual half trace at most $2\delta\le1/2$, since its lifted traces differ by at most $4\delta$ and its signs are opposite. Thus $k$ specified unerased odd faces require at least $k/6$ marked four-cubes in the union of the replicas, anchoring each face at its basepoint. Cauchy–Schwarz and the union over assignments to copies give a bound $\lambda^k$ with $\lambda=(2e^{-\beta/32})^{1/6}$. This estimate is uniform conditional on the mask, integrating over the bin values.

For $r$ specified faces incident to erasures, choose one erased edge per face. At least $r/6$ edges are required, costing at most $(4p^{1/6})^r$ after summing choices. For any further specified unerased even faces the fresh marks cost at most $\alpha$ each conditional on the copies. Sum over the three types of each of $j$ specified faces. All being active costs at most $(4p^{1/6}+\lambda+\alpha)^j$. At the stated constants $24^2(4p^{1/6}+\lambda+\alpha)<1/3$.

There are at most $18n^3$ root faces and $24^{2(j-1)}$ spanning-tree traversals from each root. Thus exception probability is at most $18n^3 3^{-j}$. The expectation of the scalar product of replica differences at times zero and $j$ vanishes off the exceptional set by the switch and has absolute value at most four on it. This expectation equals twice the integrated conditional covariance. Expanding the squared increment proves (B7.1).

## Storage in tree gauge

For a gauge-invariant $F$ such as $s$, fix just the adjoint tree variables in the slab to identity before observing. Choose a rooted spanning tree, put the root gauge equal to identity and solve along the tree. Disintegrating product Haar first on these adjoint tree values and applying the associated vertex gauges to **all** incident links leaves independent fair signs on tree edges, and product Haar on the other links before Wilson weighting. This follows by invariance conditional on the original tree images. The weighted distribution in this frame is independent of those images. Do not fix the signs. The paired switch is valid in this gauge since the tree lifts are both the identity, all tree signs can still flip, and all costs and the bad-trace events are gauge invariant. The score being estimated is unchanged. A fixed root frame suffices. This observation need not itself be invariant under a change of root frame.

For a separated net and no erasures, if $\log\beta\le 2mn^3$ the Shannon entropy in nats of this observation is at most
$$
                       C n^3(2j+1)+C\log(2+\beta).               \tag{B7.3}
$$
To see it, choose the tree to consist of temporal lines in the slab and a recursive spatial axial tree on the bottom slice. On the bottom use just three extra winding links, then order the remaining edges so each is the last unknown edge of one plaquette. As in [the axial coordinates](slab.md), on a periodic direction take all nonseam longitudinal edges as tree edges, solve the base slice recursively, propagate the transverse edges by mixed faces, then recover the seam links from one seed along the transverse tree by seam faces. Within the time slab use only propagation. The required three seeds have entropy at most $C\log(2+\beta)$ by net size. No global lift consistency is required.

For any other edge, predict its adjoint value from the other three cell centers by setting their plaquette to identity. The group distance of its actual cell center from this prediction is at most $2\delta+\theta_f$, with $\theta_f$ the class angle of the actual $SU(2)$ face. The single-face bound $\mathbb E\beta\theta_f^2\le C$ follows from the [estimate in slab.md](slab.md), which uses the four directional replications on even sides and the axial Haar bound $Z(\beta/2)/Z(\beta)\le e^{C(2mn^3)}\beta^6$. These arguments use the separate even lengths and work on the stated rectangle. Also $\theta^2\le(\pi^2/2)(1-\cos\theta)$ on $[0,\pi]$.

Take a maximal $\delta/2$-separated net with nearest-center cells. A ball of radius $r\delta$ contains at most $C(1+r)^3$ centers by packing disjoint balls in the three-dimensional compact quotient. Given the previous readings, assign each candidate center reference probability proportional to $\exp(-d^2/\delta^2)$, with $d$ distance from the prediction. The normalizing sum is bounded above by an absolute constant by this packing bound. The expected negative log reference probability is bounded by $C+\mathbb E(2\delta+\theta_f)^2/\delta^2\le C'$ since $\beta\delta^2$ is constant. Relative entropy positivity bounds the conditional entropy by this cross entropy. Sum in the stated order. This is an average information bound, not a fixed worst-case word length.

In particular the time width can shrink in physical units with finite resolution per link at every cutoff. The entropy argument following (C7.3) transfers bounded-cost tilts to this quantized record. It does not bound the stable fraction of the records. A missing step is to show that the dependence of the prediction on this record is usually small or nearly invariant under a special spatial shift. The [finite controls](bin7.py) test the orientation split, agreement of the augmented weights, and constants. See also [the primitive tests](color7.py).
