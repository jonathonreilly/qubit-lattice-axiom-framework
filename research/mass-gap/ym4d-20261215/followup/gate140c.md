# NG140. The Wilson cost of a negative gate plaquette

21 December 2026 UTC. Same-family working argument on ordinary four-dimensional isotropic pure SU(2) with probability Haar and face cost $\beta h_p=\beta(1-\operatorname{ReTr}U_p/2)$. Use [LS139 (2)](localsigns139.md) on the ordinary torus or [VS139 (1)](slabs139.md) on its reflected Gibbs inputs. No transfer normalization, spectral estimate or running is assumed.

## 1. Two finite-action prices

Fix a face $p$ on $\mathbb Z^4$. Put $I_f$ equal to the infimum of $\sum_q h_q$ over all link fields with $h_p\ge1$, and $I_c$ the infimum with all but finitely many links identity. In the second infimum one can require $h_p>1$ by a small rotation of one link if equality holds. The lattice costs satisfy
$$
 L=1+20(1-\cos(\pi/10))\ \le I_f\le I_c\le
 U=1+\pi^2/8-20\{\pi^2/200-(1-\cos(\pi/10))\}<2.226 .               \tag{1}
$$

For the lower bound take the four elementary three-cubes on $p$. They share only $p$ among faces. In each the five other holonomies, with conjugations and inversions, multiply to the central one by canceling oriented boundary links. Their spherical angles from identity sum to at least $\pi/2$ by the triangle inequality. Reduce the sum to $\pi/2$ if necessary. The cost $1-\cos t$ is increasing up to $\pi$ and convex up to $\pi/2$, giving $5(1-\cos(\pi/10))$ per cube.

For the upper bound take the orthogonal projection $P$ in real square-summable two-cochains onto the closure of the curls of finitely supported real one-cochains. Each unoriented elementary square has one fixed orientation. Its diagonal $P_{pp}=1/2$. Indeed after Fourier transformation the curl symbol is exterior multiplication by $(e^{ik_j}-1)_{j=1}^4$. This map on one-forms has rank three except at zero. The orthogonal complement of its closed range consists exactly of fields annihilated almost everywhere by the adjoint symbol, by testing all finitely supported coefficients. Thus the six diagonals per site sum to three by integrating the fiber trace, and they coincide by coordinate symmetry. Approximate $\pi P1_p$ by compactly generated curls $b$, rescaling to $b_p=\pi/2$. Then $\sum_{q\ne p} b_q^2\to\pi^2/4$. Exponentiate their real potentials along one fixed unit imaginary quaternion. The corresponding face costs are $1-\cos b_q$. In each of the four cubes the other five absolute fluxes sum to at least $\pi/2$ by the exact real curl identity. The savings function $t^2/2-(1-\cos t)$ is convex and increasing on $t\ge0$. Jensen saves at least five times its value at $\pi/10$ on each disjoint list. This proves (1).

## 2. Law and gate bounds

Take $\beta\to\infty$ on ordinary tori with shortest side tending to infinity or in the indicated infinite-volume law. Then
$$
 I_f\le\liminf -\beta^{-1}\log\Pr(h_p>1)
 \le\limsup -\beta^{-1}\log\Pr(h_p>1)\le I_c.                       \tag{2}
$$
For the gate $G$ of [CQ111 §2](calibrate111.md) in a unit box of side $m$ in lattice units, embedded with room for any fixed margin as $m\to\infty$,
$$
 \liminf\beta/\log m>4/I_f\ \Longrightarrow\ \Pr(G)\to1,\qquad
 \limsup\beta/\log m<4/I_c\ \Longrightarrow\ \Pr(G)\to0 .             \tag{3}
$$
In particular at either the CQ111 first finite or [MP112 (1)](match112.md) first phase crossing on their inputs,
$$
                  \liminf\frac{\beta_m}{\log m}\ge 4/I_c\ge4/U>1.797 .
                                                                       \tag{4}
$$
The two selected couplings may differ. The old four-link price $1+20(1-\cos(\pi/8))$ was larger. The new bound applies regardless of a neutral test.

**Upper probabilities.** The minimum total face cost in a free cube containing $p$ with $h_p\ge1$ increases to $I_f$ along a cube exhaustion. Indeed take a diagonal limit of minimizers by compactness of every finite product, then check each fixed partial sum. For any $\eta>0$ fix a cube of $k$ faces giving at least $I_f-\eta$. Its cost moment at $u\beta$, $0<u<1$, is at most $(1-u)^{-2k}$ by LS139 or VS139. Apply Markov and take first the limit at fixed cube and $u$, then $u\uparrow1$, $\eta\downarrow0$. For the first implication of (3) use a union bound over $O(m^4)$ faces with fixed sufficiently small $\eta,1-u$.

**Lower probabilities.** Fix a field equal to identity outside a finite set with $h_p>1$ and total cost below $I_c+\eta$. Enclose it with margin in a fixed cube. Resample every link incident to a strictly interior vertex. Every face touching a resampled link lies in the cube. Call the other links there the boundary data. At identity boundary data, an open set of interior choices has $h_p>1$ and summed cost of faces touching the interior less than $I_c+2\eta$. Use continuity to keep one open set of positive Haar measure $b$ for all data close enough to identity. The same holds for data sufficiently close to a pure vertex gauge by Haar invariance. The conditional probability is at least $b e^{-\beta(I_c+2\eta)}$ there since the conditional normalizer with these nonnegative costs is at most one.

Such good boundary data have probability $1-o(1)$ unconditionally, uniformly in the position. In a fixed cube all face costs vanish in probability by the moment bound with one face. Flat fields there are vertex gauges since elementary squares generate the relations on paths in a box. Compactness and continuity now give the assertion for boundary restrictions. This proves (2). No lower under arbitrary pins is claimed here.

Place at least $c m^4$ disjoint copies in the gate box with one lattice layer between them. The expected fraction of bad boundaries tends to zero, hence with probability tending to one at least half are good. This event depends only on links outside **all** resampled interiors. Conditional on those links the interior laws are independent by the Wilson rule. Therefore
$$
 \Pr(G)\le o(1)+\exp[-(bc/2)m^4e^{-\beta(I_c+2\eta)}] .
$$
Choose $\eta$ within the strict margin in (3). The motion at either crossing gives $\Pr(G)\ge\delta/4$ by $|f|\le1$, translation averaging and $|E D(F)|\le2 E G$. The couplings diverge by MP112 (2). Apply (3) to any violating subsequence to get (4).

## 3. Scope and tests

The argument does not exclude a critical window, assert that the gate selects the crossing by itself, or bound the spectrum. In particular even perfect knowledge of $G$ leaves the signed motion of $Gf$ open. The [finite tests](gate140c.py) check face incidence, the projection normalization and both costs. They do not certify a variational minimum. Main code searches for negative plaquette Wilson and Wilson defect action negative trace, and open PR search for negative plaquette, returned no matches. Compare MP112 §2's conditional insertion and LS139 §2's repeated inhomogeneous couplings. A targeted literature search located J. Fingberg, U. M. Heller and V. Mitrjushkin, [hep-lat/9407011](https://arxiv.org/abs/hep-lat/9407011), whose abstract treats suppression of negative plaquettes in a changed model. No estimate from that model enters.
