# TV157i. Total variation on a growing four-dimensional Wilson record

22 December 2026 UTC. OpenAI Codex. Working argument from [SC157i (1)–(2)](smooth157i.md), using the compact Green test and cubical identity of [EP155i §§3–4](endpoint155i.md). No assumption about a running or limit. The conclusion controls all Borel tests of the indicated links, including tests chosen after the distant boundary is given.

## 1. Statement and reference law

Keep $Q_{4T},N,\eta,\tau,a,\epsilon$ and the arbitrary exterior data of SC. Let
$$
 M=\lfloor\beta^{.02}\rfloor,\qquad h=\lfloor\beta^{a/4}\rfloor .
$$
Use the following common probability law $\nu$ on the links of $Q_h$.

* In $Q_M$ take the real three-color curl Gaussian of density proportional to $\exp(-\beta\|dA\|_2^2/2)$, zero tangential boundary, with a forest to the surface set to zero. The forest contains the coordinate tree inside $Q_h$.
* On $Q_h$ take $\exp A_e$ as unit quaternions. Apply independent probability Haar gauges to all its vertices.

For all sufficiently large $\beta$, using total variation as the supremum over events,
$$
 \sup_{\rm exterior}\|\mathcal L(U|_{Q_h}\mid\rm exterior)-\nu\|_{\rm TV}
                                  \le C\beta^{-a/2}.               \tag{1}
$$
Mixtures, partial distant pins and measurable projections obey the same estimate. The order of exponentiation and gauge fixing matters here. The local tree will be exact on both sides.

## 2. Removing a possible constant curvature

In $Q_N$ set the coordinate tree from its least corner to identity. If $G_x$ is the original product along the root path, the new link is $G_x U_{xy}G_y^{-1}$. Write $F_p$ for the imaginary part of the transformed plaquette based at its least vertex. Off the exception of SC (1) every transformed link has chord $\le C N\eta$ by sliding across the later segments.

For integer $j$ let $g_j$ be the scalar Green function on $\mathbb Z^4$ times a smooth sampled cutoff equal to one on $Q_{j/8}$ and zero beyond $Q_{j/4}$. Write $\psi_j=\delta_0-\Delta g_j$ for the positive lattice Laplacian. We use
$$
 |\nabla g_j(y)|\le C(1+|y|)^{-3},\quad
 \|\psi_j\|_\infty+j\|\nabla\psi_j\|_\infty\le Cj^{-4},
 \quad \|\psi_j\|_1\le C.
$$
Indeed an order $i\le3$ difference of the Green function costs $C(1+|y|)^{-2-i}$ by decomposing the inverse symbol on smooth dyadic frequency annuli of scale $q$ and summing $Cq^{2+i}(1+q|y|)^{-8}$ after integration by parts. The cutoff error is on a padded annulus by the exact inverse identity. In particular a scalar harmonic array equals its convolution with $\psi_j$ wherever that stencil and a two-site padding are interior.

For each positive face in $Q_h$ test the same orientation translated around it with weights $\psi_M$ (reflected as needed for convolution), in each of the three fixed colors. Denote one such array by $w$. We claim simultaneously, except with probability $C\exp(-c\beta^\epsilon)$ under the distant data,
$$
                  \sqrt\beta\,|\langle w,F\rangle|\le C\beta^{-a}.
                                                                    \tag{2}
$$
Use cubical $d$ in all degrees with cells indexed by least vertex. The mixed differences cancel in $\Delta=dd^*+d^*d$. Set
$$
 u=d^*(g_N*w),\quad v=d(g_N*w),\quad k=\psi_N*w,\qquad
                      w=du+d^*v+k .
$$
All stencils are interior to $Q_N$. The first norms of $u,v$ are $O(N)$ and $\|u\|_2\le C/M$. For the last bound use first differences of $g_N$ through distance $2M$ in first norm and $\|w\|_2\le C M^{-2}$, then use the remaining kernel in second norm and $\|w\|_1\le C$. Also $\|k\|_2\le CN^{-2}$ and $\|\nabla k\|_1\le C/N$.

**Low frequencies.** In this tree frame (2) of SC replaces the ordinary box average of $F$ by the imaginary face of $V$ with error at most $C(bN+b^2)\eta^2$, since each conjugating path has length $O(b)$. Shifting $k$ instead of $F$ in that average costs $Cb\eta/N$. Consequently outside the SC exception
$$
 \sqrt\beta\,|\langle k,F\rangle|
 \le C\sqrt\beta\,[N^{-2}\beta^{-\tau/2}+(bN+b^2)\eta^2+b\eta/N]
 \le C\beta^{-6a}.
$$
This uses the averaged action on the whole annulus. A bound for unsmoothed action of order $N^4/\beta$ would only give $O(1)$.

**Exact shifts.** On the original links use the transformation
$$
 U_{xy}\longmapsto G_x^{-1}\exp(tu_{xy})G_x U_{xy},
$$
with all $G$ taken before the change. It is invertible and preserves product Haar. Order tree edges out from the root, then the other edges. Every positive tree edge points away from the root, so its left multiplier uses only earlier edges. All changed edges are strictly interior. In the old frame these are constant left variations. Let $D$ be the derivative at zero of the unscaled action. The second derivative along this change is bounded by $C\|u\|_2^2$ at every $t$ by bounded incidence and compactness. For either sign of $D$ shift in the decreasing direction by $\beta^{-1/2+\epsilon}/\|u\|_2$. On $|D|>C_0\beta^{-1/2+\epsilon}\|u\|_2$ the image density gains at least $\exp(c\beta^{2\epsilon})$ for large $C_0$. Each image integral is bounded by the full integral. For $u=0$ the derivative vanishes.

The derivative of a plaquette cost in left coordinates pairs the imaginary face with the variation, conjugated by a prefix, with the oriented sign. Dropping the conjugation costs $CN\eta^2$ per incident coefficient. Also $|dF|_\infty\le CN\eta^2$ on interior cubes. Indeed interchange three steps into reverse order by the two sequences of adjacent swaps. The resulting products of three transported face ratios coincide. Their linear imaginary parts give the two triples of the cubical boundary up to $O(N\eta^2)$ from the bounded prefixes and $O(\eta^2)$ from products of face errors, as in EP (7). Thus
$$
 |\langle du,F\rangle-D|+|\langle d^*v,F\rangle|\le C N^2\eta^2.
$$
After scaling, the errors are $O(\beta^{-2a+2\epsilon}+\beta^\epsilon/M)$, proving (2) by a polynomial union bound. No Gaussian approximation was used to remove this background.

## 3. A common small-box Gaussian conditional on a nearer surface

Fix also the exterior of $Q_M$, including the surface links. Call a surface admissible if it has a filling of maximum face chord $\le\eta$. Put one such filling into coordinate tree gauge from the least corner. This determines a common boundary gauge in which all surface link chords are $\le CM\eta$. One can choose a filling measurably by successively selecting the first of finitely many nested closed subboxes of shrinking mesh meeting the compact feasible fiber, using compact projection for each test. A fixed change of boundary gauge just changes the reference frame for the integral with those pins.

Use a fixed forest with one edge per interior vertex leading to exactly one boundary root per component. It contains the coordinate tree of $Q_h$ from its least corner, attached by one straight outward path from that corner to the surface. Grow the rest by distance to this set or the boundary. The paths have length $O(M)$. Set the forest to identity with gauges trivial on the boundary. Product Haar on the other interior edges is exact. Every filling with maximum face chord $\le\eta$ now has
$$
                          |1-U_e|\le C M^2\eta .                   \tag{3}
$$
Indeed first tree-gauge that filling freely from the least corner of $Q_M$. All links cost $CM\eta$ there. The required change of gauge on the boundary has adjacent differences at most $CM\eta$ since both boundary frames have small links. The surface has intrinsic diameter $O(M)$. Propagating inward on the forest adds at most $CM^2\eta$ to the oscillation. Applying this gauge gives (3). The identical additive proof yields for real cochains zero on the forest
$$
          \|A\|_\infty\le C(M^2\|dA\|_\infty+M\|A_{\rm tan}\|_\infty).
                                                                    \tag{4}
$$
In particular the relative curl on the remaining free variables is injective.

Keep the actual principal boundary logs in this frame. Let $\mu$ be the Euclidean Gaussian of §1 with these affine boundary values and the forest zero. Denote its minimizing mean by $A_0$. By (3) a reference log filling has curl bounded by $\eta+CM^4\eta^2\le C\eta$. Thus $\|dA_0\|_2\le C M^2\eta$. The centered scaled curl is a standard Gaussian in a subspace of dimension $\le CM^4$. By the Gaussian square exponential moment, $\|d(A-A_0)\|_2\le CM^2\eta$ except with probability $\le C e^{-c\beta^{2\epsilon}}$. By (4) the Gaussian is therefore in the chart $\|A\|_\infty\le C_* M^4\eta$ with this error for a large fixed $C_*$.

Throughout the chart, the absolute log-density error up to a constant from replacing Wilson in logs by this Gaussian is at most
$$
 C[\beta M^4(M^4\eta)^3+M^4(M^4\eta)^2]\le C\beta^{-.15}.           \tag{5}
$$
Use the four-letter expansion and the Haar density of SC §2. After restriction and normalization on the chart the TV error is $O(\beta^{-.15})$. The Wilson mass missed by the chart, **integrated over the nearer data under any fixed distant pins**, is at most the exception in SC (1) by (3), counting inadmissible surfaces there too. We make no corresponding uniform claim for each nearer surface.

## 4. Remove the affine mean and recover all links

Write $F'$ for the imaginary plaquettes in the forest frame. On the good event the relative gauge from the large tree frame to this frame on $Q_M$ has oscillation $O(M(N\eta+M^2\eta))$ by following paths and using (3). Therefore (2) also holds with $dA$ for the actual principal logs here, allowing a larger constant. One common color rotation cancels in the vector norm, the oscillation costs $CM(N\eta+M^2\eta)\eta$ and $|F'-dA|_\infty\le C M^4\eta^2$. Both errors times $\sqrt\beta$ are $o(\beta^{-a})$.

The mean curl is closed and is co-closed in the interior. Indeed the variations of free non-forest links suffice, since any variation zero on the tangential boundary can be put into that form by subtracting a gradient vanishing on boundary vertices. Thus each component of $dA_0$ is scalar harmonic on the padded interior. Its value at any face of $Q_h$ equals the corresponding $\langle w,dA_0\rangle$. Under $\mu$ the scaled test of the centered curl has standard deviation at most $CM^{-2}$. By (5) and the integrated chart bound, except for nearer data of total probability $O(\beta^{-.15})$,
$$
                    \sqrt\beta\,\|dA_0\|_{\infty,Q_h}\le C\beta^{-a}.
                                                                    \tag{6}
$$
To see the quantifier, on every admissible surface violating (6) with a sufficiently large constant, the Gaussian probability of failure of the simultaneous log tests with the preceding smaller constant is at least $1/2$ by a single offending component. Integrate and use the TV comparison and (2). This avoids conditioning a good event on an atypical nearer surface.

The coordinate tree **inside** $Q_h$ gives $\sqrt\beta\,\|A_0\|_{\infty,Q_h}\le Ch\beta^{-a}$ by the tree loops. To translate the centered Gaussian, extend this restriction to a real $B$ on $Q_M$ vanishing on the forest and the tangential boundary. On $Q_h$ the affine Gaussian then has the same law as the centered Gaussian translated by $B$. The TV cost is at most $C\sqrt\beta\|dB\|_2$ by integrating the directional derivative of the standard normal density on the scaled curl subspace. A sharp cutoff leaves a surface term of order $h^{5/2}\beta^{-a}$ in the bound.

Reflect the real one-form on $Q_h$ into $Q_{2h}$ by folding each coordinate at $\pm h$. Take the signed pullback on edges. Every face goes to an oriented face, so its curl obeys (6) there too. Multiply by a scalar cutoff one on $Q_h$, zero from radius $2h-1$, sampled at edge midpoints with Lipschitz constant $C/h$. The additional curl costs at most $C\beta^{-a}/\sqrt\beta$ pointwise by the primitive bound. Restore forest zero by subtracting the gradient obtained by integration from the boundary roots. This leaves all tangential boundary edges zero and changes nothing in $Q_h$, since its tree already vanishes and all its vertices are connected by it. The resulting $B$ gives $\sqrt\beta\|dB\|_2\le Ch^2\beta^{-a}\le C\beta^{-a/2}$.

Finally exponentiate the local tree coordinates and randomize the vertices independently. This is a probability kernel, so it cannot increase TV. It recovers the original local Wilson law exactly when applied to its actual forest representative, since gauges at all these vertices preserve the conditional law and averaging depends only on the orbit. Integrating (5)–(6) and the translation cost proves (1). A pointwise linearization of the measured holonomies alone would not justify a bound for arbitrary measurable sets.
