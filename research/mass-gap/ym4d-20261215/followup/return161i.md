# SR161i. All rare returns and a square-summable spectrum through the cube-root window

22 December 2026 UTC. OpenAI Codex. Working proof with [SP161i](sparse161i.md), [AR160i](area160i.md), [SQ160i](pressure160i.md), [LS160i](signal160i.md), [RP159i](return159i.md), [CA159i](curl159i.md) and [RS159i](space159i.md). Keep their verification open. Use the stationary infinite Wilson SU(2) laws of CA §3 and RS §1 with site and bond reflections and positivity in all axes. These include the specified volume-first laws. All raw spaces below use the actual marginal in second norm.

## 1. Claims and scale

Fix $\eta>0$ and take
$$
                   m\to\infty,\qquad m\le\beta^{1/3-\eta}.          \tag{1}
$$
It suffices to prove the claims for $0<\eta<1/40$. All physical sizes, aspects and positive lower bounds on separations in units of $m$ are fixed. Let a record be the closed cube of side $\lfloor Am\rfloor$, $A>0$. Reflect it across an empty gap $n\ge bm$, $b>0$. Denote by $K_n$ the uncentered reflected pairing operator on its gauge-invariant raw space. Let $P_n$ be the joint raw law of the two records, $Q_n$ the product of the marginals. We obtain the following estimates.

* For each record event of mass $p>0$ its conditional return is $\le C p^c$ at the stated separations for some $c>0$. For invariant events this also holds at every positive artificial iterate of $K_n$. For the cube of radius $m$ and its **entire exterior** starting at radius $Dm$, CA (4)–(5) extend to (1), with sufficiently large $D$ as specified there.
* For every $b>0$ there is $\delta>0$ with
$$
              \sup_{n\ge bm}\|dP_n/dQ_n\|_{2+\delta}\le C.          \tag{2}
$$
This includes separations small compared with the record. When $n/m\to T>0$, all centered ordered eigenvalues converge **in $\ell^2$** to those of RS (1), the invariant Gaussian curl operator. Thus also the full squared likelihood integral converges to one plus the sum of the limiting centered squares.
* On the buffered raw-second-norm-bounded completion of RS §1 the time and space representation is the common-color invariant Maxwell representation there, including its simple vacuum and continuous positive spectrum down to zero. This conclusion refers to this short calibration. It has no implication of a positive mass at a physical calibration.

The argument does not compare the raw four-dimensional interiors to Gaussian fields in total variation. On sequences with $m^4/\beta\to\infty$ a nonlinear statistic on one interior can distinguish them by [OB158i](odd158i.md).

## 2. Two exact separations

In a closed lattice cube use its tangential surface links $S$, those belonging to the boundary subcomplex. Every plaquette meeting a nonsurface interior link lies in the cube. Conditional on $S$, the interior filling has the same law for all exteriors by DLR, with the pure boundary faces canceling. Consequently for two disjoint cubes the likelihood against the product of their marginals is exactly the likelihood on their two surfaces pulled back to the records. Indeed both laws extend by the same product of conditional fillings. The same argument for one cube and the exterior of a larger concentric cube uses first the smaller filling and then the larger interior conditional on its surface. The exterior beyond that surface is a common kernel under joint and product. These are identities of measures. They hold without positivity of transfer or symmetry. In particular all likelihood moments are unchanged.

For a record word $f$ write $f_S=E[f\mid S]$ by this finite filling. It is contractive in raw norm. It preserves gauge invariance and commutes with translations and reflections, by changes of variables. Pairings between disjoint cubes use $f_S$ and $g_{S'}$ exactly. Even for unrestricted functions the pairing sees only their invariant averages, since the two sets of vertices are disjoint.

## 3. The two laws on surfaces

For every fixed finite list of surfaces in a box of width $O(m)$ let $\mu$ be the Wilson law of the list and $\nu$ the infinite scalar Green experiment of SP with Haar vertex gauges. For every fixed $0<a<1$,
$$
 \mu(E)\le(1+o(1))\nu(E)^a+e^{-\beta^{1-\eta}},\qquad
 \nu(E)\le C_a\mu(E)^a+e^{-\beta^{1-\eta}} .                        \tag{3}
$$
Here and below a list may use a subset of the union and all fixed enlargements are allowed. We give the details of the extension from RP.

Use the replication in RP §2, now with SP at margin $\eta/2$, patch width $n_0$ a sufficiently large fixed multiple of $m$. The $K^4$ copies in that geometry have $O(K^4 m^3)=o(\beta^{1-\eta})$ coordinates, within the SP budget. For invariant events reflection of the growing marked rectangle gives the lower $\mu(E)^{l^4}$ on $l^4$ copies for dyadic $l$. Pass to periodic by DLR, paying $O(\beta(l\ell)^3)$ in log, shorten each even trace of the alternating marked slabs by the eigenvalue sequence inequality of RP, and let $l$ increase at fixed cutoff. The unmarked pressure difference is $O(J/M^4)$ by SQ (1), §5 and [AX158i §4](extend158i.md) at the sixteen $M,2M$ corners. The common $\kappa/\beta$ cancels. Thus RP (4) holds with factor $e^{CJ/K^4}$. Take the $K^4$-th root of SP (1). The free experiments on the copies are independent with the same reflected probability. This gives (3)'s first bound, since the margin $\eta/2$ absorbs the root in the exceptional term.

For the second bound add one enclosing surface at radius $D n_0$ with $D$ sufficiently large and fixed. Let $B$ say that the conditional Wilson filling probability of $E$ there is at most $2\mu(E)$. It has $\mu$-probability at least half and thus $\nu$-probability bounded below. On a new SP torus with one enlarged occupied patch the same filling gives probability at most $2\mu(E)$ to $E\cap B$. This intersection still uses only $O_D(m^3)$ coordinates. Apply reverse SP, then RP §3's free cross bound $O(1/D)$ in Hilbert–Schmidt norm between the inner links and the added surface. The product probability $\nu(E)\nu(B)$ is at most a fixed constant times $\nu(E\cap B)$ to any prescribed power below one by increasing $D$. Take both powers close enough to one. Gauge averaging and integration over level sets give (3) for arbitrary indicators as in RP. Its first inequality implies total variation $o(1)$ by sending $a$ up to one after the sequence limit, applying also to complements.

## 4. Far exterior and all probabilities

Let $P,Q$ denote the joint and product in the exterior claim. Work on just the two surfaces by §2. For large fixed $D$ the whitened cross matrix of their free fields has Hilbert–Schmidt norm $\le C/D$ by RP §3. Hence the Gaussian likelihood has any prescribed fixed moment $q$ by choosing $D$ sufficiently large, also after the observation by conditional Jensen. By (3) on the joint list and twice on the individual marginals,
$$
            P(E)\le C Q(E)^\theta+C e^{-c_0\beta^{1-\eta}}           \tag{4}
$$
for any prescribed $\theta<1$ sufficiently close to one. Indeed the power available is $a^3(1-1/q)$, using sections and level sets for the product as in CA §3. For $Q(E)\ge e^{-c_0\beta^{1-\eta}}$ absorb the error. Below that threshold use [AR (2)](area160i.md) at a still larger moment, giving $P(E)\le e^{C m^3} Q(E)^{\theta'}$ with $\theta'>\theta$. This costs a bounded factor against $Q(E)^\theta$ since $m^3=o(\beta^{1-\eta})$. Thus the additive error is removed. For prescribed $p_0>1$ take $\theta>1-1/p_0$. Testing likelihood upper sets and integrating gives the uniform $p_0$ norm. Restricting the exterior only decreases this cost.

Apply this with $p_0=4$ to the record and a sufficiently distant reflected partner at gap $D' m$, rounding radii and increasing $D'$ as needed. Hölder gives joint mass $\le C p^{3/2}$. As in RS §2 write $K_n=J_0^*R^n J_0$ with $R$ the positive time contraction and $J_0$ the raw-to-reflected contraction (precompose with gauge averaging on unrestricted inputs). By spectral interpolation and monotonicity, at all $n\ge bm$ the joint mass is $\le C p^{1+c}$ with $c=\min(b/D',1)/2$. Since $0\le K_n^j\le K_n$ for integer $j\ge1$ this proves the return claim. The [CR60 (2)](critic60.md) quantities vanish throughout (1). No probability floor is imposed.

## 5. Nearby boxes and the extreme tail of the square

First take $b m\le n\le D'm$. The whitened cross covariance of the **unprojected** free link lists has Hilbert–Schmidt norm $\le C_{A,b,D'}$ by the two cutoff calculation of RP §3. Its operator norm is bounded below one by a fixed margin. To see this let two unit linear readings correspond to currents $u,v$ on disjoint lists in the dual of whole-lattice gradient norm. Test $u-v$ on the Green potential of $u$ multiplied by a scalar cutoff one on the first list, zero on the other, with gradient $\le C_b/m$ and support width $O_A(m)$. The pairing is one. The test has gradient norm $\le C_{A,b}$ by the local second-norm estimate in SP §5. Thus $\|u-v\|_{-1}\ge c_{A,b}$. Changing a sign or phase proves the assertion. Consequently the joint Gaussian likelihood has a bounded moment $q>2$ uniformly. In the scalar formula of [CV §2](change159i.md) choose $(q-1)\rho<1$ for the upper bound $\rho<1$ on the cross norm, and sum the log costs by the Hilbert–Schmidt estimate. So (4) holds for the two record surfaces with **some $\theta>1/2$**.

A separate estimate is needed for sets much smaller than the additive error. Write $x,y$ for the surfaces with marginal $\pi$ in reflected coordinates, $k_n$ for their joint density against $\pi\otimes\pi$. Partition the first surface into at most $\exp(C_A m^3\log\beta)$ cells of diameter $\le 1/(\beta(1+m)^3)$ in the maximum link chord metric (here $\log m\le C\log\beta$). Use finite sphere nets on each SU(2) and their measurable cells. For $x,x'$ in the same cell, the conditional kernels in $y$ are comparable within a fixed factor. In fact changing $x$ to $x'$ changes the action by at most $C_A$ uniformly in all other links since only $O_A(m^3)$ faces meet $x$. To see this also for an infinite state, disintegrate first over the complement of the first surface, using the strictly positive finite conditional density on that surface. The ratios of these densities and then their marginal ratios are bounded. The conditional laws of the complement given the surface inherit the two factors. Thus for cell $B_i$ of mass $p_i>0$,
$$
            k_n(x,y)\le C p_i^{-1}(K_n1_{B_i})(y)\le C/p_i
                    \quad (x\in B_i)
$$
almost everywhere, identifying surface functions with record functions. Symmetry and §4 give
$$
 \|K_n1_{B_i}\|_2^2\le\langle 1_{B_i},K_n1_{B_i}\rangle
                                    \le C p_i^{1+c}.
$$
This use of unrestricted cells is valid by the disjoint gauge averages of §2. Therefore, for $0<\sigma<c$,
$$
        \int k_n^{2+\sigma}\,dQ_n\le C\sum_i p_i^{c-\sigma}
                                    \le \exp(C_A' m^3\log\beta).   \tag{5}
$$
The cost of a very small marginal cell has disappeared. Choose $\theta$ in (4) slightly smaller if necessary so that $1/2<\theta<1-1/(2+\sigma)$. On smaller sets apply Hölder with (5), absorbing its cost because $m^3\log\beta=o(\beta^{1-\eta})$. On larger sets absorb the additive term of (4) as before. This gives (2) by integration with $2<2+\delta<1/(1-\theta)$. For larger gaps use §4. The large-$D$ exterior argument alone would only give a higher-power trace bound after time interpolation.

## 6. The free lift on a surface

Use the free-box co-closed lift $W=G-d(d^*d)^{-1}d^*G$ of CA (1) in each chosen disjoint cube, using a single infinite Gaussian draw. One may replace the links on its surface by $e^{W/\lambda}$ with independent Haar gauges, at total variation cost $o(1)$ for the joint observations of §3. In detail use the finite list of **all** Gaussian coordinates of these cubes in the change of standard variables of CA §1. Their covariance inverse square root has norm at most four. The slots of the free-box projection including the vertex potential have row norms bounded by log powers of $m$, as proved there. Use CA (2) only in the observed coordinates and the identity in all others. Thus on the convex high-probability slot cutoff the shift and Hilbert–Schmidt derivative in CA (3) cost at most
$$
             \operatorname{poly}(1+\log m)\,m^{3/2}/\lambda=o(1).
$$
The signed determinant argument following CA (3) gives total variation $o(1)$, including for fixed additional disjoint unprojected surface observations. The vertex gauges absorb the exact gauge in CA (2). The full interior array under Wilson was never an output of this change.

This also proves the exterior squared bound of CA (5). Project only the inner cube. Each test of its projected links annihilates gradients in that cube, hence has zero directional sums. Subtracting the constant-in-the-first-slot Green kernel as in CA §3 gives squared whitened cross norm $\le C D^{-4}$ by the mixed first differences on the two collars. The degree-one contribution to the Gaussian likelihood vanishes under the independent observation gauges by constant color rotation. Thus the squared likelihood minus one is at most $C D^{-8}$ after projection to observations. Transfer by total variation using §4 at moment three in the variational formula for the squared likelihood, truncating the test at a fixed height then sending that height to infinity. This gives the same upper on the limit superior, uniformly in the choice of sequence for each large fixed $D$.

## 7. Ordered eigenvalues and the sum of their squares

Take $n/m\to T>0$. For the upper min-max bound take finitely many orthonormal centered invariant words on the full record and condition each on its own surface. Their reflected Gram matrix is unchanged and their raw Gram matrix is bounded above by identity. Clip by a common mask at a height tending to infinity slowly enough for (3) and §6. The discarded union has vanishing probability. Its reflected cost tends to zero uniformly on their unit span by §4's indicator bound and the dyadic decomposition of RS §2. Apply the same masked surface functions to the co-closed free lifts. Their raw matrix is still bounded by identity plus $o(1)$, and their reflected matrix has error $o(1)$. They are now functions of the additive curl on the entire cube, invariant under common color rotation. Their means are $o(1)$ by the raw tail estimate and total variation.

Use the first-space representatives and compactness in RS §3, unchanged since this step concerns only the Gaussian lattice at $m\to\infty$. In each fixed Hermite degree take weak limits of the bounded face representatives, use the strong projection limit for the raw inequality and the compact separated kernel for reflected convergence. The one-color cross norms are eventually $\le\rho<1$, so the higher degrees have a geometric tail in the pairing. This gives the upper min-max bound as in RS. For the lower use LS §§1,5 directly on the original Wilson words, since (1) implies its power hypothesis. Approximate any fixed number of continuum invariant eigenvectors by bounded common-box cylinders. Their raw and reflected Gram matrices converge. Thus every ordered eigenvalue has the limit in RS (1).

To pass to the square sum, the Gaussian **lattice** curl operators on these cubes themselves converge in ordered $\ell^2$, including all invariant degrees. Here are the details needed beyond fixed-index compactness. The separated first kernel on ordinary face second norms converges in Hilbert–Schmidt norm by [SP114i §2](spectrum114i.md). On either side the least-norm lifts into ordinary face representatives have bounded norm by RS §3. Hence the tail of the squared first singular values tends uniformly to zero by finite-rank approximation in Hilbert–Schmidt norm, even with the lifts on both sides. In each fixed tensor degree the same holds by tensor product approximation and compression to invariant symmetric tensors. The upper weak extraction and lower smooth approximation of RS §3 give fixed-index convergence there as well. For the tail in degree take $z>1$ with $z\rho^2<1$. Writing $s_i$ for the first singular values with color multiplicity, the degree-weighted sum of squared Hilbert–Schmidt norms before imposing invariance is
$$
                    \prod_i(1-z s_i^2)^{-1}\le C_z,
$$
by the symmetric occupation basis and bounded $\sum s_i^2$. This proves the assertion for the Gaussian operators.

Finally the square integral for Wilson equals the supremum of $2P_nf-Q_n f^2$ on the surface pair. Restrict to $|f|\le H$. The loss is $O(H^{-\delta})$ by (2). At fixed $H$ the change to §6's projected observations is $o(1)$ by total variation. Their supremum is at most the squared Hilbert–Schmidt norm of the full invariant Gaussian curl pairing including constants. Indeed conditional on the two additive curls the two observation kernels are independent and each is invariant under its own constant color rotation. They act as contractions into the invariant spaces. Send $H$ to infinity. This gives the upper bound for the sum of squares. The fixed-index limits give the reverse by Fatou, hence ordered $\ell^2$ convergence. The uncentered constant contributes exactly one.

## 8. Exhaustion on the buffered completion

For each buffered word choose one containing cube with positive buffer and use §2, then the clipped lift of §7. This gives the same pairings between any two such words after reflection, including their fixed translations preserving the buffers. Use a height increasing sufficiently slowly by the diagonal over geometric bounds in RS §2. The weak extraction there on a common ultrafilter gives an isometry into the invariant reflected Maxwell space intertwining translations. The image need not have the same **raw** representatives as the Wilson cylinders of LS. The following argument verifies surjectivity without assuming any joint convergence of a moving surface word with a bulk smear.

Fix one physical cube with buffer $s>0$, and use its uncentered compact positive continuum invariant raw pairing $K$ at gap $2s$. In this cube take a countable dense family of LS cylinders in continuum raw invariant second norm, using the same cube and frame for every finite combination. For each, take its bounded conditional surface reading as above, without clipping once the height exceeds its bound. Weak extraction degree by degree is linear on the span. Raw contractivity for every finite combination follows from the raw Gram convergence of LS and the conditional contraction, using one common lift. Thus we obtain a contraction $U$ on the continuum raw space of this cube. The reflected Gram convergence of LS and the surface isometry say exactly
$$
                              U^* K U=K .
$$
On the top positive eigenspace equality forces norm preservation and range inside that eigenspace. Its dimension is finite, so it is mapped onto itself. Contraction then maps the orthogonal complement into itself, by $U^*U=I$ on that eigenspace. Repeat in descending order. Every positive eigenspace is in the range, and their span is dense modulo the null space for the reflected seminorm of this cube. The null space is invisible in the full reflected space by Cauchy. Hence the closed image contains every invariant reflected Gaussian class supported in this cube. Taking expanding cubes with arbitrarily small positive buffers gives the whole space by RS §3. Its identification, vacuum and energy conclusions there follow.

At $A\ge128$, $T=1$ the limiting centered norm exceeds $7/8$ by [CX114i §2](crossing114i.md). A growing last crossing at the levels of [MA57](match57.md) lies outside (1), already by LS on a larger window. The surviving rare events at such a crossing are addressed only in part by [SX161i](sharp161i.md). No existence of that crossing, positive physical edge or interacting continuum identification has been obtained here.
