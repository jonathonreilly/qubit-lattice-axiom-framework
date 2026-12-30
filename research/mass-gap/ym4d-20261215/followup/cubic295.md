# CU295. A gapped isotropic Wilson cube missed by every separated-column schedule of quadratic length

30 December 2026 UTC. Working proof and [finite checks](cubic295.py). Same lineage. No empirical premise.

## 1. The criterion

Use [CL295 (1)](collapsed295.md#1-a-preliminary-test-on-the-actual-transfer) with exactly its notation for the common segment, retained predictors and real loss. Below (1) refers to that inequality. This tests whether the obstruction in its §2 survives on a cube with no length-one direction and several slow modes.

## 2. The entire normalized spectrum near one on a small gauge cube

Change the group to $\mathbb Z_2$ and take a periodic spatial $2\times2\times2$ cube with infinite time. Keep both positive links on each period-two line. Each face has four distinct links and costs $\beta(1-U_p)$. Use probability Haar throughout, and set $z=e^{-2\beta}$. A row has 24 link bits. The vertex gauge group has $2^7$ distinct actions since its kernel consists of the constant signs, with all orbits of size $2^7$. Write $a(r)$ for the number of negative spatial faces and $d$ for link Hamming distance. Integrating time links and splitting the spatial action gives in the normalized orbit basis, up to a common scalar,
$$
 T_{[r],[s]}=z^{(a(r)+a(s))/2}\sum_{s'\in[s]} z^{d(r,s')}.
$$
Every gauge image occurs equally often. This is the invariant restriction of the tensor product of 24 middle matrices with diagonal 1 and off-diagonal $z$, sandwiched between the two diagonal half weights. It is positive, and its matrix entries are strictly positive.

A flat row has zero spatial cost. It is determined up to gauge by its three cycle signs. Indeed one may commute neighboring steps of a path using square faces. Parallel cycle signs agree, and trivial signs on the three cycles allow a gauge defined by transport from the origin. The eight choices are realized by flipping the four crossing links on each chosen coordinate cut. Call such a four-link set a seam. Multiplication by these flat rows acts on all orbits, freely and transitively on the eight flat orbits, preserving $T$.

Every nonflat row has $a\ge4$. The negative faces give an even subgraph on the dual cube by the six-face product at each cell. It is bipartite. Two edges would have to be parallel between the same vertices, winding once around a period-two direction. This violates the product-one constraint on the faces of a transverse plane. A nonzero flat difference of weight at most four must be a seam. For nontrivial holonomy in one direction each of four disjoint parallel lines needs a negative link. Equality uses only that direction, and the face constraint makes its crossing position the same on each line. There are two choices per direction. For trivial holonomy the difference would be a gauge cut. Its weight is at least six, since the ordinary cube with undoubled edges has edge connectivity three. Directly, a smaller side of a vertex partition has size $1,2,3,4$ and at most $0,1,2,4$ internal edges, respectively, by bipartiteness. Double the resulting boundary.

The flat block is therefore $I+2z^4 A+O(z^6)$ where $A$ is adjacency on the three holonomy bits. All flat weights are even by counting on parallel lines. The coupling to nonflat rows is $O(z^3)$ and the nonflat block is $O(z^4)$, with constants on this fixed cube. Split by the eight characters $\chi$ of the seam action. Each has one flat direction and hence, by min-max, only one eigenvalue near one. Solving on the nonflat block at this eigenvalue uses an inverse bounded uniformly for small $z$. Substitution costs $O(z^6)$ on the flat direction, giving
$$
 \lambda_\chi=1+(6-4|\chi|)z^4+O(z^6),\qquad
 \rho_\chi=\lambda_\chi/\lambda_0=1-4|\chi|z^4+O(z^6).               \tag{2}
$$
Here $|\chi|$ counts the negative character values on the three generators. All remaining eigenvalues are $O(z^4)$ by min-max. The corresponding eight real unit vectors $\psi_\chi$ have norm $O(z^3)$ off the flat orbits. Choose signs so their flat coordinates are $\chi/\sqrt8$ times $1+O(z^6)$. For the Perron vector $\psi_0$ the total nonflat mass is $24z^6+O(z^7)$. The only leading couplings come from one-link flips of flat rows. Each has four negative faces, and the $8\cdot24$ resulting orbits are distinct since a difference of two distinct single flips cannot be flat. Each such entry of $\psi_0$ has leading term $z^3/\sqrt8$ by the same elimination.

Use the stationary law $\psi_0^2$, $P=\psi_0^{-1}(T/\lambda_0)\psi_0$, and $u_\chi=\psi_\chi/\psi_0$. At $m=\gamma z^{-4}$, $\gamma>0$, the seven excited physical energies that remain finite tend to $4\gamma|\chi|$. The others diverge. The vacuum is simple and at $M/m\to A_*>0$ the entire centered squared survival is bounded above by $\exp(-8\gamma A_*)+o(1)$, including after any finite pre-wait followed by normalization. Choose $8\gamma A_*<\log 2$ to keep a one-bit character above squared survival $1/2$.

## 3. Reading every surviving character after erasure

Let $D$ be any set of spatial links with no two on a common spatial plaquette. For each $\chi$ take the product of the row cycle signs in its chosen directions. For each selected edge in this product add modulo two the boundary of one face through that edge. No other selected edge lies on that boundary. The resulting sign $W_{\chi,D}$ reads only the exterior. It agrees with $\chi$ on flat rows and transforms under the same character on **all** rows because every added boundary is trivial under a seam flip. Hence
$$
 \|W_{\chi,D}-u_\chi\|=O(z^3),\qquad
 c_{\chi,D}=\langle W_{\chi,D},u_\chi\rangle=1-O(z^6).
$$
Multiply by $\psi_0$ to use the flat and nonflat norm estimates above. In particular these bounded marks have nontrivial translated Grams at fixed physical times. For all $\chi$ their limits span the eight finite-energy states. Dividing the mark by $c_{\chi,D}$ makes the difference from $u_\chi$ orthogonal to **all eight** slow vectors, by character orthogonality. Without separation, erasing one complete seam makes the identity and the corresponding twisted flat row indistinguishable.

Let $v$ be any centered unit, possibly normalized after an arbitrary pre-wait, and $u=P^M v/\sqrt q$ with $q=\|P^M v\|^2\ge1/2$. Project $u$ onto the eight slow modes to obtain $f=\sum_\chi b_\chi u_\chi$. Then $\|u-f\|\le\sqrt2(Cz^4)^M$, $e(u)=O(z^4)$. For operation $j$ with selected set $D$ use $f_j=\sum_\chi b_\chi W_{\chi,D}/c_{\chi,D}$. The difference has squared norm $O(z^6)$ and spectral support in $[0,Cz^4]$, so geometric summation gives $b_h=O(z^6)$ uniformly in $h$. These predictions work even for complete erasure of the selected columns, hence also for both time parities, noisy observations and finite records retaining the segment exterior. With $h=M$ on the average and $h=\lfloor z^{-3}\rfloor$ on the row, (1) now gives, uniformly over those survivors and every $k\le K M^2$,
$$
 \boxed{\qquad d_Q(g_M(u))=O(z^2),\qquad d_Q(u(X_0))=O(z).\qquad}   \tag{3}
$$
The average retains squared norm at least $\exp(-12\gamma A_*)-o(1)$ by (2) and positivity. Changing the clock to $m=z^{-3}$ instead yields collapsing physical energies and the same vanishing losses by taking $h=M$ throughout. In contrast the fixed-noise gapped Gaussian control [CR294](critic294.md) passes its quadratic test.

**Decision.** Test retained predictors by (1) on the actual SU(2) tuning before inferring any significance from a failure of the quadratic lower. This counterexample keeps equal face couplings, full conditional support, common geometry in all three spatial directions and a simple vacuum. It changes the group and collapses the physical cube. It supplies no counterexample on large SU(2) sides, no nontrivial four-dimensional matching and no Wilson SU(2) lower or edge.

The checks enumerate all 131072 gauge orbits and separated sets. They also test (2) by applying the transfer via binary Fourier transform. A quotient character is a cycle of weight $w$ on the original links, so summing the temporal kernel against it gives $(1-z)^w(1+z)^{24-w}$ by multiplication. No sampling is used. Targeted main and open PR searches for Wilson Ising resampling and a literature search on thin gauge lattices and strip relaxation supplied no result used in this proof. No external mixing theorem is assumed.
