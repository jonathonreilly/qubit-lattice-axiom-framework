# AM95. Interior modes of the four Wilson observations

19 December 2026 UTC. OpenAI Codex, owner-assigned ID GPT-6.3-Astra/max gap-20261215-mini63. Working proof, independent verification open.

This note constructs the tests for the missing part of [FP94 (3)](profiles94.md). It uses [CB66 (2)](cubic66.md), [JT65 (4)](joint65.md), [TP65 §2](pressure65.md) and the heat formula of [CH94 §1](chart94.md). No input from a continuum construction. Use ordinary isotropic pure SU(2) Wilson theory with probability Haar and action $\beta$ times the sum of one minus plaquette half traces. Set
$$
 J=\log(2\beta),\quad \lambda=\sqrt\beta,\quad
 \epsilon_*=\beta^{-1/3}J^{2/3},\quad S=s^3/d^3,\quad
 d,\beta\to\infty,\quad d^4\epsilon_*\to0.
$$
Use even spatial side $s\ge C\beta^{4/3}J^5$, including taking space first. In particular $\lambda/(d^6 J)\to\infty$. On the circle of length $4d$ take pins at $0,d,2d,3d$ and heat their spatial links independently at duration $td/\beta$ with unit round generator $\Delta$, $0<t<\infty$ fixed. Rows 01 and 23 will also be considered on separate circles of length $2d$ with two arcs per pair. Write $U,P$ for the long and paired geometries.

Use large open spatial tiles of side $L=\lceil(\beta J)^{1/3}\rceil$ as in CB66. Inside each, pack disjoint open cubes of side $l=\lceil Kd^2\rceil$, $K$ fixed large. Ignore leftover positions. The number $b$ of small cubes satisfies $bm/S\to1$ for $m=(l/d)^3$ since $L/l,s/L\to\infty$. The root in each small cube can be uniform on its vertices, independent of everything else. Take the tree from that root in increasing order of the three directions, with negative runs allowed. The same tree is used at all times. Root gauges always have value one there. Write $\operatorname{Ad}$ for colour transport by conjugation.

## 1. Gaussian matrices and a common spatial subspace

Use the real edge basis of TP65 §2 on the small cube, with $C$ spatial curl and $\Pi$ projection off gradients. Take the transverse spatial modes in the annulus
$$
        a\le d\omega\le A,\quad 0<a<1<2<A<\infty,\qquad
 \kappa=4\sum_{i=1}^3\sin^2(\pi j_i/(2l))=2\cosh\omega-2 .
$$
There are $n_j=(\#\{i:j_i>0\}-1)_+$ polarizations at $j\in\{0,\dots,l-1\}^3$. Before colour let the resulting space be $B$, dimension $\asymp m$. In the following, projection or inclusion on space acts separately on each row and colour. All spatial coordinates of links are principal logs times $\lambda$. Divide the pin and display transverse coefficients by $\sqrt d$.

Use [QL85](lower85.md)'s matrices with this last normalization. For each mode put
$$
 \begin{split}
 \alpha&=2d\sinh\omega\,\coth(d\omega),\qquad
 b_0=d\sinh\omega/\sinh(d\omega),\\
 G_U&=\alpha I-b_0 A_4,\qquad G_P=\alpha I-2b_0 J_2,\\
 B_R&=G_R^{-1},\quad S_R=B_R+2tI,\quad
 D_R=(G_R+(2t)^{-1}I)^{-1}\qquad(R=U,P).
 \end{split}                                                       \tag{1}
$$
$A_4$ is adjacency on the four-cycle and $J_2$ interchanges the members of each pair. Indeed for a transverse path the quadratic action is half the sum of $\kappa |z_j|^2+|z_{j+1}-z_j|^2$. At fixed endpoints the minimizer at step $h$ on an arc is their linear combination with coefficients
$$
             u_h=\frac{\sinh((d-h)\omega)}{\sinh(d\omega)},
                     \qquad u_{d-h},\qquad 0\le h\le d.             \tag{2}
$$
Substitution, or taking the endpoint derivative with half the spatial weight per incident arc, gives (1). A pin $q$ of covariance $B_R$ with measurement $y=q+\sqrt{2t}\,Z$ in standard Gaussian noise has covariance $S_R$ at the output and conditional law of $q$ with mean $D_R y/(2t)$ and covariance $D_R$. Here $q,y$ denote four-row arrays. All these matrices and inverses have bounded norms on the annulus, with constants allowed to depend on $a,A,t$.

Construct a subspace $E\subset B$, identified also with its isometric inclusion in $B$. Let $W$ be the span of $E$ and its images by each scalar matrix entry of $D_U,D_P$ acting as a mode multiplier. Require the following spatial edge arrays to vanish on every internal edge with an endpoint within two lattice steps of the cube boundary.

* $w,\kappa^{-1}w$ for $w\in W$.
* For $w\in W$, all products $u_h (B_U)_{ij}w$.
* For $e\in E$, all $u_h (B_P)_{ij}e$, $u_h (D_P)_{ij}e$, and $(S_P)_{ij}e$.

Take the joint kernel of these linear conditions on the input vector in $B$, then form $W$. One may construct $E$ separately on $1\le d\omega\le2$ and the other two subannuli and take their direct sum, which we do. For any one scalar multiplier the boundary restrictions have rank $O_A((l/d)^2)$. In fact on each fixed-depth face each component has the same two tangential sine or cosine factors for every choice of normal index, with at most $C_A l/d$ choices per tangential direction. Restriction to a subset cannot increase this rank. There are only $O(d)$ multipliers, including the products defining the requirements on $W$. Thus
$$
                 \dim B-\dim E\le C_A d(l/d)^2\le C_A m/K.         \tag{3}
$$
In particular the part inside $[1,2]$ still has dimension at least $c m$ for $K$ large. None of these subspaces needs to commute with the frequency matrices.

## 2. Observation on a typical small cube

Use the separate tree gauges of the four clean rows and of their four displays. Let $q,y$ be their normalized transverse coefficients on $B$. Align the four rows to row zero using the products of actual temporal links at the small root along the positive long circle from zero, for both arrays. The following is the precise typicality used below.

For any fixed finite list of deterministic bounded-operator quadratic forms on the projections to $W$ (bounds uniform in size), divide each by $m$. On a uniformly chosen small cube their differences from the expectations for
$$
                q\sim N(0,B_U),\qquad y=q+\sqrt{2t}\,Z              \tag{4}
$$
projected in the same way tend to zero in probability. $Z$ is independent. The assertion is uniform over bounded families Lipschitz in finitely many compact rotation parameters, with a uniform Lipschitz bound in operator norm. It includes the norms and the products between any two rows. The same conclusion about a vanishing fraction of failing cubes follows by Markov's inequality, without independence. The root rotations can be used to prove this assertion even though they are unobserved.

### Change of spatial frame

Compare first with coefficients of the **large** tree logs restricted to each small cube. Rotate its small-root frame to the large one by the large gauge at that root. For this paragraph work on the true long law. The scaled large logs have fourth norm $O(\sqrt L)$ on each edge or temporal deviation, by the strips of JT65 and CB66 §2. The small logs have fourth norm $O(l)$ even by the triangle inequality on elementary face chords from [H17.3](heat17.md). Indeed closing a single edge along the ordered paths sweeps a bounded number of width-one strips, each of length at most $l$. The same strip description works for roots away from a corner by reversing runs. A scaled linear curl differs in second norm from $\lambda$ times the imaginary part of the corresponding face holonomy in its frame by $O((L+l^2)/\lambda)$ for the two charts together, by product expansion to first order and the fourth norms. On transporting the face to the same frame there is a further error $O(l\sqrt L/\lambda)$ by Cauchy–Schwarz, since the relative rotation along the small path costs at most the sum of the large link angles and the scaled face has bounded fourth norm. This works across the whole small cube, since it lies inside a large one.

On the annulus the inverse from curl to transverse field has norm $O_a(d)$ by the basis in §1. Thus the squared error in clean normalized coefficients divided by $m$ is in expectation at most
$$
              C_{a,K} d^4 (L+l^2+l\sqrt L)^2/\beta=o(1).           \tag{5}
$$
Here $d^4 L^2/\beta=O(d^4\epsilon_*)$ and $d^4 l^4/\beta=O_K(d^{12}/\beta)$. Along any of the time arcs the large-frame transport at a small root differs from the transport by the large temporal roots by $O(d\sqrt L/\lambda)$ in first norm, by summing the temporal deviations. In comparing aligned arrays the small rotation errors can therefore be applied to vectors of tight squared norm divided by $m$, as established just below.

### Large-tile Gaussian comparison

In the large coordinates use the reference of PN65 §1 at CB66 sizes, conditional on the large temporal roots. Align their frames along the time path leaving the winding $\Omega$ at the last step. The sum of the conditional relative entropies is bounded, in the sense of the joint conditional divergence, by $O(s^3 d\epsilon_*)=o(S)$ from [CB66 (2)](cubic66.md). The mean squared distance of $\Omega$ from identity averaged over large tiles tends to zero by the determinant cost on $1\le d\omega\le2$ as in [PN65 (3)](pin65.md). These are properties of the **untilted long** law.

For identity winding the compressed covariance on the union of the $W$'s in a large tile is exactly the independent small-cube covariance in (4). Indeed extend each small test by zero. It stays transverse. Solve the precision equation for a pin source $w/\sqrt d$ on the small cube. Its solution has values $\sqrt d B_U w$ at the pins with the row index of the source understood, and interpolation (2) between them. It vanishes in the boundary band by construction. Extension by zero thus solves the same equation in the large cube, with no boundary term even on the exterior edges. Spatial gradients in a large tree log pair to zero with the extended test. This proves the covariance claim including the cross terms.

For arbitrary winding the compression has bounded operator norm and differs from the identity-winding compression by $o(1)$ in operator norm as $\|\Omega-I\|\to0$, uniformly in the sizes. Here are details since very low momenta in the large tile cannot just be omitted. At each large frequency the twisted time covariance at a pin divided by $d$ is bounded by
$$
       \coth(2d\omega)/(2d\sinh\omega)
             \le C(1+(d^2\kappa)^{-1}),
$$
by the exponential image sum in [SI94 §1](signed94.md). Cross terms satisfy the same bound by Cauchy. For a vector $w$ in the union of the small spaces, extended by zero, $w=C^*C v$ on the large tile with $\|v\|\le C_a d^2\|w\|$ by using the small $\kappa^{-1}w$ and the boundary conditions. Therefore the part with $d^2\kappa\le\delta$ costs at most $C_a\delta\|w\|^2$ for $0<\delta<1$. Elsewhere the difference of the image sums is bounded by $C_\delta\|\Omega-I\|$ using $\|\Omega^n-I\|\le |n|\|\Omega-I\|$ and summing the exponentially damped images. This proves both assertions.

For one bounded quadratic form per cube, its Gaussian variance is $O(m)$ by diagonalization. To transfer the comparison to the true law, center each form at its conditional Gaussian expectation and sum the **absolute values** over the cubes. The exponential of $r$ times this sum is at most the sum over $2^b$ choices of signs. For any signs and sufficiently small fixed $r>0$ the conditional log moment of the signed sum at $r$ is at most $Cr^2 bm$ by the uniform covariance norm and the scalar Gaussian integral. The entropy inequality bounds the mean sum divided by $bm$ by
$$
                 \frac{o(S)+b\log 2}{rbm}+Cr .
$$
Let $r$ decrease after the size limits. The covariance comparison and mean winding estimate replace the conditional centers by the untwisted ones. This proves tightness and the clean assertion, hence justifies the rotations after (5).

### Displays

In the clean small frame each displayed log after recomputing the tree is the clean one plus the scaled independent noise and a gradient, up to the product error in [CH94 (3)–(5)](chart94.md). Here the tree increment products have scaled fourth norm $O(\sqrt{ld})$ by heat convolution, and the clean logs have fourth norm $O(l)$. The second norm of the error per edge is $O_{K,t}((l^2+ld)/\lambda)$. After projection, normalization and division of squares by $m$ it costs at most $C_{K,t} d^2(l^2+ld)^2/\beta=o(1)$. In the clean frame the independent scaled increment logs divided by $\sqrt d$ are centered, with bounded fourth moments and scalar covariance tending to $2tI$ by the radial heat formula. For a bounded quadratic form of their orthogonal projections the variance is $O(m)$ by expanding pairs of independent three-vectors, since the squared matrix norm summed over entries is $O(m)$. Cross terms with the clean projections have conditional variance bounded by a constant times their squared norm. These estimates prove (4) in the stated sense. A fixed finite net followed by decreasing its mesh proves uniformity in the rotations using the norm tests.

In particular, the empirical cross matrix on the $[1,2]$ part of $E$ for two distinct clean rows, or for their two displays, divided by that subspace's spatial dimension, is a positive scalar times identity up to $o(1)$ in probability in aligned frames. That scalar is bounded below by a positive constant, by the periodic inverse at distances $d,2d,3d$ on this band. Nearest-rotation fitting in the original frames therefore recovers the corresponding relative alignment to $o(1)$ in probability. This statement applies to any fixed pair in any experiment with that same joint marginal including its arc transport. No inference about a tilted paired posterior was used here.
