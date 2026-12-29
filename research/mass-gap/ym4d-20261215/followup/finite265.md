# NF265. A local gauge transfer with twenty hidden slow directions

29 December 2026 UTC. Same-lineage comparison and [finite checks](finite265.py). This tests the inference from local quantum indistinguishability to a thermal purity lower. It uses a different, finite gauge group and no empirical input.

## 1. An isotropic action and its normalization

Let $G=S_3$, $q=|G|=6$. The center is trivial, so translations by central group elements along a cut have no nonidentity label here. The sign representation and the holonomy sectors still exist. On a four-dimensional periodic cubical lattice take probability Haar on each positive link, with cost $\beta\mathbf1_{U_p\ne1}$ per face in every direction. Write $z=e^{-\beta}=m^{-8}$, $s\asymp m$ for the spatial side, $V=s^3$, $M\asymp m$ for the period of interest. The conclusion applies in particular at $s=2M$.

Use the full row space in its orthonormal configuration basis. Let $D_z$ multiply by $z^{j/2}$ for $j$ nonflat spatial faces and let $\mathcal G$ average vertex gauges. The time transfer, including both spatial halves and all temporal links, is
$$
  T_z=D_z C_z^{\otimes 3V}\mathcal G D_z,\qquad
  C_z=(1-z)I/q+z|\mathbf1\rangle\langle\mathbf1|,\qquad
  T_0=q^{-3V}P,\quad P=D_0\mathcal G D_0 .                           \tag{1}
$$
Here $\mathbf1$ is the unit constant vector. The one-edge kernel against probability Haar is $z+(1-z)\mathbf1_{x=y}$. Transport the second row by the temporal links before using that kernel. Averaging those links gives $\mathcal G$, which commutes with both other factors. Thus $T_z$ is positive semidefinite and, for $0<z<1$, entrywise strictly positive with a simple top eigenvalue. At zero $D_0$ selects flat rows. Equivalently the flat matrix on one flat orbit of size $N$ has all entries $q^{-3V}/N$, since the temporal gauges mapping two orbit points form a stabilizer coset. The range of $P$ is spanned by the normalized uniform vectors $u_\alpha$ of the flat orbits.

For flat fields, transport between two vertices on the universal cover is path independent by elementary square moves and cancellation. The three period transports therefore commute. Two flat rows with the same tuple at a common base are gauge-related by comparing transports along paths to every vertex. Matching loops makes that gauge single-valued. Changing the base frame conjugates the tuple simultaneously, and putting the three commuting values on the respective wrap edges realizes every tuple. An $S_3$ commuting triple is the identity triple, a nontrivial triple in one transposition subgroup, or a nontrivial triple in the order-three subgroup. All transpositions are conjugate. On the order-three subgroup the nontrivial conjugation inverts all entries at once. Hence
$$
                       \operatorname{rank}P=1+(2^3-1)+(3^3-1)/2=21 .      \tag{2}
$$

## 2. The positive finite-penalty transfer

For spatial volume $V$, any period $L\ge2$ and $W=VL$ sites, put $Q_L(z)=\operatorname{Tr}T_z^L$. Then
$$
  0\le q^{3W}Q_L(z)-21\le q^3[(1+q z)^{6W}-1].                          \tag{3}
$$
Here is a support count which keeps the Haar power. In $d$ dimensions on a rectangular torus with all sides at least two and $W$ vertices a fixed defect set $J$ permits at most $q^{W-1+d+|J|}$ configurations. Record each defective face word with a fixed orientation and starting point. All other words are the identity. In dimension one retain the $W$ links. For the induction write the torus as layers of $W'$ sites perpendicular to the last axis. Keep the $W-W'$ nonwrap axial links and the inductive data for transverse links in layer zero, sharing the face records. Each axial square determines the next transverse link from its predecessor and the two axial links. This propagates through every nonwrap step. Supply just one axial wrap link. On a spanning tree of the transverse torus use wrap squares to propagate the remaining axial wrap links. A square with three known sides and its based word uniquely determines the fourth side even for a noncommutative group. The number retained apart from faces is $(W-W')+(W'-1+d-1)+1=W-1+d$. Unused faces impose consistency only. Multiply by $q^{-4W}$ for Haar in four dimensions and sum $z^{|J|}$ over nonempty supports among $6W$ faces. The flat term is exactly (1)–(2). This proves (3).

At periods $M,2M$ the right side of (3) is $O(m^{-4})$. At period two it is $O(m^{-5})$. One can sharpen both by discarding impossible supports. A unit three-cube cannot have just one defective face, since the opposite five faces fill that face boundary and flatness there forces trivial transport around it. For a defective face use each of the two perpendicular axes. Along each such axis take both adjacent cubes when the period exceeds two, and take just one when the period equals two. The sets of five other faces are pairwise disjoint. Different axes introduce different side faces and different translates of the original face. Opposite cubes on the same axis have distinct translates when the period exceeds two. Thus at least five defects occur for $M,2M$ and at least four for period two, once $s,M>2$. Starting the binomial sum at $j_0$ costs $O((Wz)^{j_0})$ when $Wz\to0$, by the exponential series. Hence
$$
 \frac{Q_{2M}(z)}{Q_M(z)^2}=\frac1{21}+O(m^{-20}),\qquad
 \delta^2:=\|q^{3V}T_z-P\|_{\mathrm{HS}}^2
      \le q^{6V}(Q_2(z)-Q_2(0))=O(m^{-20}).                              \tag{4}
$$
For the norm use the pointwise matrix inequality $T_z\ge T_0\ge0$ and $(a-b)^2\le a^2-b^2$ for such entries. No order comparison of quadratic forms is needed.

For each fixed $b>0$ the band $H=\mathbf1_{[e^{-b/m},1]}(T_z/\|T_z\|)$ has rank 21 for large $m$. By the variational eigenvalue bound the first 21 eigenvalues of $q^{3V}T_z$ lie in $[1-\delta,1+\delta]$ and all remaining eigenvalues are at most $\delta$. Thus every one of the twenty non-Perron eigenvalues in the band has physical energy $m(-\log r)=O(m^{-9})$, where $r$ is its ratio to the top. Moreover $\|(1-P)H\|\le\delta/(1-\delta)$ by applying $1-P$ to $q^{3V}T_z$ and inverting on the band. This bound also applies with an arbitrary reference tensored on.

## 3. Erasing almost the entire raw row

Let $A$ consist of the internal links of vertex-disjoint contractible cubical boxes. Assume the graph of the other links $B$ has one nonisolated connected component containing three loops at a common base generating the spatial torus fundamental group. Denote its isolated vertices by $I$. For instance take **one** box with vertices $\{1,\ldots,s-1\}^3$. The three coordinate planes through zero belong to the connected remainder, with edges to the box boundary. This erases $3(s-2)(s-1)^2$ of $3s^3$ links.

For a single density matrix $\tau_A$ independent of the orbit,
$$
                  \operatorname{Tr}_B|u_\alpha\rangle\langle u_\xi|
                          =\mathbf1_{\alpha=\xi}\tau_A .                 \tag{5}
$$
Agreement on $B$ determines the common-base tuple and kills all off-diagonal orbit terms. To evaluate a diagonal term, fix a flat configuration $x$. Any gauge preserving $x_B$ is covariantly constant on the nonisolated component. Its value at the base centralizes the three period transports and hence every loop transport. Extend that value by parallel transport on the entire row to obtain a stabilizer of $x$. Dividing out this stabilizer leaves just arbitrary gauges on $I$. They act freely since a full stabilizer fixed at the base is trivial. Thus for every $x$ the configurations in its orbit agreeing on $B$ are exactly $h x$ for $h\in G^I$, extended by identity elsewhere. Consequently the reduction is
$$
       E_{x\text{ uniform in orbit }\alpha}
                 \sum_{h\in G^I}|x_A\rangle\langle(hx)_A| .
$$
There is no division by $q^{|I|}$ in this expression. Only the identity contributes to its trace. Uniform sampling of an orbit is uniform gauge averaging from any representative. The representative on each contractible box is pure gauge. Independent vertex gauges therefore give the same law of $x_A$ for every orbit. This proves (5), including the coherences.

For any unit $\Psi\in\operatorname{ran}H\otimes K$ with arbitrary reference space $K$ and reference marginal $\sigma_K$, normalize $(P\otimes I)\Psi$. This changes the pure-state density by trace norm at most $2\delta/(1-\delta)$, by the two-vector formula. Apply (5) and trace norm contraction on both relevant marginals. Thus
$$
       \|\sigma_{AK}-\tau_A\otimes\sigma_K\|_1\le4\delta/(1-\delta).       \tag{6}
$$
This holds on every subset of $A$ and for normalized survivors in the band after any wait. For a local projection of flat probability $p$ the square root of its actual probability differs from $\sqrt p$ by at most $2\delta/(1-\delta)$ by comparing the two unit vectors. Thus even relative operator bounds hold uniformly when $p m^{20}\to\infty$. On a matching of $k$ links whose removal leaves a connected graph carrying the three generators, the same proof gives the uniform product state on those links. Each endpoint pair is independent under gauge averaging and $I$ is empty. Specifying irreducible labels of dimensions $d_i$ then has probability $\prod_i(d_i^2/q)$, by the regular representation. For $k=o(\log m)$ even the least probable tuple satisfies the relative requirement.

**Decision.** This local isotropic finite-group system has a simple finite-box Perron vector, an entire band of locally invisible states and a purity tending to $1/21$ at every fixed positive physical aspect considered. Center twists alone cannot test the commuting triples. Contractible observations can miss the full slow subspace even when the omitted links are only a surface-order set. The upper in (3) grows with volume at fixed $m$. This example does not determine the stationary infinite-spatial-volume theory at fixed cutoff or a total matched continuum representation. It gives no obstruction specific to ordinary SU(2).

## Reading and checks

The default code search “S3 flat gauge commuting triples” was empty. Open PR search “S3 flat gauge” returned unrelated assembly and campaign material. Shawn X. Cui, Dawei Ding, Xizhi Han, Geoffrey Penington, Daniel Ranard, Brandon C. Rayhaun and Zhou Shangnan, [§3.2, equations (36)–(40)](https://arxiv.org/pdf/1908.02829#page=11), separate orthogonal exterior records and use boundary gauges to obtain equal Schmidt weights in two spatial dimensions. Equation (5) uses the common-base holonomies and the full stabilizer in three spatial dimensions. Neither (3) nor the finite-penalty comparison is imported. The exact checks use finite configuration sums, including a one-vertex cellulation for transfer normalization, and tests that remove a generator or a wrap datum.
