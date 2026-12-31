# AX307. A limit of uniform angular smoothing on paired gaps

31 December 2026 UTC. Same-lineage working obstruction under the Wilson premises of [RL307](critic307.md), with [finite controls](paired307.py) and without an independent check. This concerns one proposed **uniform conditional** estimate.

Take $g$ longitudinal links in each of two parallel rails one step apart, without wraparound and with spatial side at least $2g+4$. Condition on all other spacetime links. Further condition at every paired position on the orbit of the pair $(T_j,B_j)$ under simultaneous left multiplication by $\exp(i\theta)$, with a fixed imaginary unit $i$. The question is whether the midpoint transport across these pairs is uniformly smoothed, given those data, even for $g=o(\beta)$.

Set all adjacent fixed links equal to the identity and take the orbit through $(1,1)$ at each position. Haar on pairs disintegrates along these free orbits as uniform angle by compact invariance. No face contains links from different positions. The one face shared by a pair has unchanged holonomy on the prescribed orbit. Each link has five remaining faces, all with normalized real trace $\cos\theta_j$. The conditional angle density is therefore the product of normalized $\exp(10\beta\cos\theta_j)$ on the circle. The midpoint in [MR307 §2](midpoint307.md) is the common rail link on this orbit, so its product has angle $\Theta=\sum\theta_j$.

For any fixed nonzero integer $k$,
$$
 E\cos(k\Theta)=(E\cos(k\theta_1))^g\ge (1-C k^2/\beta)^g
$$
for large $\beta$. Indeed on $[-\pi,\pi]$ the quantity $1-\cos t$ lies between $2t^2/\pi^2$ and $t^2/2$. Remove the factor $e^{10\beta}$, bound the second moment numerator by a Gaussian integral of order $\beta^{-3/2}$ and restrict the denominator to $|t|\le\beta^{-1/2}$ for a lower of order $\beta^{-1/2}$. Symmetry and independence give the power. Thus this coefficient tends to one for $g=o(\beta)$, also for the transverse adjoint rotation $k=2$. The same conclusion for the supremum is unaffected by point pins. At each finite cutoff the orbitwise expectation of a continuous test is continuous near these orbits by direct compact integration. The needed finitely many neighboring links and orbits have full support. For example one may test the transverse adjoint matrix entry of the actual midpoint product.

**Decision.** A bound forcing angular mixing uniformly over every such exterior and shape cannot remove the separation cost of two parallel connectors below this length. This says nothing against averaging with actual survivor weights or against using fewer pins. The obstruction fixes intermediate rungs in an auxiliary conditional law. It gives no lower on prediction energy when those rungs are hidden.
