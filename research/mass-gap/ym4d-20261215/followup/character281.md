# CS281. The full Wilson inverse heat from one typical center character

30 December 2026 UTC. Finite Wilson estimate using [M19.3](map19.md) and the sign geometry of [SC280 §§1–2](signs280.md). [Checks](character281.py) and [source transfers](sources281.md). No independent review, physical heat upper or continuum conclusion is claimed.

## 1. What can be removed

Use ordinary isotropic pure four-dimensional Wilson SU(2), probability Haar and action $\beta(1-\operatorname{Tr}U_p/2)$ once per positive face. Use the transfer $T$ with both spatial half weights and integrated temporal links on the gauge invariant space of a periodic spatial cube of side $s\ge4$. Write $R=T/\|T\|$, $Z_M=\operatorname{Tr}R^M$, $M=2a$, $a\ge3$. Take $\beta$ sufficiently large. Put $V=s^3$, $n_*=\min(s,M)$.

The center signs on spatial links act by involutions $U_z$ indexed by edge cochains modulo vertex coboundaries. Fix **any** linear complement $H$ to the three-dimensional flat kernel of $\delta$ in that quotient. For a uniform real character $\chi$ of $H$ define
$$
 P_\chi=|H|^{-1}\sum_{z\in H}\chi(z)U_z,\quad
 A_\chi=|H| R^{a/2}P_\chi R^{a/2},\quad
 D_\chi=P_\chi T^a P_\chi,\qquad
 q_\chi=\frac{\|D_\chi\|^2}{\operatorname{Tr}D_\chi^2}.
$$
Set $q_\chi=0$ on a zero denominator. Unsubscripted operator norms are spectral norms. The positive semidefinite operators $A_\chi,D_\chi$ have proportional nonzero spectra by swapping the factors of a squared operator. The unknown Perron scale drops out of $q_\chi$. Projection is **only** at the ends of the whole $a$-step kernel. No commutation with $T$ is assumed.

Let
$$
 \gamma=10(1-\cos(\pi/10)),\qquad
 t=(C\beta^{3/4+9/(2n_*)})^{11}e^{-(1+\gamma/4)\beta},
 \qquad \eta=\exp(C'V t^8)-1
$$
for sufficiently large absolute constants. Then
$$
 \boxed{\quad
 E_\chi\frac{\|A_\chi-R^a\|_2^2}{Z_M}\le\eta,\qquad
 E_\chi |q_\chi-Z_M^{-1}|^2\le16\eta .
 \quad}                                                               \tag{1}
$$
Here $\|\cdot\|_2$ is Hilbert–Schmidt. At $s=2M$, $M/m\to A_0\in(0,\infty)$ and $\beta\sim(11/(3\pi^2))\log m$ as in [UV235](outside235.md),
$$
 \eta\le m^{\,3-(8+2\gamma)11/(3\pi^2)+o(1)}=o(m^{-0.33}).
$$
Without the additional $\gamma$, the exponent would be **positive**. No heat bound is needed to control the inverse heat.

In tree gauge, at fixed adjoint chord data modulo common conjugation, the lift signs modulo $H$ leave exactly three bits outside null ties. A function in the character space is determined by one value on each orbit since its transform at another point is that value times $\chi$. Thus only these three bits beside the adjoint data are state variables in $D_\chi$. The full fixed character is part of the operator. Evaluating the kernel still entails signed sums. This is not positive conditioning for general $\chi$. In particular there is no assertion about the trivial character alone. The three bits keep all flat sectors.

## 2. The additional action in the two crossings

Write $b=|\delta z|$. For $B_z=R^{a/2}U_zR^{a/2}$ we claim
$$
          \|B_z\|_2^2\le Z_M t^{2b}.                                    \tag{2}
$$
Cyclicity gives the ratio to $Z_M$ as $\operatorname{Tr}[(T^a U_z)^2]/\operatorname{Tr}T^{2a}$. Use two seams separated by $a$ regular time steps. At each seam keep one copy of the row variables and apply $z$ at the input of the outgoing crossing. For every changed spatial plaquette the two half actions sum to $\beta$, leaving a deleted face with factor $e^{-\beta}$. The outgoing temporal plaquettes now have center twists on the representative links of $z$. All other costs remain ordinary. Use the temporal links before integration.

For each changed face take the boundary of its prism from one time before the seam to one time after. There are eight temporal faces and the two spatial ends. The product of their twist signs is $-1$. The sum of the ten angles $\theta_f\in[0,\pi]$ of their **twist-corrected** plaquettes is at least $\pi$. Indeed gauge the two temporal layers of the prism to identity, compare the lower square to the upper by replacing perimeter links one at a time through the two steps, and carry a minus sign precisely when a twisted link is traversed. With the bi-invariant round metric on unit quaternions the replacement costs its corrected angle, also for inverse links. The final square has the opposite sign. The two end angles finish a path from $1$ to $-1$.

Thus the corrected cost on this boundary in units of $\beta$ is at least $\gamma$. If any angle is at least $\pi/2$ the cost is already at least one. Otherwise use convexity of $1-\cos\theta$ up to $\pi/2$. A given temporal face occurs at most four times and a given end face once within one seam. The two boundary lists for different seams are disjoint since $a\ge3$, and avoid both lists of deleted faces. Hence at each seam we can take out the further factor $e^{-\beta\gamma b/4}$ on deleting the union of the boundary lists. At most $11b$ total deletions per seam were used.

For clarity, the resulting integral with the remaining twists satisfies the same upper as the marked integral in M19.3. Fold in time **first**. If $M_i$ is the spatial weight of row $i$ and $C_i$ the integrated untwisted crossing with the prescribed deletions, the factor is
$$
 M_i^{1/2} C_i^{1/2} U_{z_i} C_i^{1/2} M_{i+1}^{1/2}
$$
where $z_i$ is zero or $z$. Each $C_i$ is positive semidefinite and commutes with the link signs by simultaneous flipping of the two rows, also at zero coupling on a subset of crossings. Trace Hölder with exponent $2M$ on the $2M$ half factors and norm one for each intervening unitary leaves only ordinary homogeneous-in-time marked partitions. No twist need commute with either spatial multiplier. In every orientation the average deletion fraction is unchanged, as in M19 §2. The remaining three folds and M19.1 therefore cost at most $(C\beta^{3/4+9/(2n_*)})^{22b}$. This proves (2).

Repeating the seams an arbitrary even number $p$ of times gives the same proof for $\|B_z\|_p^p/\operatorname{Tr}R^{ap}$ with upper $t^{pb}$, using the same $t$ since $ap\ge M$. At fixed cutoff send $p$ to infinity for $\|B_z\|\le t^b$.

## 3. Shared-character averaging and normalization

Character orthogonality gives exactly
$$
 E_\chi\|A_\chi-R^a\|_2^2
   =\sum_{0\ne z\in H}\|B_z\|_2^2,\qquad
 E_\chi\|(A_\chi-R^a)v\|^2
   \le\|v\|^2\sum_{0\ne z\in H}t^{2|\delta z|}.                          \tag{3}
$$
The same $\chi$ occurs on both sides of the square. The second bound is uniform for any vector fixed before sampling, including the normalized survivor of any earlier wait. It is not a simultaneous operator bound chosen after sampling. The images $\delta z$ are distinct even edge sets of the dual spatial lattice. Decompose deterministically into edge-disjoint simple cycles of lengths $l\ge4$. Their subsets reconstruct the image, and at most $6V5^{l-1}$ cycles have length $l$. The sum in (3) is at most
$$
 \prod_\Gamma(1+t^{2|\Gamma|})-1\le e^{C'Vt^8}-1 .
$$
This includes products of distant defects and uses no independence of face costs.

For $A_\chi\ne0$, writing $d=\|A_\chi-R^a\|_2/\sqrt{Z_M}$, the HS distance between their HS-normalized versions is at most $2d$ by the reverse triangle inequality. Their operator norms lie in $[0,1]$, so the squared operator norms differ by at most $4d$. This also bounds the error at zero with the stated convention. These squares are $q_\chi$ and $1/Z_M$. This proves (1). Equivalently the entire decreasing lists of squared eigenvalues divided by their sums have $\ell^1$ distance at most $4d$ when both are nonzero, by the HS eigenvalue inequality and Cauchy. For positive compact operators the inequality follows by expanding the squared distance and upper bounding the mixed trace by the dot product of decreasing eigenvalues, using layer cake and $\operatorname{Tr}(PQ)\le\min(\operatorname{rank}P,\operatorname{rank}Q)$ on their positive-level projections.

In particular any fixed positive fraction of characters with $q_\chi\ge9/10+\epsilon$, for fixed $\epsilon>0$ at all sufficiently large cutoffs, suffices for [OR263 (1)](orbit263.md). A lower on the mean with that margin suffices too. Conversely a strict liminf margin for $1/Z_M$ passes at a smaller margin with probability tending to one. With the seed, the HS estimate also controls the unscaled operator error in probability since $Z_M$ is bounded. Without the seed, an absolute inverse-heat estimate can lose relative accuracy on very large heats.

For $r$ independent uniform character draws, the sample mean has mean-square error against the true inverse heat at most $16\eta+1/(4r)$, including the possible bias. Repetition of a single draw has no variance reduction. These bounds assume exact signed integrals and optimization. They give no inexpensive procedure for computing a draw.

## 4. What the physical test would exclude

Use OR263 with $M$ even, $s=2M$ and one sufficiently large fixed $A_0$ on the same trajectory as the construction. Given the strict lower above, on every side $l\ge2M$ the ordinary normalized transfer contracts every vector in the Perron complement by at most $e^{-ch/M}$ in $h$ steps, including any normalized survivor after any wait. At fixed cutoff take stationary time and then the spatial limit with the proper Perron subtraction. On a total translated Gram match including the constant, taking $h=\lfloor mT\rfloor$ in the mesh limit gives $e^{-cT/A_0}$ at every fixed positive $T$, hence excludes a second invariant as well. This implication imports OR263. Neither the heat lower in inverse form nor existence and totality of that match are proved.

A retained independent bit of ratio $d_m$ divides every $q_\chi$ by $1+d_m^M$ regardless of its positive stationary mass. This kills the proposed lower for $d_m=e^{-1/m^2}$ or a static doublet. For $d_m=e^{-\mu/m}$ with fixed $\mu>0$ that divisor is arbitrarily close to one at sufficiently large fixed aspect. The even zero-mode-deleted massless scalar in OR263 §5 divides by more than $1+23/200$ at this aspect from its degree-two contribution alone. Thus it fails even if the original $q_\chi$ is one. The signed comparison itself holds with any of these tensor factors. A growing multiplicity of fast levels can fail the heat test despite a gap, as in OR263 §5.

**Decision.** Drop the need to control all nonflat center signs as state variables for the inverse-heat test. Retain the signed coefficients, both ends of the genuine half-period kernel, the three flat bits and all continuous data. Try a lower on the spectral norm squared of $D_\chi$ compared to its full square trace on a positive fraction of characters. In particular test whether a positive observable of the underlying path can supply the trial vector without paying the number of characters or discarding rare directions. The unselected vacuum, nontrivial interacting construction, physical edge and general compact simple group problem remain open.
