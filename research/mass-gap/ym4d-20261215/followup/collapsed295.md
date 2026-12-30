# CL295. A gapped Wilson control missed by every separated-column list of quadratic length

30 December 2026 UTC. Working proof and [finite checks](collapsed295.py), same lineage. No empirical input.

## 1. A preliminary test on the actual transfer

Use the ordinary stationary isotropic four-dimensional SU(2) Wilson transfer $0\le P\le I$ of [RP294 §1](attack294.md), including both spatial half weights, temporal gauge integration, Perron division and vacuum conjugation. Take infinite time first at fixed finite spatial side and coupling. Work on the common segment of length $M$ in [AE293 §1](adaptive293.md). Let $R_j$ be the segment links retained for certain by a choice of record $j$. The operation $A_j$ predicts from that record and compresses back to the segment. It is a positive self-adjoint contraction. Take a centered invariant unit $u$ and write $g_h(f)=h^{-1}\sum_{t=0}^{h-1}f(X_t)$.

For an invariant row function $f$ choose invariant row functions $f_j$ with $g_h(f_j)$ readable from $R_j$, $1\le h\le M$. Put
$$
 L_h(P)=I+2\sum_{d=1}^{h-1}(1-d/h)P^d,\qquad
 b_h=\sup_j\langle f-f_j,L_h(P)(f-f_j)\rangle .
$$
For every prescribed product $Q$ of $k$ such operations, $d_Q(w)=\|w\|^2-\operatorname{Re}\langle w,Qw\rangle$ satisfies
$$
 \boxed{\quad
 \sqrt{d_Q(g_h(u))}\le \sqrt{2}\|u-f\|+\sqrt{2k b_h/h},\qquad
 \sqrt{d_Q(u(X_0))}\le\sqrt{d_Q(g_h(u))}+\sqrt{2h e(u)} .
 \quad}                                                        \tag{1}
$$
Here $e(u)=\langle u,(I-P)u\rangle$. In fact $h\|g_h(f-f_j)\|^2$ is exactly the displayed quadratic form, by stationarity. Predict with $g_h(f_j)$ to bound $\langle g_h(f),(I-A_j)g_h(f)\rangle$. The product inequality $d_Q(w)\le2\sum_{i=1}^k\langle w,(I-A_{j_i})w\rangle$ follows by telescoping on successive inputs. Cauchy bounds the squared telescoped pairing by the sum on the fixed input times the sum on the successive inputs. The latter is at most $\|w\|^2-\|Qw\|^2\le2d_Q(w)$ since $I-A_j\le I-A_j^2$. Now $\sqrt{d_Q}$ is a seminorm bounded by $\sqrt2$ times the norm, $\|g_h(u-f)\|\le\|u-f\|$, and $\|u(X_0)-g_h(u)\|^2\le h e(u)$ by $1-P^d\le d(I-P)$. Lists randomized independently of the state obey the same upper on expected loss.

For $k\le K M^2$ and $h=M$, even one late survivor admitting $\|u-f\|=o(1)$ and $b_M=o(M^{-1})$ defeats a fixed return lower on the average. The row test fails too for $e(u)=O(1/M)$. Indeed choose $h=o(M)$ with $M^2 b_M=o(h)$ and $h\to\infty$, provided the same predictors are readable on the shorter interval. Then $L_h\le L_M$ by positivity. Thus one can first test a finite sum of ordinary translated row Grams. Small equal-time disagreement alone would lose a factor $M$ in this calculation.

## 2. An exact isotropic gauge control

Change the group to $\mathbb Z_2$ and take spatial torus $1\times2\times2$ with infinite time, again taking stationarity before refinement. Each positive face has weight $\exp[-\beta(1-U_p)]$, with independent probability Haar as reference. Put $z=e^{-2\beta}$. In a face containing the length-one direction the two links in the other direction coincide and cancel. The four self-links of each row are gauge invariant and form a nearest-neighbor Ising model on $2\times2\times\mathbb Z$. This factor is independent of the residual ordinary three-dimensional gauge field. All couplings are equal. Keep the two distinct positive links on each period-two line.

**Spin factor.** Let $a(r)$ count disagreeing spatial bonds of a row. Two rows are constant and all others have $a(r)\ge4$. With $d$ Hamming distance, the symmetric transfer, up to a common scalar, is
$$
 T_{rs}=z^{(a(r)+a(s))/2+d(r,s)} .
$$
The middle matrix is the fourth tensor power of the matrix with diagonal $1$ and off-diagonal $z$, hence positive. In the two constant rows the block has diagonal $1$ and off-diagonal $z^4$. The coupling to the remaining rows is $O(z^3)$ and their block is $O(z^4)$. In each global spin-flip parity the largest eigenvalue is
$$
 \lambda_\pm=1\pm z^4+O(z^6).
$$
Indeed the top in either parity is bounded below by its constant-row trial value. Solving for its remaining coordinates gives a bounded inverse times the coupling, hence an $O(z^6)$ correction on substitution. By min-max all further eigenvalues are $O(z^4)$. Let $\psi$ be the positive unit Perron vector and $u$ the odd unit eigenvector divided pointwise by $\psi$, with sign positive at the all-plus row. Both unit vectors before this division have norm $O(z^3)$ off the two constant rows. On the constant rows parity and normalization fix their values up to $O(z^6)$. Thus, with $f_i(r)=r_i$,
$$
 \|u-f_i\|_{L^2(\psi^2)}=O(z^3),\quad
 \rho=\lambda_-/\lambda_+=1-2z^4+O(z^6).                         \tag{2}
$$
The eight one-spin defects have Perron amplitudes $z^3/\sqrt2+O(z^5)$, from the leading one-flip coupling. Every other nonconstant row has amplitude $O(z^4)$. Hence total defect probability is $4z^6+O(z^8)$, and $\|f_i-f_j\|^2=8z^6+O(z^8)$ for any distinct $i,j$, by counting the four one-spin defects at either of these sites.

**Residual gauge factor.** The spatial square torus has four vertices and eight positive links. Gauge transformations have eight distinct actions (common sign is the kernel), giving 32 orbits. Now $a(r)$ counts negative spatial plaquettes. Integrating the time links gives in the normalized orbit basis, up to a common scalar,
$$
 H_{[r],[s]}=z^{(a(r)+a(s))/2}\sum_{s'\in[s]}z^{d(r,s')}.
$$
Each gauge image occurs equally often, and all orbit sizes agree. This is the restriction of the positive eight-link middle tensor with its two diagonal spatial factors to the invariant space. The four square constraints on the eight bits have rank three, since the product of all faces is trivial and a subset with empty boundary must be empty or full by connectedness of the dual graph. Thus there are four flat orbits, distinguished by the signs around the two cycles. Every other orbit has at least two negative faces. The off-flat block and its coupling to the flat block are $O(z^2)$, using distance at least one across the blocks.

The flat block is $I+2z^2 A_4+O(z^3)$, with $A_4$ adjacency of the four-cycle on the two holonomy bits. In the dual square, a flat difference is an even subgraph. A single edge fails and two edges must be parallel between the same vertices, giving a straight seam. There are two choices per direction and each changes one holonomy. The four eigenvalues near one therefore have leading corrections $4z^2,0,0,-4z^2$ up to $O(z^3)$. To see multiplicities, split by the two commuting seam flips, which preserve the transfer and act regularly on the flat orbits. Each character has one flat direction. The same elimination as above costs $O(z^4)$ in each character. Other eigenvalues are $O(z^2)$. The normalized gauge gap is $4z^2+O(z^3)$.

The full normalized ordinary transfer is the tensor product. In particular (2) is its second level for small $z$. For $m=\gamma z^{-4}$, fixed $\gamma>0$, the physical energy $-m\log\rho\to 2\gamma$. Every other excited energy diverges. The vacuum is simple, and after any finite wait the bound $\|P^M v\|^2\le\rho^{2M}$ applies to **every** newly normalized centered unit $v$. The sign has nonzero limiting norm and its translated Grams tend to $\exp(-2\gamma T)$ at physical times $T$. This is a two-state limit with collapsed spatial geometry.

## 3. Failure even with all selected spins erased

Extend $u$ and $f_i$ trivially on the other factor. Every separated-column operation keeps $f_i$ on the entire segment or keeps one neighboring $f_j$ there, since those self-links share a face. This holds for whole erasure, either time parity, additional noisy readings, and finite records retaining the segment exterior. Use $f=f_i$ and that retained reading in (1). Every $f_i-f_j$ is orthogonal to both leading spin eigenfunctions. Spatial translations fix the two simple eigenvectors, since they take nonzero values at the constant rows. Thus the differences have spectral support in $[0,Cz^4]$ on the normalized transfer, and $b_h\le C'z^6$ uniformly in $h$ by geometric summation. This uses actual temporal correlations.

For $M/m\to A>0$ and $k\le K M^2$, take $h=M$ on the average and $h=\lfloor z^{-3}\rfloor$ on the row. Equations (1) and (2) give
$$
 d_Q(g_M(u))=O(z^2),\qquad d_Q(u(X_0))=O(z),\qquad
 \|g_M(u)\|^2\ge\rho^M\longrightarrow e^{-2\gamma A}.             \tag{3}
$$
Any finite pre-wait followed by normalization preserves $u$, and $q=\rho^{2M}\to e^{-4\gamma A}$. For any prescribed $A$ choose $0<4\gamma A<\log 2$ if $q\ge1/2$ is required. The same obstruction holds throughout this surviving class in the limit. Indeed every normalized $P^M v/\sqrt q$ with centered unit $v$ and $q\ge1/2$ has distance $O(\exp(-c/z^2))$ from a phase times $u$, by the residual gauge gap and the rest of the spin spectrum.

For a collapsing-energy comparison keep the same lattice law and change the clock to $m=z^{-3}$. Then $-m\log\rho\to0$. At the same positive $M/m$ the two losses vanish by (1) with $h=M$, and $q\to1$. In contrast, deleting the spatial spin couplings leaves independent two-state chains with eigenvalue $(1-z)/(1+z)$, gapped at $m=1/z$. The infinite sum of disagreement covariances of two distinct spins becomes $2/z$. Also [CR294](critic294.md) gives a gapped fixed-noise Gaussian control where the quadratic schedule succeeds.

**Decision.** Test (1) on the actual SU(2) tuning for any proposed set of retained predictors. A gapped control with equal plaquette couplings and full conditional support at each cutoff can still fail the quadratic lower, even with bounded probes approximating its exact late state. The control changes both group and geometry. It supplies no counterexample on the large SU(2) cubes, no proof of the uniform lower there and no nontrivial four-dimensional match, vacuum uniqueness or physical edge there.

An initial diagnostic assigned total leading mass $8z^6$ to the one-spin defects. The normalized amplitudes in §2 give $4z^6$, which the corrected test uses.

The calculation uses [CT294 §3](tilt294.md) for the survival question and [RP294 §1](attack294.md) for the product argument. A targeted main and open PR search for Wilson Ising resampling and a literature search on period-one gauge reduction and low-temperature Ising strip relaxation returned no exact comparison used here. No external mixing theorem or empirical premise enters.
