# GV233. Gauge derivatives force a larger negative Wilson Hessian

28 December 2026 UTC. Use the invariant scalar resolvent of [RG233 §§3–4](resolvent233.md) at $b=\beta/\sqrt m$, unit quaternion metric, unscaled Wilson action $V$, $B=\operatorname{Hess}V$ and probability law proportional to $e^{-\beta V}$. Write
$$
 a=\nabla u/(6\sqrt\beta),\quad v_i=q_i a_i,\quad
 K=\nabla a,\quad L=\nabla v,\quad L_{ij}=q_i K_{ij},\quad W=\|v\|^2.
$$
A derivative block has the differentiated vector in its **output**, the varying link in its input. Norms include expectation, the sum over links and all color components. Assume $X\ge cD>0$ and $F=o(X)$ as in RG233. Then
$$
 \boxed{\quad \|L\|^2\ge (71/62-o(1))W,\qquad
      E B[v,v]\le -(65/124-o(1)) X/\beta .\quad}                   \tag{1}
$$
In particular attaining just $8W/7+o(W)$ in the first bound is impossible. Section 4 gives a bound without the small-$F$ assumption on the actual physical gradient band. No optimal constant is asserted. The inequality is **necessary** on the actual modes. It leaves open the exclusion of this much negative curvature under the gradient weight.

## 1. Symmetry at an endpoint

Every link of positive weight has a free neighborhood of fixed radius, including all vertices used below, for large $m$. On a torus take periods at least ten. The sine weights in RG233 satisfy $\delta=\max_{i,j\text{ incident at a vertex}}|q_i-q_j|=O(m^{-1/2})$. In the periodic case $\delta=0$. The unweighted identity $Q(\nabla u)=\|Au\|^2$, the bound $\|B\|\le24$ from [HW194](force194.md) and RG233 (5) give $\|K\|^2=O(\beta D)$. Thus $\delta\|K\|=o(\sqrt D)$. All derivative identities can first be used on spectral truncations of $u$ under $A$, which preserve the strictly interior gauges. They pass in second norm by the graph convergence in RG233 §3.

At a vertex $p$ use outgoing link coordinates for every incident link, inverting incoming links. Under inversion the left velocity $z$ at $U$ becomes $-\operatorname{Ad}_{U^{-1}}z$. Write $a_{ip}$ and $v_{ip}$ for these coordinates and define $C(w)r=r\times w$ for imaginary quaternions. Infinitesimal gauge rotation by $r$ at $p$ has all eight outgoing velocities equal to $r$. In these frames
$$
       \sum_{j\ni p} K_{ij,p}=C(a_{ip}),\qquad i\ni p .             \tag{2}
$$
Indeed the invariant gradient transforms by left multiplication on each outgoing sphere. The ambient derivative of its tangent $a_{ip}U$ is $r a_{ip}U$. Projecting to the sphere removes the real part of $r a_{ip}$. This gives exactly the cross product, half the Lie bracket. At a vertex other than the endpoints of $i$ the gauge derivative of component $i$ is zero.

Define a block matrix $M$ on **ordered distinct** links $i,j$ meeting at $p$ by $M_{ij,p}=C(v_{ip})$, and zero elsewhere. Always transport both input and output to the common positive-link coordinates when assembling blocks. Each pair meets at only one vertex. Let $T=(M+M^*)/2$, so $T_{ij,p}=C(v_{ip}-v_{jp})/2$. Diagonal blocks of the symmetric $K$ are orthogonal to skew matrices. Since $C(w):C(z)=2 w\cdot z$, (2) gives
$$
 \langle L,M\rangle=4W,\quad
 \|M\|^2=28W,\quad
 \langle M,M^*\rangle
    =4W-2E\sum_p\left|\sum_{i\ni p}v_{ip}\right|^2 .
$$
The first count is over two endpoints and the second over seven partners per endpoint. The last identity follows by expanding each vertex square, with each incident link counted at both ends. Thus $\|T\|^2\le16W$. On the support of $M$, $L-L^*$ has norm at most $\delta\|K\|$ by symmetry of $K$. Consequently
$$
                    \langle L,T\rangle=4W+o(D).                    \tag{3}
$$

## 2. Removing directions annihilated by each row

Fix a link $i$ whose row $T_i$ can be nonzero. From each endpoint take the seven one-step rays other than the edge to the opposite endpoint. Denote the fourteen new vertices by $P$ and their straight one-step continuations by $P'$. All are interior. Within each set the only adjacencies are six disjoint pairs across translates of $i$ in the signed transverse directions. Between the two sets the only edges join each vertex to its own continuation. These claims follow in coordinates with endpoints $0,e_1$, using $-e_1,2e_1,\pm e_k,e_1\pm e_k$ for $P$, $k=2,3,4$.

Let $G,G'$ map vertex colors on these two sets to the full link velocities of their infinitesimal gauge rotations. A diagonal block of either Gram is $8I$, and an adjacent off-diagonal block is minus the orthogonal adjoint transport. Hence $G^*G\le9I$, $(G')^*G'\le9I$. Write $R$ for parallel color transport from $P$ to $P'$ on the continuation edges. Then $G^*G'R=-I$. Use
$$
 J_i=G+G'R/9,\quad J_i^*J_i\le G^*G-I/9,\quad
 L_iJ_i=0,\quad T_iJ_i=T_iG=:Z_i,\quad |Z_i|_{\rm F}^2=|T_i|_{\rm F}^2.     \tag{4}
$$
Here $Z_i$ is a matrix local to this proof, unrelated to the conditional scores. Indeed each of the fourteen columns of link blocks supporting $T_i$ touches just its own vertex of $P$ and none of $P'$. The row annihilation uses (2)'s remote-vertex statement. Put $S_i=Z_iJ_i^*$, and take zero rows throughout where the deterministic support is empty. Then
$$
 \langle L,S\rangle=0,\qquad \langle T,S\rangle=\|T\|^2,
 \qquad \|S\|^2\le (9-1/9)\|T\|^2.
$$
This already gives $\|L\|^2\ge(80/71)W-o(D)$ by testing (3) against $T-(9/80)S$. This step needs no small curvature. It works also for invariant gradients satisfying the same support and derivative bounds with $W=O(D)$.

## 3. The matching across each square

The first Gram estimate improves after summing the fourteen-column calculations. Specifically
$$
 \sum_i E\operatorname{Tr}(Z_i G^*G Z_i^*)\le 8\|T\|^2+o(D).         \tag{5}
$$
The off-diagonal contribution is minus twice the sum of the pairings along the six matched edges per row, including their color transports. Group these by the corresponding plaquette, each counted at all four possible row links. On one square with identity links, take the velocities in cyclic traversal order $a',b',c',d'$, reversing signs when needed. At the first link the two matched columns of $Z_i$ are
$$
       -C(a'+d')/2,\qquad -C(a'+b')/2 .
$$
Indeed the other edge at its source has outward velocity $-d'$, and the output change of frame at its target carries the inversion sign. At each remote vertex the incident connecting link receives the negative of the gauge color. Reversing the row itself makes an orthogonal output change. The sum of the four pairings is
$$
 \tfrac12\sum_{\rm cyclic}(a'+d')\cdot(a'+b')
          =\tfrac12|a'+b'+c'+d'|^2\ge0 .
$$
For actual fields trivialize three links by a tree on this face. The fourth is conjugate to the holonomy or its inverse. The pairing is a quadratic polynomial in the velocities with uniformly Lipschitz coefficients in the four links by the frame formulas. Freezing the left velocities and setting the fourth link to identity costs at most $C|1-U_p|\sum_{i\in p}|v_i|^2$ on face $p$. This is solely a frame calculation.

In fact $E\sum_p|1-U_p|^2\sum_{i\in p}|v_i|^2=o(D)$. By RG233 (8) and bounded face counts it suffices to use $q_i b_i/\sqrt6$ instead of $v_i$. The six squared chords at $i$ sum to $2(6-U_i\cdot S_i)$ with $S_i$ here the staple sum. The conditional coefficient $b_i$ omits link $i$. Thus $P_i(s_i-U_i\cdot S_i)=O(1/\beta)$ by the tilted sphere bound, and the remaining cost is bounded by a constant times $F$ by conditional projection. For the tilt estimate use $s_i\le1/\beta$ directly or scale the angle by $\sqrt{\beta s_i}$ as in RG233 (7). Cauchy proves (5).

Now (4) gives $\|S\|^2\le(71/9)\|T\|^2+o(D)$. Hence
$$
 4W+o(D)=\langle L,T-(9/71)S\rangle,\qquad
 \|T-(9/71)S\|^2\le(62/71)16W+o(D).
$$
Since $W=X/6+o(D)$ by RG233, Cauchy gives the first bound in (1). Substitution in RG233 (3) gives the second, with $(2+71/62)/6=65/124$.

## 4. The physical gradient band at arbitrary staple deficits

Take a nonconstant invariant scalar $U$ in the $A$ band through $\lambda=C_0\beta t$ for fixed $C_0$ and assume $\|q\nabla U\|^2\ge c_0\|\nabla U\|^2$ for fixed $c_0>0$. Normalize $a=\nabla U/\|\nabla U\|$ and use $v=q a$, $W=\|v\|^2$. Then
$$
        E B[v,v] \le -(222/71-o(1))W/\beta .                         \tag{6}
$$
Indeed $a$ lies in the Hodge band through $\lambda$, so $\|\nabla a\|^2\le\lambda+24\beta$. Sections 1–2 therefore apply with unit error scale in place of $D$ and give $\|\nabla v\|^2\ge(80/71)W-o(1)$. Also
$$
 Q(v)\le |\langle q^2 a,\mathcal H a\rangle|+9\beta\delta^2
     \le\lambda+9\beta\delta^2=o(1)
$$
by the symmetrization in RG233 (6). Since cofacial links can be opposite, enlarge $\delta$ to include cofacial differences too, still $O(m^{-1/2})$ by the sine formula. Inserting this into $Q$ proves (6). The gradient supplied by RG233 (1) meets the stated interior share with $c_0=(6/5)(1-\epsilon)^2c/19$ for large $m$, regardless of $F$. Thus a lower exceeding $-222W/(71\beta)$ by a fixed positive multiple of $W/\beta$ on the indicated physical band would suffice for the interior exclusion.

**Scope and controls.** The estimate only increases the negative amount that must be found in the actual Hessian. [BG193](bochner193.md) warns against a pointwise lower on horizontal directions. A scalar Gaussian has no endpoint rotation law (2) and no such cost. Both the $4/m$ and $m^{-2}$ controls of RG233 still require their respective normalized physical transfer ratios after arbitrary waits. The integrated exclusion, large-$F$ alternative, vacuum and nontrivial matched construction remain open. [Exact finite controls](gauge233.py) test the sphere rotation, ordered pairs, the two vertex sets, the face sum, the opposite transport in noncommuting frames and a wrong orientation. Reused the gauge differentiation in BG193 and the star comparison of [SC231](critical231.md), and the searches of RG233. A targeted search for Wilson gauge Hessian invariant gradient on main and open PRs returned no matches. A literature search on SU(2) invariant Hessian and orbit gradient bounds supplied no premise. Same-lineage working derivation, no independent or formal verification.
