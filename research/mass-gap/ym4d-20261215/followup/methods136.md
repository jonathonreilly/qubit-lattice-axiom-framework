# BR136. A sharp length for a false signal from bridge updates

21 December 2026 UTC. Working proof on the comparison in [GS135](signed135.md) and [LC135](local135.md). At a fixed ordinary period $n$, **every** admissible stride can fail together, even for the first triangular link after Haar tree and seed links. This remains true on smooth gauge-projected SU(2) rows with the angular bound, the closing-plaquette exponential moments and vanishing full excited trace. The comparison transfer below is spatially nonlocal and lacks the isotropic four-dimensional Wilson action. The obstruction concerns an inference from the named inputs only. **On the actual Wilson law**, §5 proves vanishing total return on a growing initial set of triangular links using spatial likelihood estimates. The adjacent remainder is open.

## 1. What changes at half a circle

Let $n$ be divisible by four. Let $R$ be the symmetric nonnegative-kernel positive semidefinite transfer divided by its top eigenvalue, with unit Perron vector $\phi$, $Z=\operatorname{Tr} R^n=1+S<\infty$. Use the ordinary $n$-circle. This includes the full isotropic Wilson transfer of [ST134](stopped134.md) with both spatial halves, time links, Haar probabilities and the gauge projection. For a real row function $|g|\le1$ of zero circle mean, resample the midpoint of an arc of length $n/2$ given its two endpoints $J$. Then
$$
  E[E(g\mid J)^2]\ \le\ \frac{2\sqrt S+S+S^2}{1+S}.             \tag{1}
$$
For a balanced sign the chance of changing it is therefore at least $1/2-O(\sqrt S)$ as $S\to0$. There is no sum over a basis and no assertion for an arbitrary rare conditioning.

Indeed put $K=R^{n/4}$ and denote multiplication by $g$ by $M_g$. The endpoint weight is $K^2(a,b)^2/Z$ and the bridge mean is $(KM_gK)(a,b)/K^2(a,b)$ on its support. The numerator vanishes elsewhere by domination. Thus the left side times $Z$ is $\|KM_gK\|_{\rm HS}^2$. Split $K=\Pi+L$ at $\Pi=|\phi\rangle\langle\phi|$. The four blocks in that square are orthogonal. The constant block costs at most $S^2$, since $0=\operatorname{Tr}M_g K^4$ and $\operatorname{Tr}L^4=S$. Either mixed block costs at most $\|L\|^2\le\sqrt S$. The last costs at most $S$ by Schatten Hölder. Equivalently, the two conditionally independent midpoint draws are the ordinary antipodes. This latter observation also gives the paired interpretation of (1) directly.

The length is sharp for the midpoint of symmetric arcs. In §2 there are strictly positive stochastic transfers with $S\le e^{-c n^{3/2}}$ such that on every shorter arc, *all* its internal labels are recovered from its endpoints with error at most $e^{-c n^{3/2}}$. In §3 a smooth version preserves an almost balanced decoded sign. A single triangular link need not decode the label. Its law depends enough on that sign for the clipped return to exceed $1/1100$ by a fixed margin, for **every** choice of GS135 parameters. In contrast the direct signed cost of ST134 tends to zero.

## 2. Simultaneous recovery on all shorter arcs

Take $d=\lceil\exp(n^{3/2})\rceil$, $D=2d$, $q$ the nearest even integer to $D^{(n-1)/2}$ and $r=\lceil\log q\rceil$. Use $d$ independent uniform permutation matrices $P_j$ on $q$ labels. Write $\Pi_0$ for uniform averaging and put
$$
 A=\frac1{2d}\sum_j(P_j+P_j^*),\qquad
 \lambda=4r/\sqrt d,\qquad
 P=(1-d^{-1})(A+\lambda I)/(1+\lambda)+d^{-1}\Pi_0 .
$$
For all sufficiently large $n$ the permutations can be fixed so that $P$ is positive semidefinite with strictly positive entries,
$$
 \|P-\Pi_0\|\le\rho=2\lambda,\qquad
 \operatorname{Tr}P^n-1\le q\rho^n\le e^{-(1/2-o(1))n^{3/2}},       \tag{2}
$$
and there are decoders $d_{k,j}(x,y)$ for the label at step $j$ along any arc of length $k<n/2$ starting at $x$, ending at $y$. On the ordinary circle, uniformly in the starting time and $1\le k<n/2$,
$$
 \Pr\{\text{any error among the }d_{k,j},\ 0<j<k\}
                \le e^{-c n^{3/2}} .                              \tag{3}
$$

To check the norm, the centered summands $(P_j+P_j^*)/2-\Pi_0$ have norm at most one. In the expected trace of the $2r$-th power of their average, words with a singleton index vanish by independence, even without commutation. There are at most $r d^r r^{2r}$ other index words, using at most $r$ distinct indices, each trace before division bounded by $q$ in absolute value. The probability that $\|A-\Pi_0\|>\lambda$ is at most $qr/4^{2r}=o(1)$. Adding the holding term gives (2).

For an open walk from a uniform label first use only $A$. Its i.i.d. letters are the permutations and their inverses as formal symbols. With probability at least $1-k/D$ the word is reduced, meaning it has no adjacent inverse pair. Look for the unique reduced length-$k$ word reaching the observed endpoint. On failure output any fixed path. For two distinct reduced words of length $k$, following one and reversing the other, then reducing, gives a nonempty reduced word of length at most $2k$. For a fixed initial label the probability that it returns there is at most $2k(2k+1)/(q-2k)$. Reveal entries of the random permutations along the reduced walk. Until the first repeated vertex, the next query is fresh: the incoming edge in reverse is the only previously exposed incident choice at that vertex and is excluded. Conditional on the exploration, the output is uniform among at least $q-2k$ options. Sum the probabilities of hitting a seen vertex. This proof allows repeated generators throughout the word.

A union bound over the at most $D^k$ competitors and the extra moves in $P$ bounds the expected open-walk decoding error by
$$
 k(\lambda+d^{-1}+D^{-1})+
       D^k\,2k(2k+1)/(q-2k)\ \le\ e^{-(1/2-o(1))n^{3/2}}.
$$
Use Markov's inequality on the sum over $k$ to fix one choice passing this test with total error $\le e^{-n^{3/2}/4}$ as well as (2). To close the circle let $B_{xy}\le P^k(x,y)$ sum the bad path weights. Its open error is $\sum B_{xy}/q$. On the circle the error is $\sum B_{xy}P^{n-k}(y,x)/\operatorname{Tr}P^n$, at most the open error plus
$$
 \|P^k\|_{\rm HS}\|P^{n-k}-\Pi_0\|_{\rm HS}
 \le \sqrt q\,\rho^{n-k}+q\rho^n .
$$
Both terms vanish exponentially in $n^{3/2}$ over the entire stated range. This proves (3) without a pointwise mixing estimate at time $n-k$.

At equilibrium a redraw on one such arc changes any internal labels with probability at most twice (3), since the two draws share the decoder. For the discrete system even a choice of the next arc depending on the entire current configuration, with a fresh unmodified bridge on it, cannot induce a first change with appreciable probability through $e^{c' n^{3/2}}$ draws for sufficiently small $c'>0$. Until the first change the configuration is the initial one. Bound the maximum conditional chance of a change by the sum over the at most $n^2$ arcs, then average over the initial circle and sum over trials.

## 3. Smooth gauge projections and a localized triangular link

Take spatial side $s=2n$ and $\beta=\beta_n\to\infty$ with $\log\beta=O(\log n)$. Use all $3s^3$ spatial links with probability Haar. In [CP110 §2](period110.md)'s order the $2s^3-2$ triangular links can be replaced by their successive closing plaquette quaternions, preserving product Haar by a translation or inversion at each step. Denote these coordinates by $u_b$. The tree and the three winding seeds are left unchanged. Put $H(u)=\beta(1-\operatorname{Re}u)$ on unit quaternions, and
$$
 p_j(u)=\frac{\exp(-a_j H(u))}{\int\exp(-a_j H(v))\,dv},\qquad
           (a_0,a_1)=(1,3/2).
$$
Give each label $i$ a binary word $w_i$ on the triangular coordinates. Use a balanced first bit and pairwise distance at least a quarter of the remaining length on the other bits. Such words exist for large $n$ because $\log q=O(n^{5/2})=o(s^3)$. Indeed independent fair remaining bits give probability $\le [(1+e^{-1})e^{1/4}/2]^b$ for any pair to have fewer than $b/4$ disagreements on $b$ bits, by exponential Markov. Sum over all pairs.

Use unit features $h_i(x)=\prod_b \sqrt{p_{w_i(b)}(u_b(x))}$ and the transfer and normalization
$$
 T(x,y)=\sum_{i,j} h_i(x)P_{ij}h_j(y),\qquad R=T/\|T\| .            \tag{4}
$$
This is smooth, strictly positive, positive semidefinite and invariant under independent vertex gauges on either row, since each plaquette half trace is invariant. Every single-link conditional on an ordinary circle is a mixture of normalized sphere densities with field norm at most $6\beta$. Indeed a row occurs with a product $h_i h_j$. At most four included spatial plaquettes touch an edge, with coefficient at most $3\beta/2$ apiece, and the half trace is a unit linear form in the edge quaternion. Mixtures use the actual conditional weights. This argument also applies to a final parity update after restoring the neighbors of a strided link. Every closing plaquette satisfies $E e^{H/2}\le C$ since under each normalized $h_i h_j$ its rate is at least one and CP110's Haar integral is comparable to $\beta^{-3/2}$ at the resulting fixed rates. Tree and seed coordinates are independent Haar, independent also of the other rows.

Write $F$ for the column operator of the $h_i$, $G=F^*F$. Uniformly for large $\beta$, $\int\sqrt{p_0p_1}\le\eta<1$. Indeed $H$ under $p_j$ tends to a gamma law of shape $3/2$ and rate $a_j$ by the density proportional to $\sqrt{h(2-h)}\,dh$ of $h=H/\beta$, scaling and dominated convergence. The two limiting probabilities of $H\le1$ differ, giving the strict affinity bound by Cauchy on the event and complement. Consequently $G_{ii}=1$ and $G_{ij}\le e^{-c s^3}$ for $i\ne j$. Put $\delta=q e^{-c s^3}$. Then $\|G-I\|\le\delta$. The nonzero spectrum of $T$ is that of $P^{1/2}GP^{1/2}$, within $\delta$ in ordered eigenvalues of $P$ by the variational principle. Thus
$$
 S=\operatorname{Tr}R^n-1\le q[(\rho+\delta)/(1-\delta)]^n
 \le e^{-c' n^{3/2}}.                                            \tag{5}
$$
The true top matters here. At all earlier positive integer periods the log heat is at most $\log q=O(n^{5/2})$ by rank.

The ordinary row process is within $e^{-c'' s^3}$ in total variation of the following experiment. Take the ordinary $P$-circle and draw rows conditionally independently with density $h_i^2$ at label $i$. Indeed the terms of the expansion of $\operatorname{Tr}T^n$ with equal incident labels at every row have precisely that law after normalization, with total weight $\operatorname{Tr}P^n$. The remaining terms are positive, of total weight at most $qn\delta(1+\delta)^{n-1}$ by the same eigenvalue comparison. The row decoder choosing the largest $h_i$ makes error at most $\sum_{j\ne i} G_{ij}\le\delta$ under $h_i^2$, by integrating $h_i^2\le h_i h_j$ on each competing event. Break ties deterministically. Decoding the endpoints of a shorter arc and using (3) therefore predicts the decoded internal labels, with total error at most $e^{-c_1 n^{3/2}}$ on the actual circle. This is an averaged assertion, with no conversion of total variation to a uniform bound at fixed endpoints.

## 4. Failure after both clippings

Consider the first triangular link, at which the strict prefix $z$ consists only of Haar tree and seed links. Conditioning on them has no effect on the other coordinates. In particular the vector of plaquette readings and the decoded label have the same laws at every such prefix. For every stride $a$ with $n/a$ divisible by four and at least eight, one redraw of row zero in the stationary parity chain changes its decoded label with probability at most $2e^{-c_1 n^{3/2}}$. The old and new decoded labels have the same predictor from the two neighbors at distances $a$ on either side, an arc of length $2a<n/2$. Both marginals are stationary. The same applies through any deterministic sequence of equilibrium bridge updates with such arcs by summing the errors. For the smooth transfer we need only a fixed schedule given $z$.

Let $f$ be the decoded first bit written as a sign, and $g$ the indicator of $H(u_1)\le1$, centered at its true conditional mean given $z$. Under the discrete $P$-circle the label marginal differs from uniform by $O(\operatorname{Tr}P^n-1)$ in total variation, by the nonnegative diagonal of $P^n-\Pi_0$. Thus by §3,
$$
 |\langle g,f\rangle|\longrightarrow \Delta/2,\qquad
 \Delta=\frac{2}{\sqrt\pi}\int_1^{3/2} \sqrt t\,e^{-t}\,dt
 >\frac{1}{10}.
$$
Here the limit uses the gamma laws and the balance of the assigned bit. If $K_z$ is the parity sweep on even rows, it is a positive self-adjoint contraction by [GS135 §1](signed135.md). For $1\le t\le 4n^2$, $r_t=\lceil t/2\rceil$,
$$
 \langle g,K_z^t g\rangle
 \ \ge\ \|K_z^{r_t}g\|_2^2
 \ \ge\ |\langle g,K_z^{r_t} f\rangle|^2
 \ \ge\ \Delta^2/4-o(1).                                        \tag{6}
$$
Indeed $f$ has unit second norm and the expected difference from its initial value at $r_t$ sweeps is bounded in absolute first moment by $4r_t e^{-c_1 n^{3/2}}$. All errors are uniform over the allowed choices at $z$.

To retain the **inner** clipping, take LC135's common midpoint $D_*$ including the randomized lag. Write $a_{D_*}$ for the conditional link density at either end and $h$ for its marginal at $z$. Conditional independence of the ends gives $W(u)=\operatorname{Var}(a_{D_*}(u))/h(u)^2$. Since $c_*=[2(1-e^{-1})^2]^{-1}>1/2$,
$$
 \begin{aligned}
 B_i(z)&=\int h\min(1,c_*W)
 \ \ge\ E_{D_*}\int\frac{(a_{D_*}-h)^2}{2(a_{D_*}+h)}\\
 &\ge E_{D_*}\big|E(g\mid D_*,z)\big|^2
   =E_t\langle g,K_z^t g\rangle
   \ \ge\ \Delta^2/4-o(1).
 \end{aligned}                                                    \tag{7}
$$
For the first inequality, the expected integrand is bounded both by $h$ and by $\operatorname{Var}(a_{D_*})/(2h)$. For the second, Cauchy lower bounds the integral by squared total variation. The plaquette event is a single-link event at this prefix. Thus even $E[1\wedge\sum_{\rm triangular}B_i]$ exceeds $1/1100$ eventually. The same conclusion holds for the compressed $B_i^\circ$ at the logarithmic resolution of LC135, by the just-proved six-face bound and closing-plaquette tails, the only model inputs used by its approximation. In contrast (5) and ST134 (1) give $C_n\to0$ for the signed comparison, and LC135 (4) retains that limit.

## 5. A genuine Wilson distinction at growing prefixes

The first-gate failure above can be excluded for a growing initial list on the **actual** isotropic Wilson circle. This uses the spatial comparison inputs of [PF115 §§2–3](prefix115.md) including its annular likelihood, finite-period patch and transport estimates. We give the extra argument because an upper on mutual information does not automatically control a sum of conditional return variances. In particular small preceding likelihoods must be treated before squaring.

At the [MP112](match112.md) phase calibration let $n\sim A m$ be a multiple of eight, $A>0$ fixed, side $s=2n$, and take
$$
 R_0=\left\lfloor\frac{\beta^{1/8}}{\log(2\beta)}\right\rfloor,\quad
 l=\max\{b,\lceil\log(2\beta)\rceil\},\quad
 1\le b\le R_0^{1-\epsilon},\quad 0<\epsilon<1 .
$$
Here $b$ measures a spatial cube and is unrelated to the burn-in parameter of GS135. For fixed $0<\alpha<2$ and $1\le H\le c_{\epsilon,\alpha}(s/R_0)^3$ there is a full triangular order, with three wrap seeds read **after** the initial cubes, for which
$$
 \sum_{\text{initial }H b^2(2b+3)\text{ closings}} E B_i
        \ \le\ C_{\epsilon,\alpha} H(l/R_0)^{2\alpha}.             \tag{8}
$$
Use any admissible strides at least $R_0$ and admissible GS135 times, in particular $a=n/8$ with both polynomial parameters one. The same bound holds for the sum of $E v_i$ by GS135. At the logarithmic resolution of LC135 its total approximation error remains $o(1)$ for either sum. For example $b=\lfloor\sqrt{R_0}\rfloor$, $\alpha=3/2$, $H=\lfloor\min(c_{\epsilon,\alpha}(s/R_0)^3,R_0)\rfloor$ give $O(R_0^{-1/2})$ with $\epsilon=1/2$. The number of tested links diverges. The suffix still contains order $s^3$ links.

**The geometry.** Start with the CP110 tree in directions $1,2,3$ from the origin. Place $H$ open spatial cubes of side $b$ with lower corners $(x_j,y_j,z_j)$ in $[s/4,s/2]^3$ on a Cartesian grid of pitch at least $10D R_0$ for a fixed integer $D$ chosen below. Use pitch $\lceil10D R_0\rceil$, so the claimed number fits for a small enough constant. Order the cubes by nondecreasing $x_j$ with ties arbitrary. Make the following exchanges in the tree.

* For each cube, on its base $x=x_j$ install the nonwrapping two-dimensional tree in directions $2,3$ from its lower corner. Remove the edge entering each base vertex from $x_j-1$, except for the lower corner itself. This is a spanning tree. Every vertex other than the origin still has one parent. Following parents decreases the first coordinate or follows one of the base trees toward its root, then decreases the first coordinate unless already on the original plane $x=0$, where the original tree leads to the origin.
* The resulting tree restricts to an internal CP110 tree on each cube. Its path to the lower corner starts along the third axis, then moves in direction two on $x=0$, then follows direction one along the straight line at $(y_j,z_j)$. Any preceding exchanged base on this line has the **same** transverse lower corner, by the grid pitch, and so its entering edge was kept. Within each cube read all its remaining links by CP110's nonwrapping recursion, giving $3b(b+1)^2-(b+1)^3+1=b^2(2b+3)$ closings per cube.
* Insert the three axial wraps. Complete the plane $x=0$ as usual. At each successive plane first recover every missing entering edge. Proceed outwards in each installed base tree. The parent's entering edge, the base-tree edge and its parallel copy on the preceding plane are available, so the child's entering edge closes a unit square. Now propagate the transverse edges to this plane as usual, skipping known links. Complete the first-axis wraps by the usual base-tree propagation. Thus the remaining order is still triangular.

At a fixed tree, turning an off-tree link into its product based at the origin is a Haar-preserving change. Rooted vertex averaging makes the entire tree independent of all those products and of the other time rows, including when strided. Thus the calculation can be done on based products. The current cube's attachment enters along the negative first axis, a reflection of PF115 §3. The continuation beyond the surface lies in the exterior. Every earlier product uses either a smaller first coordinate separated by at least the pitch apart from its internal extent $b$, or a parallel entrance path and cube at transverse separation at least the pitch apart from $b$. The common base plane is far away. Hence all earlier products are exterior to the box of radius $D R_0$ about the current lower corner. If $s/\beta\to\infty$, the delayed seeds still cost $O(e^{-c s/\beta})$ together: for each loop keep a collinear segment of length $\ge s/4$ beyond all used paths on that axis, condition on everything else after forgetting the tree assignments, and apply the convolution proof of CP110 (3a). The other axial loops do not use those segment edges. Otherwise retain the actual seed tests.

**Smoothing the entire likelihood.** The MP112 bounds imply $R_0\to\infty$ and $R_0\log^2(2\beta)=o(n)$. The torus adjustments of PF115 §2 therefore apply at the present periods: all patches of radius $O_D(R_0\log(2R_0))$ embed, their repeated seam cost $O_D(R_0\log(2R_0)\log(2\beta)/n)$ is $o(1)$, and $\log\beta=O(ns^3)$. These are the local size conditions used there, independent of the long paths in PF115 §4.

Fix any finite $p>2$. For a sufficiently large fixed $D=D(p,\alpha)$ the centered likelihood kernel of one PF115 §3 transport, from radius $u$ to $Du$ with $l\le u\le R_0$, has operator norm at most $D^{-\alpha}$ and $L^p$ norm under the product marginals bounded by $C_p$. The first estimate is PF115 (2), with the Hilbert–Schmidt norm as upper. For the second, in its two-range proof choose the event exponent $\theta>1-1/p$ instead of just $\theta>2/3$, increasing $D$. Indeed [RR114i (4)](rare114i.md) allows every prescribed fixed positive moment when $D$ is large, the two patch comparisons have exponents arbitrarily near one, and the factor $C\beta^{3/2}e^{C_{\theta'}u^4}$ for tiny events is absorbed as there with $\theta<\theta'<1$ and $u\ge\lceil\log(2\beta)\rceil$. Applying the event bound to a likelihood exceeding $t$ gives tail $O(t^{-1/(1-\theta)})$ under the product measure, sufficient for the stated norm.

Iterate through $k=\lfloor\log_D(R_0/l)\rfloor$ rings, at least two eventually. The based conditional kernels compose with isometries as in PF115 §3, including the common color conjugations. Subtract constants at each stage since all transitions preserve the respective means. Leave the first and last kernels as functions. At a given inner and outer point the resulting centered density is bounded in modulus by
$$
 D^{-\alpha(k-2)}
 \|K_1(x,\cdot)\|_2\,\|K_k(\cdot,y)\|_2 ,
$$
where $K_j$ here denotes a centered likelihood kernel. Indeed the intervening pairing costs the product of the operator norms. Inclusion of a surface record into a full cube is isometric and its adjoint is a contraction. Integrate in $x,y$ under the marginal product and use Jensen on each second norm. This gives $L^p$ cost $C_p(l/R_0)^\alpha$. Restoring the whole exterior costs nothing by conditional disintegration. Conjugating the inner record along the exterior continuation preserves the reference inner marginal at each fixed exterior point, by simultaneous rotation invariance of the inner marginal.

Let $Y$ be the ordered based chords of this cube, $W$ the previous cubes' products and $O$ the odd retained rows. They lie in the indicated records since the final surface radius $lD^k\le R_0\le a$ and the exterior includes the surface itself. Passing to these subrecords by conditional Jensen gives
$$
 Q=\mu_Y\otimes P_{W,O},\quad
 L=dP_{Y,W,O}/dQ,\qquad
 \|L-1\|_{L^p(Q)}\le C_p t,\qquad t=(l/R_0)^\alpha .             \tag{9}
$$
Here $\mu_Y$ is the inner reference marginal before the exterior conjugation. The calculation does not assume it is the final marginal. To allow a stride selected from the prefix, take $O$ instead to be **all** rows at cyclic time distance at least $R_0$ from zero. This enlarged record is still exterior. It dominates the conditional variances below by projection for each fixed prefix.

**The conditional denominators.** For $j$ chords already read inside the cube put $L_j=E_Q[L\mid W,O,Y_{\le j}]$, $M_j=E_Q[L\mid W,Y_{\le j}]$. These two martingales start at one. Under the actual law, given the prefix $z=(W,Y_{<j})$ and respectively with and without $O$, the next densities are
$$
 f_O=\mu_j L_j/L_{j-1},\qquad h=\mu_j M_j/M_{j-1},
$$
where $\mu_j$ is the reference conditional density. Both are bounded by $B=C(1+\beta)^{3/2}$ by the six-face rule, first restoring the tree. For fixed $z$ the GS135 diagonal return ratio at lag one minus one is $\operatorname{Var}(f_O(u)\mid z)/h(u)^2$ for the odd record, by conditional independence. All later returns are smaller by positivity and contraction, first for small-ball indicators and then by differentiation. Enlarging $O$ increases the variance. Thus it suffices to sum the inner-clipped bound formed with this variance.

If $M_{j-1}$ or $M_j$ lies outside $[1/2,2]$, pay the $h$ branch of the clipping on the corresponding histories or proposals. The integrated cost is $O_p(t^p)$ by (9), Jensen and the change to the actual marginal density $M_{j-1}$ or $M_j$ on the relevant event. For the remaining part split the conditional second moment of $f_O-h$ according to $L_{j-1}\in[1/2,2]$ or not. For the bad part use $\min(x,y/x)\le\sqrt y$ after subadditivity of the minimum in the second argument. Its integrated cost is
$$
 \le \sqrt{c_* E_P\!\int (f_O-h)^2
                 \mathbf1_{\{L_{j-1}\notin[1/2,2]\}}\,du}
       \le C_p\sqrt B\,t^{p/2}.
$$
The first inequality is Cauchy with probability Haar and the actual prefix law. The second uses $\int(f_O-h)^2\le4B$ and the actual event probability $O_p(t^p)$, since $L_{j-1}\le C_p|L_{j-1}-1|^p$ on the bad set. No arbitrary pinned posterior is discarded for free.

On the good part use the quadratic branch. Changing the prefix and proposal integrals to $Q$ gives the integrand
$$
 c_*\,\frac{L_{j-1} M_{j-1}}{M_j}
 \left(\frac{L_j-L_{j-1}}{L_{j-1}}
       -\frac{M_j-M_{j-1}}{M_{j-1}}\right)^2 .
$$
It is bounded by a constant times the two squared martingale increments. Their **whole** sum in expectation is $\le2\|L-1\|_2^2$ by orthogonality, with no factor for the number of links. The bad parts together cost $O_p(b^3\sqrt B\,t^{p/2})$. As $b\le R_0^{1-\epsilon}$, $t\le C R_0^{-\epsilon\alpha}$ and $\sqrt B=O(R_0^7)$, choosing $p$ so $\epsilon\alpha(p/2-2)>11$ absorbs this in $O(t^2)$. Sum over cubes to obtain (8).

## 6. Controls and decision

* **Slow hidden level.** Tensor in an independent symmetric binary stochastic transfer with nonconstant eigenvalue $r$ and $r^n\to1$. Now $1+S$ is multiplied by $1+r^n$. Its sign has ordinary antipodal correlation $2r^{n/2}/(1+r^n)\to1$, hence even the half-circle midpoint redraw freezes it. ST134 (1) forces $\liminf C_n\ge(1-1/\sqrt2)/6$ for a complete read. No assertion based on the coding links alone includes an omitted factor.
* **Massless comparison.** On the zero-spatial-mode-deleted free scalar at side $2n$, the lowest oscillator has $nE\to\pi$ since $2\cosh E=2+4\sin^2(\pi/(2n))$. Thus $Z\ge(1-e^{-nE})^{-1}$ and $\liminf C_n\ge(1-\sqrt{1-e^{-\pi}})/6>1/550$ by ST134. The half-circle conclusion in (1) needs small heat. A fixed positive physical mass instead allows small heat at sufficiently large fixed physical period as in ST134 §2.
* **Why one balanced test is insufficient.** Take $n^3$ independent symmetric binary factors with common $r^n=n^{-3}$. Then $Z\to e$, while the ordinary antipodal conditional expectation on centered row functions has norm $2r^{n/2}/(1+r^n)\to0$, by tensorizing the two-state transition. Even the best centered unit-variance single-function half-circle return vanishes. A bound on the sum in LC135 (6) still has to control multiplicity.

**Decision.** Varying the short stride cannot by itself remove the obstruction in GS135 §4. The example preserves the actual row group, smooth positive densities, local concentration for the triangular coordinates and the ultraviolet angular bounds. Its label coupling in (4) is nonlocal. To justify short-stride returns as a necessary test would require more, in particular the missing posterior estimate where previous cubes and the current links are adjacent. Equation (8) uses the actual interaction with separation. Retain the direct signed comparison LC135 (3) whenever the update test freezes. For the genuine isotropic four-dimensional Wilson transfer, the upper in LC135 (6) at its phase calibration and the volume-first physical conclusion on the dependencies of [DL133](delay133.md) remain open.

## Source and finite checks

Continued GS135 §4, ST134 §§1–2, CP110 §2, LC135 §§1–4 and [GA30](activation30.md). Default-branch code and open-PR searches for bridge resampling, midpoint girth, permutation walk and Wilson triangular antipodes found no additional input used here. The open PR returned for permutation walk concerned families and flavour. The search index does not certify absence.

Doron Puder, [*Expansion of Random Graphs: New Proofs, New Results*](https://www.ias.edu/sites/default/files/math/csdm/14-15/Puder_2015.pdf#page=8), §2, pp. 8–9, relates closed lifts to fixed points of permutation words. The uniform estimate before (2.3) has a growth condition involving the number of generators. Here that number grows extremely fast, so §2 above proves both estimates directly. Ferenc Bencs, Leslie Ann Goldberg, Matthew Jenssen, Mark Jerrum, Gabor Pete, Guus Regts and Yitong Yin, [*On the self-intersection time of non-backtracking random walks*](https://ir.cwi.nl/pub/36942/36942.pdf#page=7), Theorem 3 and Claim 7 with its proof on p. 7, separate tree behavior from later mixing for a fixed-degree high-girth family. Our comparison needs uniqueness among competing words, a growing degree, positivity and an ordinary circle. We use neither their numerical bounds nor a fixed-degree mixing theorem.

[Finite diagnostic](methods136.py) checks midpoint normalization, the finite parity comparison, the smooth feature expansion by angular quadrature, the changed conditional denominators, the exchanged tree with a missing-wrap control and the failure of a single balanced return to detect multiplicity. No asymptotic sampling claim, independent verification or interacting identification.
