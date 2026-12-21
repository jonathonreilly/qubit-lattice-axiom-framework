# FR138. Two finite alphabets suffice on the projected Wilson circle

21 December 2026 UTC. Working proof on [CG137 §§2,4](period137.md), [AC116 §§2–3](affine116.md), [CP110 §2](period110.md) and [NP137 §§1,3](project137.md). This replaces the continuous products, flags **and every exceptional value** of [RR137](records137.md) by one finite noisy symbol per coarse edge. Rare events are integrated in the proof. The error is in total variation averaged over the records. It need not be small at a prescribed exceptional record.

## 1. Statement and test

Use RR137 §1 exactly. The model is isotropic pure SU(2) Wilson in four dimensions with probability Haar and cost $\beta |1-U_p|^2/2$ per face in quaternion coordinates. Take $\beta(m)\to\infty$ polynomially bounded, $m$ steps per physical unit, $8\mid M$, $n$ even, $M/m\to A>0$, $n/m\to D<\infty$, $M\le n/32$. Each of the four spatial boxes with sides from $\{n,32n\}$ up to permutation has its own volume $V$ and its own Perron-normalized transfer $R$ including both spatial halves, temporal integrations and gauge projection. Mark rows $X,Y$ half a period apart. On each connecting arc average the eight spatial center flips at its midpoint before multiplying the two arcs. With $P_0$ the averaging projector,
$$
       F(dx\,dy)=J(x,y)^2 dx\,dy/Z_0,\quad
       J=P_0 R^{M/2},\qquad Z_0=\operatorname{Tr}P_0 R^M .
$$
The positive path integral includes the seam labels in its normalization. Fix $p>0$. Take
$$
 h=\left\lfloor c_*\min\{(\beta/\log(2\beta))^{1/8},m^{1/5}\}\right\rfloor,\qquad
 W=h\left\lceil K_* h\log(2\beta Vm)\right\rceil ,
$$
with small $c_*$ and large $K_*$ chosen below. At each marked row use the strip of vertex layers $[-W,W-1]$ relative to it. These are disjoint and avoid both seams eventually. Partition into the four-dimensional boxes and axial trees of [FB137 §2](band137.md), with time last, time intervals of $h$ vertices and spatial lengths in $[h,2h)$. There are no links exiting the strip in the observation.

On each straight product $U$ from a box root through the corner crossing to its neighboring root, including in time, independently report a symbol $j$ with the channel of §2. **Nothing else is reported.** Each of the two records uses $O(VW/h^4)$ symbols of $O(\log(2\beta))$ bits each. Let $G$ be their joint law, $T_X,T_Y$ the conditional laws of the respective original row given only its own record, $T=T_X\otimes T_Y$. Then, for all sufficiently large $m$,
$$
                 \boxed{\ \|F-GT\|_{\rm TV}\le m^{-p}.\ }             \tag{1}
$$
Here total variation is the supremum over events. Thus, writing $\mathcal A$ for square-root affinity and a superscript $\otimes$ for the product of the two own marginals,
$$
         Z_0^{-1/2}\ge\mathcal A(F,F^\otimes)
                  \ge\mathcal A(G,G^\otimes)-\sqrt{2m^{-p}} .       \tag{2}
$$
Indeed apply the norm-one kernel $J$ to the two marginal roots, then use $F^\otimes=G^\otimes T$, the second-norm distance of square roots bounded by $\sqrt{2\,{\rm TV}}$, and data processing. On these new **finite** records alone, either $\mathcal A(G,G^\otimes)\ge9/10$ or [RR137 (5)](records137.md)'s clipped signed sum at most $1/32$ on every box eventually would imply $Z_0-1<1/4$ by [GR137 §2](grid137.md). Both are open. This changes the test law and the type of error. It makes no assertion for a preselected prefix or for a fixed-resolution display.

## 2. Local read and defects

Here is a nonnegative tensor of conditional probabilities, positive off a Haar-null set. For $b=\lceil\beta\rceil$ take positive weights $w_j$ of sum one on $n_j\in S^3$ integrating every real polynomial of degree at most $b$ as probability Haar does. At most $O(b^3)$ nodes suffice. Reduce the exponent of the last coordinate to zero or one by the sphere equation. The moment vector of the remaining monomials is a barycenter of a compact set. In its convex hull eliminate affinely dependent points successively, giving at most dimension plus one points, also showing compactness of that hull. Use
$$
  \Pr(j\mid U)=w_j[(1+n_j\cdot U)/2]^b / d_b,\qquad
  d_b=\int [(1+n\cdot U)/2]^b\,dn\asymp b^{-3/2}.                   \tag{3}
$$
The denominator is independent of $U$ by exactness. Integrate the radial $\sin^2\theta$ density on $[0,b^{-1/2}]$ for the lower bound, and use $\cos^{2b}(\theta/2)\le e^{-c b\theta^2}$ for the upper. Thus the probability of an angular error over $t$ is at most $C b^{3/2}e^{-c b t^2}$ uniformly. In ball coordinates $U=n_j\sqrt{1-|\xi|^2}+\xi$, $\xi\perp n_j$, the negative log of (3) has Hessian between $b I/2$ and $C b I$ on a fixed small cap by differentiation. [CN138 (1)–(4)](critic138.md) gives another choice with alphabet of size $O((\beta/h)^{3/2})$. For that choice replace the corner error threshold $t$ below by $\sqrt h\,t$ only for the read, retaining the face threshold $t$. Use its (4) in (7) since the corner precision can then be $\beta/h$.

Fix a single strip record. Set its box trees to identity by vertex rotations fixing each root. Rotate incident exterior links too. The products in (3) are now single corner crossings, still **variables**. Tree values integrate as independent Haar since the record is unchanged by the nonroot rotations. Exterior data of interest are the opposite row and its record, which are untouched. The return from the framed central row to the original row uses a common independent tree channel. No equivariance of the node list under root rotations is needed.

Center internal links at identity and **every** crossing of a seam of adjacent boxes at its reported $n_j$. Put
$$
       t=K_0\sqrt{\log(2\beta)/\beta},\quad \delta=C_0 h^2 t .
$$
Mark cap failures beyond angular $\delta$. On every wholly internal-to-strip face whose links are in cap, use the affine dominating action $\Phi$ of [AC116 (3)](affine116.md) in the charts at these centers, with radius parameter $C_1(t+\delta^2)$. The tree links stay fixed. Mark a rejection independently given the field and symbols with probability $1-\exp[-\beta(\Phi-|1-U_p|^2/2)]$. Faces touching a cap failure need no coin. These marks are latent. Each cap failure forces either some actual face chord over $t$ within a bounded number of boxes or a corner read error over $t$. Indeed the axial and crossing fillings of CG137 §2 use $O(h^2)$ face chords and at most one corner error. Choose $C_0$ accordingly. An in-cap rejection requires a face chord over $t$ by the Taylor remainder bound. Fix $K_0$ as large as needed, then $c_*$ sufficiently small.

## 3. Simultaneous tail on the true law

For any subset $S$ of distinct faces of one orientation on the ordinary torus, with $D_p=|1-U_p|^2/2$,
$$
              E\exp[(\beta/2)\sum_{p\in S}D_p]
                     \le (C\beta^{6/(MV)})^{|S|}.                 \tag{4}
$$
To extend CP110 (2) weaken just those couplings to $\beta/2$. In each of the two in-plane directions first, write the numerator as $\operatorname{Tr}\prod_{i=1}^\ell A_i$ for that side length $\ell$. The crossing couplings may vary within each step. Each matrix is positive by the nonnegative tensor expansion, simultaneous gauge compression and the unchanged spatial halves of CP110 §2. Hölder bounds this by $\prod_i(\operatorname{Tr} A_i^\ell)^{1/\ell}$, replicating **each** slice separately. In each remaining direction use $A_i=D^{1/2} M_i D^{1/2}$ with $D$ the unchanged transfer and $M_i$ the slice multiplier. Cyclicity gives the corresponding identity. Iterate, dividing throughout by the unchanged partition. A fraction $|S|/(MV)$ of the leaf weight has the whole orientation weakened, the rest none. Use CP110's full partition ratio bound, which uses $3MV+1$ non-tree links and $3MV-3$ distinct closing faces on the rectangle. This proves (4).

Take $H=\lceil K_1 h^2\log(2\beta)\rceil$ and tile the strip with Cartesian cells of lengths $[H,2H)$ independently of the tree boxes. Take $K_*$ large enough to fit many such cells in time. Call a cell marked if it is within $10h$ in lattice distance of a cap failure or rejection in **either** of two independent fields drawn conditional on the **same** strip record. For any fixed $a>0$, by taking constants sufficiently large, for every collection $\mathcal S$ of distinct cells,
$$
              \Pr(\text{all cells in }\mathcal S\text{ marked})
                             \le \beta^{-a|\mathcal S|}.           \tag{5}
$$
This probability averages over the true record. To prove it, first retain a fixed positive fraction of cells with disjoint witness neighborhoods by bounded-degree greedy selection. There are at most $C H^4$ possible face or corner witnesses per cell, polynomial in $\beta$. For a prescribed assignment retain the largest class by copy and by witness type (six orientations or a corner). It is enough to bound this **one** class. The marginal of either copy after averaging is exactly the projected law with its channel. For faces the ordinary probability costs $(C\beta^{6/(MV)} e^{-\beta t^2/4})^{\#\text{witnesses}}$ by (4). For the projected strip use Cauchy with the half-law second moment at most eight in NP137 (3). The half can enclose the strip with both flips assigned outside it by marginalizing up to the seam cuts. For corner errors use (3) independently given the field. A union bound proves (5) with arbitrary power. No factorization of the two replicas after averaging is assumed. $K_1$ below is fixed before the final choice of $K_*$, and only its fixed prefactor enters this counting.

## 4. Fold after integrating the free coordinates

In the same pair of draws at one record, take the **union** of both lists of failed links and rejected face supports. Pin both copies there and on all strip links within lattice distance four of that union, measured on initial vertices in the maximum metric. Include the central spatial row as one terminal, both extreme spatial rows and the entire exterior as the other. Pin both terminals, including the seam labels, and contract each terminal to one vertex in the following connectivity test. Use every incident internal crossing needed for a face, with the strip ending at the extreme spatial rows. All exterior factors touch only the exterior terminal. Terminal pins are for the two-copy integration, never part of the record.

Take the components of this pin set under distance at most four, with the stated terminal identifications. On each keep the **unordered pair of whole component assignments**, including their failure and rejection labels. All factors involving pins only are invariant under exchange of a whole component between copies. The union rule, including which tests were made, is invariant too. In fact a face touching a cap failure and a face rejected in either copy have their entire supports in one component. Every face meeting a free variable was wholly capped and accepted in both copies. The pins it meets are in their common caps in both copies. If a face contains only pins, its support lies in one component. These facts prevent the unordered data from imposing a hidden orientation constraint on the free coordinates.

Given the assignments in order, integrate all free coordinates. The domain in each copy is the same product of caps. Every face meeting a free variable contributes exactly $\exp(-\beta\Phi)$, since its accepted factor includes the Wilson weight. Keep all symbol likelihoods on the free corners and the Haar Jacobians. Let $F_*(z)$ be the log of this single-copy integral, depending only on the capped pin coordinates $z$ incident to free faces. In defining this function on the **whole product** of those caps retain only the factors involving free variables. One must not interpolate through a failed core. With $\sigma$ the orientation choices of the components the remaining weight is proportional to
$$
                     \exp\{F_*(z^\sigma)+F_*(z^{-\sigma})\}.       \tag{6}
$$
This is a finite-orbit identity. Conditional on a fixed union and the two mark lists in order use product Haar on pinned values and integrate the free variables as above. Summing the resulting density over component swaps gives the disintegration on unordered pairs, since both the reference measures and the support rules are preserved. One can include fair auxiliary orientations at ties. The same reasoning uses product counting measure on discrete labels. The normalization of the one-record conditional law is common to all orientations.

For the negative log density on the free variables and each $z$ just allowed,
$$
              c\beta h^{-4} I\le U''\le C\beta I .                   \tag{7}
$$
Indeed, extend variations by zero on the pins. For the linearized face differentials at the centers set the moving corner velocities to zero first, applying CG137 (6). Restoring them by bounded incidence gives
$$
       \|v\|^2\le C h^4\left(\sum_p |P_p v|^2+
                                      \sum_{e\ {\rm corner}}|v_e|^2\right).
$$
Keep the original centers even for out-of-cap pins. The centers are flat on each individual box and each pair sharing one seam as required there. No common flattening of a coarse square is assumed. Faces containing only pins have zero differential on the extended variations. The affine estimate retains a fixed positive fraction of each square with error $C(t+\delta^2)\|v\|^2$ before multiplying by $\beta$. The corner term is supplied by (3), and the log Jacobian costs $O(1)$ per coordinate. The choices make $h^4(t+\delta^2)$ small. All nonlocal Hessian blocks vanish except between links in one face.

For distinct relevant pins $i,j$ at distance $r$, uniformly over all the other capped pins, the mixed log difference of $F_*$ for any two choices of each satisfies
$$
                         |\Delta_i\Delta_j F_*|
                         \le C\beta h^4 e^{-cr/h^2}.                 \tag{8}
$$
Interpolate the two coordinates along chart segments. The mixed derivative contains a direct local term bounded by $C\beta$ vanishing outside a common face, and the covariance of two boundary derivatives. Their free gradients have norm at most $C\beta$ each on bounded neighborhoods of the respective pins. Apply AC116 §3 with weights $\exp(\gamma\,{\rm dist}(\cdot,i))$, $\gamma=c'/h^2$. The distance is Lipschitz across each face, so the symmetrization error $C\beta(\cosh(C\gamma)-1)$ is absorbed by (7). The inverse bound $C h^4/\beta$ with this weight gives (8) upon integrating the two derivatives over the segments. Arbitrary cutouts are allowed because (7) is on the remaining product of balls. No size of a whole component enters (8).

## 5. A positive expansion and the path sum

Order just the relevant pins and anchor each at its chart origin. Telescope $F_*$ by inserting the pins one at a time. In the increment for $i$, telescope again by including the earlier pins in **increasing distance shells** about $i$. The initial increment includes earlier pins at distance zero. The term for integer radius $r\ge1$ uses only $i$ and the earlier pins through radius $r$. Its absolute value is at most $C\beta h^4(1+r)^4e^{-cr/h^2}$ by adding the shell one pin at a time in (8). Sum each term with its opposite-copy term in (6). The resulting local function $u$ is invariant under reversing all orientations meeting its support. This uses the same ordering, anchors and shells in both copies.

Keep all supports with $r\le H$ joined deterministically. For each longer term use exactly
$$
          e^u=e^{\min u}+(e^u-e^{\min u}),\quad
          \Pr(\text{active}\mid\sigma)=1-e^{\min u-u}
               \le \min\{1,C\beta h^4(1+r)^4e^{-cr/h^2}\}.          \tag{9}
$$
The minimum is over the orientation choices with the unordered data fixed. Conditional on these data and the orientations take independent selectors, joining the support only on the second term. The product expansion is nonnegative. Given the selected terms, if the terminals do not connect, reversing every component in the central cluster preserves every factor of the expanded weight. Short supports can be enlarged to whole balls for connectivity. This exchange replaces the first central row by the second, leaving the first exterior fixed. For **any** event of the central row jointly with the exterior, the difference between its indicator and the swapped indicator thus integrates to zero off connection, with absolute value at most one on connection. This controls total variation, including events that depend on the fixed record.

Here are details bounding connection, in particular when the expected total number of defects diverges. Use the $H$-cells of (5), in their maximum index metric with spatial wrap. Enlarge the deterministic terminal sets by a fixed number of cell layers. A short support is anchored on a pinned link, hence within a constant number of cells of a mark or a terminal. Every short join and every original local pin connection is covered by those enlarged terminals and balls of fixed cell radius about marked cells. Couple each long selector to a uniform random variable for **every potential** pin and radius, retaining the independent upper event from (9) even at unused pins. For every cell $Q$, including terminal cells, set $K_Q$ to the maximum of

* zero and its mark indicator,
* $\lceil r/H\rceil$ over upper events for $r>H$ anchored there.

The random part of connectivity is covered by the balls of radius $C K_Q$ about cells with $K_Q>0$. The cover is geometric only. Cluster reversal uses the actual expansion, without conditioning on the upper events. For distinct cells and integers $k_Q\ge1$ we have, with constants chosen sufficiently large,
$$
                \Pr(\forall Q,\ K_Q\ge k_Q)
                        \le \beta^{-a'\sum_Q k_Q} .                 \tag{10}
$$
Indeed sum the independent upper probabilities over $O(H^4)$ candidate anchors and radii $r>\max(1,k_Q-1)H$. The tail is bounded by $C\beta^{C'}(1+K_1)^{C'}\exp(-c'\max(1,k_Q-1)H/h^2)$, absorbing the polynomial in $r$ into the exponential. This gives an arbitrarily large power per $k_Q$ by fixing $K_1$ large. At threshold one split each case into a mark or an upper event. Apply (5) to the marked subset and independence of the dominating uniforms from the original two fields. The factor $2^{\#Q}$ is absorbed. This proves (10), for example with $a'=2$ eventually. All choices are fixed before taking limits.

A connecting path gives a chain of **distinct** active cells between the enlarged terminals, with $s=\sum k_Q\ge cW/H$ for their actual radii parameters. This follows by following overlapping balls, erasing loops and measuring time displacement, allowing adjacent cells as overlapping after a constant enlargement. There are at most $C VW$ choices of first center, $2^s$ compositions and at most $C(1+k_i+k_{i+1})^4\le C'^{k_i+k_{i+1}}$ choices of each next center. A large ball anchored on a terminal is charged as usual. Hence
$$
   \Pr(\text{connection})\le C VW\sum_{s\ge cW/H}
          (C''\beta^{-a'})^s\le C VW e^{-c'' W/h^2}\le m^{-p}/2 .  \tag{11}
$$
Increase $K_*$ last. In particular no scaling lower bound $\beta\gtrsim\log m$ was needed.

## 6. Consequences and limits

At fixed first record, the independently swapped joint law of the framed central row and first exterior, **before** selecting any connectivity event, is their conditional product. Return the central row via its independent Haar tree channel. Thus (11) bounds the average total variation from that conditional product. Keep only $(Y,B_Y)$ of the exterior and retain $B_X$. In the actual four-variable law this permits replacing $X$ by $T_X(\cdot\mid B_X)$ at cost $m^{-p}/2$. Apply the symmetric estimate to the original marginal of $(B_X,Y,B_Y)$ and then the common $T_X$ channel. This proves (1). The proof requires neither conditional independence of flags nor a uniform bound over the exponentially many records.

For $l$ independent pairs the replacement costs at most $l m^{-p}$ in total variation. Choose $p$ for any prescribed polynomial replication. Each orientation argument uses two fresh conditional histories at one record. Reusing a history would give no exchange identity. A brute force exact unconditional draw can use the Haar and seam rejection of CG137 §5 with expected cost at most $e^{12\beta MV}$ before reporting the symbols. Naively rejecting on a record costs the reciprocal of its probability in addition. This factor can be removed. In the joint tree frame of the two disjoint strips, first sample every reported corner independently from Haar tilted by its normalized symbol likelihood, using independent Haar on all other free links and uniform seam labels. For (3) the tilt factor is $[(1+n_j\cdot U)/2]^b/d_b$ since $w_j$ cancels. For CN138 obtain its normalized tilt by proposing a Haar link and keeping it when the independent label is $j$. Its mean cost is $O(\gamma^{3/2})$ by the uniform positive probability in a ball of radius $\gamma^{-1/2}$ about $n_j$ from CN138 §1. Accept with the original Wilson weight. This still takes at most $e^{12\beta MV}$ proposals in expectation, counting a draw from each such one-link law as a primitive. It gives no efficient sampler.

A neutral level of energy $o(1)$ in physical units forces $\liminf Z_0\ge2$ even when its overlap with any fixed mark tends to zero. The massless parity example of GR137 gives at least $e^{-4\pi M/n}>1/4$ in the excess on the small cube. Both fail the finite test by (2). The gapped two-state control of RR137 can pass for large fixed $A$ even with the whole strips, hence with any independent local coarsenings by data processing. Deleting a shared fair bit could make the observed pair independent but leaves at least $1/2$ total variation error on its two rows if both completions are fair. The control violates (1). No small conditional TV bound on typical rows is being interpreted as an operator bound on arbitrary rare states. It is the projected trace in (2) that detects every surviving level.

**Decision.** Attack the finite product law in (2), integrating all fields and using its own two marginals. At logarithmic running the number of symbols can still exceed the number of links in a row. There is no claim of a smaller entropy in every regime. On a successful test use GR137's enlargement and bulk pressure conclusion at fixed cutoff, space first, then the phase and fixed-time completion inputs named there for a physical rate $1/(8A)$ including arbitrary waits. The finite test itself, a nontrivial interacting identification and totality in the intended space remain open. [Exact diagnostics](finite138.py) exercise the channel, expansion and adverse controls.

## 7. Source and scope of the adaptation

Alberto Gandolfi, [Random-cluster correlation inequalities for Gibbs fields, pp. 10–12, (12)](https://arxiv.org/pdf/1804.04247#page=10), compares intersections by reversing clusters of a symmetric representation of a two-copy folding. Here the continuous link values have no useful literal overlaps. Integrating the free balls **before** forming the orientation weights gives rare supports, and the exchange tests arbitrary joint events. Sections 3–5 above supply the representation and bounds directly. Targeted searches of main and open pull requests for Wilson disagreement percolation and of main for gauge hyperbonds gave no matching bridge. A literature search for these Wilson estimates furnished no additional input used here.

Continued the [OpenAI source record](reading-openai.md). Direct locations in the original LaTeX, commit d8a83e95f2784780115951f4e26343f0de305676, and the steps tested here are as follows.

* [Euclidean prices, lines 87–141][e]. Grouping a tensor power by summand counts keeps a shared binomial index. An ordinary sum has a diameter times log-count overhead. Here the counts of ordered chains are retained in (11). Component exchange needs the common support of both orientations in (6).
* [Arithmetic tensor geometry, 2085–2118][a]. Repeated wires force each fixed-pair discrepancy down by paying every copy, and multiplying probe tensors lets a common placement test several bounds. In (3) the degree-$b$ power gives an actual common finite read with a normalization price $d_b^{-1}$ and a curvature gain of order $b$. This is a single noisy symbol. Independent repetitions of a weaker channel would require their own normalizers. No integral minor or modular divisibility estimate is available for the Wilson weights.
* [Adelic comparison, 14333–14397][d]. Random bins at a rate below conditional entropy use an equipartition deletion and the sum of squared remaining conditional masses to approach independence. Such extraction alone can delete the very signal being tested. In (1) the two completions must recover the **original joint law**. The fair-bit control rules out using extraction without that comparison. The iid word hypothesis is unavailable for the spatial edge list.
* [Simultaneous comparison, 818–855][s]. Two separate motions of a wire introduce spurious mixed configurations. That proof starts a joint midpoint induction. Here (6) is invariant for a whole component reversal only. Summing the two orientation terms before (9) removes even a pure one-component preference exactly. Activating the two terms separately could leave bonds that carry no net dependence.
* [Dedekind zeta application, 6052–6110][z]. A common characteristic-zero sector and parameter survive the local changes. A maximizing sensor is taken before lowering, a minimizing clause after, then a maximizing facet before. In the present calculation the marked region is chosen from the two *actual* histories before orientation changes. It must remain valid simultaneously on their entire swap orbit. Choosing the defects from only the first history would invalidate that step.

These are transfer tests, with no zeta or arithmetic theorem used as a premise. Separately [Levent Alpöge's outline, pp. 1,4, items 8–10,12,14–16](https://alpo.ge/remark.pdf) treats multiplicity through iterated theta lifts, a common Bessel period and the costs of further character averaging. In (6) the common conditional denominator survives precisely because the record is shared. There is no claim of an automorphic multiplicity gain. The distinct December source trail and its mirror limitations are in [the separate record](reading-alpoge.md). Same-family working arguments only.

[e]: https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/Euclidean-geometry-in-the-asymptotic-spectrum-of-tensors-November-24-2026/build/prices.tex#L87-L141
[a]: https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/Arithmetic-tensor-geometry-December-11-2026/build/main.tex#L2085-L2118
[d]: https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/Adelic-comparison-for-tensors-and-Hodge-filtrations-December-11-2026/build/main.tex#L14333-L14397
[s]: https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/Simultaneous-adelic-comparison-and-arithmetic-tensor-geometry-December-14-2026/build/main.tex#L818-L855
[z]: https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/The-extended-Riemann-hypothesis-for-Dedekind-zeta-functions-December-11-2026/build/main.tex#L6052-L6110

