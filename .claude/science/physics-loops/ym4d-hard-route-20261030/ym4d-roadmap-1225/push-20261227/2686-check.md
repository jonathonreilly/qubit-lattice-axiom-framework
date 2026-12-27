> **Expert prompt · Jürg Fröhlich (my reconstruction, not a quotation)**
>
> Start with an exact finite-volume comparison of the twisted and untwisted measures. Derive the obstruction before reading the proof. A simulation misses the uniform quantifiers, a line-by-line reread can inherit the author's assumptions, and a list of shared properties can hide the operation that distinguishes the theories. Fix the twist, test the smallest torus and every reflection plane, then state precisely which inference the examples defeat.

# What survives the centre-flux tests

**ARGUED — choice of question.** Keep the Clay target. A large cost of inserting magnetic flux, failure of a finite-volume sufficient test for a gap, and a gapless local spectrum are three different assertions. The useful question here is which data force which *particular* finite-volume inequality, with what quantifiers on the cutoff, action and size. Then ask separately what controls the neutral spectrum in the scaling limit. A counterexample to a proposed implication for SU(2) already matters for any proposed group-independent proof using that implication. It need not be a second continuum pure Yang–Mills theory. No purchase, account or owner intervention is needed for this review.

This is a solo review of the frozen file. Line numbers without a filename refer to `INPUT.md`. **PROVED** denotes a derivation here or a line check, with any inputs specified. **CHECKED** denotes what the source actually says, **CITED** an imported input with its location, **ARGUED** an assessment, and **GUESS** a proposal.

## Verdicts and spending decision

| Claim | Verdict | Boundary of the result |
|---|---|---|
| 15(a) | **HOLDS** | Wall reflections in all four directions, with the reflected cell decoration. |
| 15(b) | **HOLDS** | All ordinary links jointly with any one allowed box. |
| 15(c) | **HOLDS** | Twist the full local rule. The hidden partition function is averaged before taking its log. |
| 15(d) | **HOLDS** | Excess at least \(9D^2\), upper bound \(2\kappa D^2\) for one plane, and the claimed box bound. |
| 15(e) | **HOLDS conditionally** | Same Wilson separation geometry, loss at most \(4m\kappa\) in the log cross ratio. |
| 14 | **HOLDS** | Every integer coordinate plane. One fixed action works at all sufficiently large \(\beta\). |
| Corollary to 14 | **HOLDS** | One smooth penalty per bounded interval. The actual construction fails the stronger between-site reflection test. |
| 759, “Why a number is needed” | **HOLDS AFTER CORRECTION** | The coefficient 192 is right. The obstruction applies to implications from shared data alone. An inference of Wilson smallness or a general necessity of numerical constants would fail. |

**ARGUED.** Stop a route to confinement or a cold box if it works verbatim for either of the two examples on its whole claimed domain. Keep routes that genuinely use both fine-scale homogeneity and quantitative Wilson dynamics, or that go directly for the neutral spectrum. There is no smooth, homogeneous, fixed-action gapless counterexample here. One collateral correction strengthens 15 (708), and the last section gives a much smaller sufficient constant, \(\kappa=34\), with separate verification status.

## First passes and conventions

**CHECKED.** I isolated the statements (613–618, 650, 658–664) and the paragraph (759). In particular 614 actually says integer planes. The box is
\(p(r)=2\log Z(r,(2r)^3)-\log Z((2r)^4)\) (263–264) and
\(F_k=\log(Z[0]/Z[k])\) (157). The twists are in \(H^2(T^4;\mathbb Z_2)\) (503). I use normalized link Haar measure, \(S_W=\sum_p(1-\tfrac12\operatorname{tr}U_p)\), and a link box includes links with both endpoints in it. Additive volume constants cancel. A box on a torus can cross a coordinate seam.

**Order of review.** I started with the danger of an extensive entropy error in a twisted partition ratio, the sign of a transported frame, and positivity where a cell is cut. Before reading the corresponding estimates I worked out the following routes. I used the author's definitions of the frames and paths (622–626, 668–670, 676–686), saw the opening trace observation in 687, and used the stated conclusions, including the hints in the synopsis and log. The choice of these constructions is the author's. The derivations below also specify which details I obtained from the proof. I did not use the prior referee's conclusion or the author's finite runs as checks.

- Sum over **all closed** face backgrounds first. This restores reflections for a probability estimate. Look for a cocycle cohomologous to the background supported by the violations. My local version uses forward cubes at just the four corners of a plaquette. This avoids a volume error divided by \(Z[0]\).
- For 15 use an equivariant divergence primitive obtained by averaging rotations of the sphere. After integrating the special links, erase *all* connected components of negative plaquettes which carry a nonzero class. A bound on typical couplings under the original product law needs justification after reweighting.
- Obtain the box inequality from **temporal** twists on the doubled box and a sum of squared sector traces. For any mixed twist of Wilson's theory erase its temporal components successively, changing time direction. No assumption about confinement enters.

**PROVED — the twist convention.** Write \(B_p=\pm1\), with cube products \(+1\). Use \(B_pU_p\) for Wilson and evaluate a local action in a contractible patch after multiplying its links by signs with coboundary \(B\) there. On a rectangular patch such signs exist by filling the coordinate squares successively, and two choices differ by vertex signs (path independence). The gauge-invariant local terms therefore agree. Replacing \(B\) by \(B\,d\epsilon\) is a Haar-preserving link change of variables. For non-elementary loops the patch, or equivalently the spanning surface, matters. Twisting the Wilson factor alone would give a different problem.

Here and below the six products on coordinate two-tori classify \(B\). One direct check is to move a square through a third direction using the cube equation, so the products are independent of the two transverse coordinates. A stack with the two in-plane coordinates fixed realizes one negative product. For completeness, with all products positive, cut the last circle open, gauge the bottom slice to \(+1\) by induction, and propagate the tangential link signs using the mixed squares and normal links set to \(+1\). The cube condition propagates flatness of each slice. The mismatch of link signs at the seam is a flat one-cochain with trivial periods by the mixed products. It is a vertex gradient, absorbed in the last normal links. This proves exactness, starting with one dimension. A negative product forces at least \(n^2\) negative faces on an \(n^4\) torus. Connect faces sharing a 3-cube. Each component of a closed negative set is closed separately, since all its faces in any one 3-cube are in the same component. At least one component of a nontrivial background is itself nontrivial.


## Theorem 15 — HOLDS, including (e) with its stated dependency

**PROVED (658–705).** Use the even coarse periods \(D_\mu\ge4\) of 658 throughout. The identity of laws is for one box *jointly with* the entire ordinary field. The smoothness is at each fixed cutoff. There is no bound here on derivatives uniform in the cutoff.

### Transport and exact conditioning

The question in 668–674 is joint smoothness at zero staple, not just an inverse distribution function for positive staple. Here is my direct verification. Identify the links with the unit sphere of quaternions. At a selected link the conditional density is
\(f_A(u)=\exp(\beta\langle A,u\rangle)/Z_A\)
relative to uniform measure, with the six staples carrying the background signs when present. Put \(f_{t,A}=1+t(f_A-1)\). For each \(g\in SO(4)\) choose a measurable skew logarithm \(L_g\) of bounded norm (principal angles off the null set with eigenvalue \(-1\), which can be omitted). Define
\[
 V_A(u)=\int dg\int_0^1 f_A(e^{sL_g}u)L_g u\,ds .
\]
The rotation vector field has zero divergence, so \(\mathrm{div}\,V_A=\int(f_A(gu)-f_A(u))\,dg=1-f_A(u)\). Differentiation in \(A,u\) is legitimate to all orders on compact parameter sets. Average the field equivariantly over simultaneous orthogonal changes of \(A,u\) if necessary, using \(Q^{-1}V_{QA}(Qu)\). The divergence is unchanged. At \(A=0\) the averaged field is zero by isotropy.

The flow of \(V_A/f_{t,A}\) exists smoothly for the full time interval by compactness and positivity. The continuity equation, or differentiating the pulled-back density, gives Haar at the start and \(f_A\) at the end. By the stabilizer of \(A,u\) the field is meridional with the poles fixed. Uniqueness of trajectories preserves order. Thus its inverse is exactly the increasing transport of 670, including at both poles. This also proves the covariance for left and right multiplication, simultaneous sign and **inversion** (quaternion conjugation is orthogonal). The Poisson-equation version in 672 works too, with the indicated minus sign. For a general link-sign change \(\epsilon\) one must transform \(B\) to \(B\,d\epsilon\) as well. Each staple then acquires the sign of the central link. At fixed background this rule applies to flat flips.

**Geometry check (510, 676–680).** In each direction, translation by \(2K\) and the reflection about \(K/2\) take cell 0 once to every even and odd cell respectively, without a stabilizer because the period in cells is even. Thus the decoration is consistent. Write \(s=K/2-4\ge7\). Axial links on different axes cannot meet at a corner, and the two opposite ones on one axis have disjoint axial intervals. A corner link has first two coordinates at least \(s-1\) in absolute value, third \(s\), fourth \(s\) or \(s-4\) in absolute value. It cannot share a square with an axial link. On the same side the two parallel corner links are four apart, and the reflected pair is separated from them already in coordinate 3. Across cells the selected endpoints are at least eight apart in a separating direction. All their staples stay inside. The straight half paths use just their designated axial links. On the paths to the little squares only the first step is axial and starts at 0. The long segment along axis 1 has the other coordinates 1, and the final segment along axis 4 has first two coordinates \(s,s\). Neither hits an extra special link. Only the third edge of the intended little square is selected. These checks include \(K=22\).

Conditional on all ordinary links, the selected links are independent because no fine plaquette uses two. Their transported versions are therefore independent Haar. Each \(h_L\) uses two distinct ones, with extreme axial coordinates 2 and \(K-2\) relative to its start. Each \(\omega_{X,i}\) uses two with extreme third coordinates \(-s,s\) relative to its centre, up to reflection. The spans are \(K-4\) and \(K-8\), and wrapping cannot shorten them on the stated tori. The pairs partition the twelve per cell counting half edges. On additionally fixing a box of side \(\le K-9\), at least one independent Haar multiplier per product remains. No other product uses it. This proves (1) at 680 under Wilson's law, also with fixed background signs.

**PROVED (b), (c) and regularity.** Two non-collinear traceless parts give an equivariant oriented frame. A smooth nondecreasing cutoff with the plateaux in 682 suffices. Choose any lift off the good set, say the identity there. At good vertices changing a lift flips two signs in a face product. Gauge transformations therefore cancel, smooth local lifts suffice, and at a degenerate vertex the face term vanishes on a neighbourhood. Thus 684 gives a smooth strictly positive product with one factor in \([e^{-\kappa},e^\kappa]\) per plaquette supported on its four cells. Conditional on the loops, the link variables \(u_L\) are still independent Haar. So the conditional expectation of the **entire** extra density given the ordinary field and the one box is a constant, which cancels on normalization. This proves the full joint claim, stronger than equality of separate marginals.

To check the abbreviated twist step 692 (compare 527–528), transport with the periodic **signed** staples first. In a local trivialization with signs \(s_b\), \(ds=B\), a transformed fine link picks up \(s_b\). The out-and-back stem cancels and each little loop picks up its own fine plaquette sign. Include the product of the two little signs in each periodic \(\omega_{X,i}\) *before* making its frame. It still has Haar law. Each straight \(h_L\) picks up the product of the signs along its coarse edge. In a face these products give exactly \(\phi_P=\prod_{p\subset P}B_p\) on the tiled square. The coarse cube equation and six periods follow by tiling. This accounts even for a twist representative meeting a frame loop. Consequently
\[
 Z'[k]=Z_W[k]\,\mathbb E Z_J[\phi],\qquad
 Z_J[\phi]=2^{-\#L}\sum_{\epsilon}\exp\!\left(\sum_P J_P\phi_P(d\epsilon)_P\right),
 \qquad J_P=\kappa\prod_{X\in P}\chi_X\prod_{L\in P}|q_L|.
\]
Here \(q_L=\tfrac12\operatorname{tr}u_L\). Its sign is fair independently of the modulus by Haar symmetry. The base variables \(\chi_X,|q_L|\) are independent, the \(J_P\) generally **are not**. Their law uses neither \(\beta\) nor \(K\). In the notation \(\pi k\) a minus sign represents a phase \(\pi\).

**Correction outside the theorem (708).** At a flat field \(A=6U\) on every selected link, the increasing transport fixes the pole, both little holonomies are 1 and all \(\chi_X=0\). By continuity and the cutoff plateau, \(\rho_\beta=1\) even in an open neighbourhood of the flat set at fixed finite volume and parameters. “Near flat fields … not equal to 1” is false if intended to deny that neighbourhood. This says nothing about how big it is in fluctuation units.

### Wall positivity and the size of the twist

**PROVED (a).** In 687–691 orient the two crossing edges from the same side, which is allowed by \(\operatorname{tr}u^{-1}=\operatorname{tr}u\). The two normalized traces are Hilbert–Schmidt inner products of the half transports \(g_X^{-1}h_{(X,a)}\) with their reflected versions, each divided by 2. The remaining factors split into a real function \(\chi_1\chi_4 q_{14}\) and its reflection. This gives exactly the 16 terms and \(1/4\) in 689. All staples used in a half factor stay on that side. The exponential series gives nonnegative coefficients of products of functions and their conjugate reflections, absolutely summable since each factor is bounded. The other coarse plaquettes occur in reflected pairs. Wilson plaquettes lie on one side or in the fixed planes. Conditional integration over the halves at fixed wall links thus gives a sum of squared moduli times a positive wall weight. This proves positivity for bounded functions including wall variables, and the reflected decoration proves the required invariance. Both opposite walls on the torus are of the designated type.

**PROVED (d), first the ratio (697–704).** For each \(J\), the map \(\epsilon\mapsto f=\phi\,d\epsilon\) has the same fibre size in every class. Erase all nonexact components as above. The remaining \(f'\) is exact and \((f',S)\) recovers \(f\), where \(S\) is the erased set. The weight ratio is \(\exp(-2\sum_{S}J_P)\). Summing first over possible \(f'\) gives 699 with disjoint families of components. Each erased component has size at least \(D^2\), also for the \(D\times(2D)^3\) box.

For the annealed ratio one must tilt by \(Z_J[1]\) (here \(1\) means no negative signs). Expanding each exponential in powers of \(J_P\) and averaging signs leaves precisely nonnegative coefficients, hence monotonicity. An increasing and a decreasing function of independent coordinates have nonpositive covariance. For one coordinate average the product of their differences on two copies, then condition and induct. This proves the direction in 702 without invoking a correlation inequality for the dependent plaquette couplings.

Greedy deletion of faces meeting a chosen face at a vertex loses at most \(4\cdot24=96\) faces per choice. On the retained faces the exponential factors are independent. Haar on \(S^3\) gives the density \(4\sqrt{1-x^2}/\pi\) of \(|q|\) on \((0,1)\). Collinearity of the two loop vectors has probability zero. For any sufficiently small \(\varepsilon>0\) choose \(\delta>0,r_0>0\) so that \(\Pr(|q|<\delta),\Pr(\chi<1)\le\varepsilon\). A union bound gives
\[
 \mathbb E e^{-2\sum_S J_P}\le
 (\exp(-2\kappa\delta^4)+8\varepsilon)^{|S|/96}=\eta^{|S|/96}.
\]
All choices can be absolute.

Here and later a connected set of \(a\) vertices containing a specified root in a graph of degree \(\Delta\) has at most \((e\Delta)^{a-1}\) possibilities. Indeed order the neighbour slots, take a deterministic discovery tree, and embed it in the ordered \(\Delta\)-slot tree. For \(a>1\) the number of such rooted subtrees is \(\binom{\Delta a}{a-1}/a\) (expand \(T=z(1+T)^\Delta\), or cyclically rotate the slot counts with total \(a-1\) to the unique valid tree order). The bound follows from \((a/(a-1))^{a-1}\le a\). Alternatively a depth-first walk gives \(\Delta^{2(a-1)}\), sufficient on increasing \(\kappa\). There are at most 20 neighbours through 3-cubes. Choose \(\varepsilon\) then \(\kappa\) so \(20e\,\eta^{1/96}\le e^{-10}\). Overcounting disjoint unordered families by the exponential series gives
\[
 Z_h[\phi]/Z_h[1]\le e^X-1,\qquad X\le 48D^4 e^{-10D^2}/(1-e^{-10}).
\]
For \(D\ge4\), \(192D^4\le e^{D^2}\) (check 4 using \(e>21/8\), then the ratio increases). Hence \(X\le e^{-9D^2}/2\) and \(e^X-1\le2X\). For one twist a stack of \(D^2\) faces on the cube changes every integrand by a factor at least \(e^{-2\kappa D^2}\). Taking logs proves both bounds on **excess** cost. The sector argument below supplies the assertion on \(p'\).

**PROVED (e), conditionally (705, 295–298).** Write the extra weight as \(H_L H_R H_M\) according to what can be read on either side. The middle product lies in \([e^{-m\kappa},e^{m\kappa}]\). In the cross ratio of four event probabilities the two numerator and two denominator factors cost at most \(e^{4m\kappa}\). Absorb \(H_L,H_R\) into nonnegative side tests. The Wilson event inequality extends to such tests by integrating four layer-cake indicators. Normalizations cancel. At fixed physical box size and \(K_Na_N\to\ell>0\) even the total count is bounded, so the loss is uniform. Exact box matching at a fixed physical side follows eventually for sides **strictly below** \(\ell\), with the stated lattice allowance.

**CITED for scope only.** `record/ym4d-opus56-free/snapshots/unwind-20261224.md:725–731` states S3 for the pinned Wilson time kernel. In a slab this gives the side inequality by integrating the positive kernel against left and right weights, using Wilson factorization at the slices. On a periodic time circle include the other separating interval too, adding its log bound. Both gaps must be controlled. For a more general separating geometry use the corresponding Wilson input. This does not upgrade S3 to a theorem on arbitrary exteriors by itself, nor give a bound on every auxiliary index of a new transfer operator. I have not rechecked S3 or the release. Neither enters (a)–(d).


## Theorem 14 — HOLDS for the planes specified in 614

**PROVED (613–648).** These are every coordinate plane **through sites**, \(x_\mu=s\in\mathbb Z\). The action is independent of volume and coupling, with a fixed \(J>0\). There is no need for a lower bound on \(J\) independent of the onset \(\beta_0(J)\).

### Frame, signs and entropy

**Exact frame check (622–626).** With \(a<b<c\) use the three cross products in cyclic order. Squared cosines between successive ones, before reordering, are as follows.

| triple | first and second | second and third | third and first |
|---|---:|---:|---:|
| 123 | 9/10 | 1/6 | 1/15 |
| 124 | 49/130 | 25/1807 | 128/695 |
| 134 | 49/174 | 3481/4031 | 242/417 |
| 234 | 9/29 | 25/377 | 9/13 |

**PROVED.** All twelve entries are nonzero and mutually distinct. In particular \(25/377<1/15\). The determinant of the cross-product triple is the square of the original determinant, respectively \(36,729,25,144\) before any global sign choice. See the kernel decisions and independent Gram calculation below. Use the signs of the *leading commutators* in 642. In the \(+i\,w\cdot\sigma\) convention of 682 and with the exponential in 642 these directions are **minus** the indicated cross products, since \([ -iA\cdot\sigma/2,-iB\cdot\sigma/2]=-i(A\times B)\cdot\sigma/2\). The sign proviso in 623 matters. Squared cosines alone would not fix handedness.

The permutation part of \(\Gamma\) acts faithfully on the three absolute cosines (odd permutations reverse the ordered pairs). The edge signs \(s_i s_j\) have product 1, giving four possibilities. If a signed permutation brings a reference into the rotation orbit of another, the table forces the same triple and trivial permutation. The unsquared cosines then force all pair signs equal and hence all positive. A rotation fixing the triple is the identity. This proves the orbit assertion with \(6\cdot4=24\) copies per triple. Each is an embedded compact rotation orbit, since the independent vectors recover the rotation by an invertible matrix. A sufficiently small common tube has unique smooth nearest projection (locally use normal coordinates with invertible differential at zero, then compactness and separation). The action of rotations and signed permutations is isometric, proving the two transformation rules. Undefined directions, including central plaquettes, fail the frame test.

All 3-faces and all corners enter. Axis permutations and reflections relabel the tests, gauge transformations rotate the frames at their respective vertices, and flat flips preserve the plaquettes and the adjoint links. Thus the indicator is local, invariant and measurable. Putting \(B_pU_p\) in the traces and frame definitions implements the twist, leaving adjoint links unchanged. For a site reflection no unit hypercube crosses a fixed plane in its interior. The action splits into reflected halves with only wall links shared. Conditioning on these gives a squared modulus, even at discontinuities. This proves 627 directly, without Theorem 13. A reflection between sites would split a hypercube.

**PROVED — original sign step (628–633).** At a vertex label a 3-cube by the three specified signs of its axes and one missing sign. These are edges of the sign 4-cube. Sharing a hypercube means sharing a sign vertex. Two such edges have endpoints at Hamming distance at most three by matching the free coordinates, so their distance in the edge graph is at most four. At a site in \(X\) lift one frame arbitrarily and the others within \(4\theta_0\) of it, in the bi-invariant distance \(d=2\arccos(\operatorname{tr}/2)\) on \(SU(2)\). This distance descends after minimizing over the two signs to the rotation angle. The lifts are pairwise within \(8\theta_0\). If the two signs read on a link differed, the distance \(2\pi\) from 1 to \(-1\) would be at most \((8+8+1+1)\theta_0<2\pi\). Multiplying around one face within a common 3-cube leaves error \(\le4\theta_0<\pi\). The positive signed trace picks exactly that sign. Outside the enlarged bad set all vertices needed are in \(X\).

Every negative residual face then has its four incident hypercubes in the same enlarged component. All residual negatives in one 3-cube belong to a single component, proving separate closure. A nonexact component has a face over every transverse coordinate, and one can choose its incident hypercube based at those two transverse coordinates, giving distinct hypercubes. The enlarged component count costs at most \(3^4=81\) per actual violation, also on side 4. This verifies the geometry and multiplicity in 632–633.

**PROVED — normalization (642–643).** Set \(\delta=\beta^{-1/4}\) and use the constant links of 642. The group commutator expansion above gives a traceless vector of order \(\delta^2\) bounded below by \(c\delta^2\), with relative error \(O(\delta)\), for every signed axis pair. The change of a four-link product under the four perturbations is at most \(4c_0\delta^2\) by unitarity in operator norm. All directions are therefore within \(O(\delta+c_0)\) of the indicated signed references. The frame at each corner tends uniformly to the identity as these two parameters decrease, and so do the adjoint links. Choose \(c_0>0\) small and then \(\beta\) large. Even the **strict** tests in 651 hold. Each Wilson cost is \(O(\delta^4)\), since the scalar part is the positive square root of one minus the squared vector length. Each of the \(4V\) link balls has Haar volume at least \(c'\delta^6\) by the three-dimensional volume element, \(V\) the number of sites. Thus
\[
 Z'[0]\ \ge\ (c\beta^{-6})^V .
\]
This entropy cost, independent of the smoothing below, is essential. One configuration of low action would not suffice.

### Two checks of the volume-uniform estimate

**PROVED — the chessboard step used here.** For nonnegative hypercube functions use their reflected copies, with the parity of each coordinate determining orientation. Let the cost of a type be the \(V\)-th root of the expectation with that type disseminated everywhere. Then the expectation of a pattern is bounded by the product of its costs. Here is a proof for all even periods. Add a positive constant to the finitely many types if needed and divide by their costs. Take a pattern with maximal normalized expectation. Cauchy–Schwarz across any pair of opposite walls bounds its square by the two reflected pattern expectations multiplied together. Both must be maximal. One can spread any chosen label to a whole coordinate line of blocks by repeatedly copying a constant run across its end, doubling it until a half-period is filled and then copying that half. Apply this successively to a rectangle of copies in each direction. Copying never shortens its extent along the previous axes. This gives a constant maximizer of value one. Take the added constant to zero. Boundary variables need not be independent across reflections. It suffices that the reflection form be positive, as just proved. This also works with closed sign backgrounds summed with counting measure, since cube constraints split or lie on the walls.

**PROVED — line check of 634–644.** For each possible \((W,k'',Y)\) there is a fixed link change, independent of the field on this event. The violation tests with transformed twist are preserved. Dropping the remaining restrictions gives the upper bound 636. Each face occurs in four hypercubes, so the disseminated denominator factors exactly cancel the untwisted action. The reflected numerator actions are nonnegative even if one does not glue their twists. Requiring a violation in every copy costs \(e^{-\beta JV}\). There are at most 24 local sign bits per hypercube of \(W\), plus the membership bit of \(Y\). This proves 640, with the factor \(Z'[0]^{-|W|/V}\), not a loss proportional to all the volume. The degree for common-site adjacency is at most 80. Using the connected-set count above, \(80e\,q\le e^{-\beta J/100}\) eventually because \(1/81>1/100\) and the remaining cost per hypercube is at most polynomial in \(\beta\). Summing nonempty families gives 644, including \(32n^4\) since \(V\le16n^4\) and the geometric denominator is at least \(1/2\). Enlarging the threshold absorbs the prefactor and the exponential-series loss uniformly for \(n\ge4\), as \(64n^4\le e^{n^2}\). This checks the published route without assuming dilute defects under a fixed twist.

**PROVED — separate derivation of the same estimate.** Here is the alternative I used to test the entropy issue. It bypasses the selection of \(W,k''\). Put the joint weight on \(U\) and **all** closed \(B\). Equal numbers of representatives give class probabilities proportional to \(Z'[k]\). Let \(H_x\) be the forward hypercube at \(x\). Pick a lift \(L_x\) of the frame of its forward 123 face at \(x\) if good and an arbitrary lift otherwise. On each edge choose \(t_{xy}\) to put \(L_x^{-1}U_{xy}L_y\) in the positive-trace hemisphere, with a fixed tie rule.

For a forward square at \(x\) assume just the four \(H_v\) at its vertices are good. Choose a 3-face of \(H_x\) containing the square. At each vertex \(v\), go from \(H_v\) to \(H_x\) in at most two coordinate changes through these four cubes, crossing common 3-faces at \(v\). Thus the chosen face lift at \(v\) can be put within \(3\theta_0\) of \(L_v\) (at most two intermediate faces). In those four lifts the edge error is at most \(\theta_0\) after a sign, so in the \(L_v\) lifts it is at most \(7\theta_0<\pi\). This is precisely the hemisphere sign. Multiplying in the common face lifts shows \(B_p=(dt)_p\). Hence every negative face of \(B\,dt\) charges a bad \(H_v\) at one of its corners.

Write \(b\) for an upper bound on the chessboard cost of a bad hypercube in this joint measure. For the indicator action,
\(b\le 2^6 c^{-1}\beta^6 e^{-\beta J}\)
by counting all backgrounds crudely and keeping just \(B=1\) in the normalization. For any connected set of \(a\) negative faces assign one of four corners per face. There are at least \(a/24\) distinct bad hypercubes. Thus
\[
 \Pr([B]\ne0)\le 6V\sum_{a\ge n^2}(20^2\,4\,b^{1/24})^a .
\]
For sufficiently large \(\beta_0(J)\) the base is at most \(e^{-\beta J/100}\). On cubes and the required time boxes \(V\le8n^4\), so the probability is at most \(96n^4e^{-\beta Jn^2/100}\). With \(\beta J\ge200\), dividing by the probability of the trivial class loses at most 2 and the resulting ratio is at most \(e^{-\beta Jn^2/200}\). This proves the required uniform claim independently of the original contour bookkeeping.

## Corollary to 14 — HOLDS with the stated order of quantifiers

**PROVED (650–654).** “All properties” means the structural properties with a \([0,1]\)-valued penalty replacing the count, and the estimates on the given interval. A smooth integer count on a connected link space would be constant. The order is
\[
 \forall J>0\ \exists\beta_0(J)\ \forall\beta_1>\beta_0\
 \exists f_\eta\ \forall\beta\in[\beta_0,\beta_1]\ \forall n\in 2\mathbb N,\ n\ge4 .
\]
On the open set excluding central plaquettes the tight good and loose bad sets in 651 are relatively closed, disjoint and invariant. The strict angle inequality for the loose good set is intentional. A smooth partition of unity for the two open complements gives the separating function. Average over the compact vertex gauge group and finite cube symmetries. Flat flips on a cube are vertex signs. Choose \(0\le\varphi\le1\) in 652. The product vanishes on a neighbourhood of the excluded set, so extension by zero is smooth despite the norm at zero. A twisted cube uses a local primitive of \(B\), which preserves each vector length. Site positivity remains valid. Use the new definition of bad in 653, including any very small plaquette. Every other hypercube passes the sign proof, and the normalization above still applies.

In 653–654 split the indicator **before** applying chessboard, or use its triangle inequality obtained by expanding the disseminated product. The first type costs the earlier violation bound. For one specified small face, reflecting a fixed lower or upper coordinate in each of its two transverse axes picks one parity each, hence \(V/4\) distinct plaquettes in complete parallel two-tori. In each such torus omit one face. The others are independent Haar under product link measure. Root a dual spanning tree at the omitted face and integrate the remaining face tests in increasing tree distance, using the shared link to the already removed parent. Each such link now enters only the one remaining test. This works also for noncommuting matrices. Different parallel tori use disjoint links. At least \(15/16\) of the faces remain since both sides are at least 4. The two small caps on \(S^3\) have measure \(\le C\eta^3\). This gives precisely the exponent \(15V/64\) for the Haar estimate. Dropping nonnegative actions in the disseminated integral is legitimate.

Choose \(24(C\eta^3)^{15/64}\le e^{-\beta_1J}\). Summing over the 24 choices increases the old cost by at most a factor two. This works in either proof (in the joint proof retain the same \(2^6\) per site). Increase \(\beta_0(J)\) once to absorb it. The corollary gives no single such smooth penalty along an unbounded sequence tending to infinity. The expectation in 656 about fixed \(\eta\) was not needed.


## The box conclusion for both theorems and the corollary — HOLDS

**PROVED.** The author's sector weights use the *short-time rectangular torus* \(n\times(2n)^3\). A cube estimate at the wrong time extent should not just be substituted. The estimates above included this rectangle. Here is a way to avoid the complex feature indices of 544–546 and 704.

For 14 put all hypercubes between adjacent time slices into a one-step kernel \(T(X,Y)\), with the Wilson share used in 634, and integrate their temporal links. It is bounded and real symmetric by time reflection. For Wilson alone use the same prescription. For 15 use partition factorization on **both** boxes, so \(p'=p_W+p_h\). The hidden theory before sign separation has slice variables \((\chi_x,q_{xi})\) with product distribution, \(i\) spatial. Split spatial weights by square roots over the two ends. Its remaining kernel is
\[
 \int \prod_x d\lambda(r_x)\,
 \exp\!\left(\kappa\sum_{x,i}
 \chi_x\chi_{x+i}\chi'_x\chi'_{x+i}q_{xi}q'_{xi}r_x r_{x+i}\right),
\]
where \(r_x\) is the temporal half-trace with the same symmetric law \(\lambda\) as a spatial \(q\). This too is bounded and real symmetric. In particular averaging the couplings has not destroyed the slice construction. This is an alternative to the slab formula in 545, where complex boundary features must be conjugated on the reflected side, and wall actions split between neighbours.

In each case the operator is Hilbert–Schmidt. Use \(A=T^m\) with \(m=n\) or \(D\), respectively. This is positive trace class since \(m\) is even. Cyclic integration gives \(Z=\operatorname{Tr}A\), \(Z_{\rm double}=\operatorname{Tr} A^2\). The three commuting involutions \(C_i\) flip spatial links through one cut each (flip \(q\) in the hidden theory). Simultaneous flips at both ends are changes by flat signs, so commute with \(T\). A flip at the time seam alone inserts exactly the temporal twist, by the local prescription or the displayed kernel. Thus the eight sector probabilities are
\[
 w_e=2^{-3}\sum_{u\in\mathbb Z_2^3}(-1)^{u\cdot e}
 R_u,\qquad R_u=\operatorname{Tr}(A C^u)/\operatorname{Tr} A .
\]
The nonnegative eigenvalues normalized by their sum give probabilities grouped into the \(w_e\). Therefore
\[
 e^{-p}\le\sum_e w_e^2=(1+\sum_{u\ne0}R_u^2)/8 .
\]
In 14 and the corollary enlarge \(\beta_0(J)\) so each nontrivial ratio is below \(10^{-4}\) even at \(n=4\). For 15 the hidden bound alone does this at \(D=4\), and \(p_W\ge0\). Hence \(p'\ge\log8-\log(1+7\cdot10^{-8})\ge\log8-10^{-6}\). A one-plane electric odd sector has weight \((1-R_u)/2\) for that flip. These estimates exclude a cold box in the claimed ranges.

My first version uses only twists on the doubled cube. With \(\Pi_e\) the sector projections put \(v_e=\operatorname{Tr}(\Pi_e A^2)/\operatorname{Tr} A^2\). Then
\[
 e^{p/2}=\frac{\operatorname{Tr}A}{\sqrt{\operatorname{Tr}A^2}}\ \ge\ \sum_e\sqrt{v_e}
\]
by summing the trace versus Hilbert–Schmidt norm in each sector. The doubled twist ratios are below \(10^{-8}\) for the same choices with \(\beta J\ge200\), since even the smallest doubled side is 8. Thus \(v_e\ge(1-7\cdot10^{-8})/8\), which also suffices. This test checks the time-length convention independently.

For clarity, Wilson \(F_k\ge0\) also for mixed twists follows by writing the remaining spatial background time-independently and inserting the temporal components as flips. The same even power is positive for that spatial background, so the trace with a unitary has modulus at most the unflipped trace. Remove those components, change time axis, and repeat. The proof for \(F'_k-F_k\) did not require this comparison.


## “Why a number is needed” — HOLDS AFTER CORRECTION

**PROVED — what the calculation gives (759).** Suppose the *unnormalized* change on each of the two tori defining \(p\) is a product with \(e^{-\kappa}\le h_P\le e^\kappa\) per coarse plaquette. With \(R=r/\ell\) cells in the short direction, the counts are \(6R(2R)^3=48R^4\) and \(6(2R)^4=96R^4\). Each log partition changes by at most the corresponding count times \(\kappa\). Consequently
\[
 |p'(r)-p_W(r)|\le192\kappa R^4 .
\]
Use the actual cell count \(R=n/K\) at finite cutoff, admissible even periods, and the limiting expression only when commensurate. With a cold threshold \(p_*\) and margin \(p_*-p_W(r)=b>0\), \(\kappa<b/(192R^4)\) suffices **at that box**. For a twist, if the same comparison holds also in the twisted sector, \(|F'_k-F_k|\le12\kappa D^4\) on a cube. A small fixed positive \(\kappa\) in that last bound does not imply \(F'_k\to0\). For 6 the circle heat weight has a positive minimum and finite maximum at fixed coupling (use its periodized Gaussian), so a finite \(\kappa\) exists. For 15 it is explicit in the construction.

**First failure of inference.** At “For small \(\kappa\) they behave like Wilson's theory” restrict “behave” to this additive, fixed-box stability statement. At “So an argument … cannot decide” specify the information available and the direction of the implication. A bound without a small value still contains information, for instance uniform boundedness of the change at fixed \(R\). The factor count does not produce a Wilson box with a margin. It does not prove the existence of two different continuum limits matching all the data of pure Yang–Mills. Nor does it show that any argument using an unspecified constant somewhere must fail. For 15 a proposal needing boxes below four cells, incommensurate sides, or a single fine action across cutoffs must be assessed separately.

**Corrected statement.** Any implication valid for *every* member of the comparison class, using only the common hypotheses and the existence of a finite per-face bound independent of cutoff and volume at one fixed cell scale, cannot force a cold box on the admissible tori or \(F_k\to0\) there (15). If the class also admits the **continuous** weights of 6, it cannot force exponential clustering of all bounded cell observables or exclude a massless compact abelian sector. Conversely the bound is consistent with clustering and confinement, as the example below shows. To prove a positive conclusion one must distinguish the examples somehow. A small numerical bound with a separately established margin is one way. The examples do not exhaust possible distinctions. The stronger two-sided assertion **at the weak-coupling Yang–Mills limit with Wilson's matched data** is OPEN here. I would reject a rule to discontinue all proofs which leave constants unspecified.

### Check of the photon input actually needed

**CHECKED.** This part of 759 comes from 295–298 and `drafts/stress.md:381–401,416–440,451–515,522–524`, not from 14 or 15. Here “photon” can be given the operational meaning of a massless Villain \(U(1)\) sector with nonsummable local field correlations. Below is a proof of the needed implication, including a check on the expansion behind that claim. I read the Poisson and covariance argument there before deriving the following bounds. I do not use the other flux-level estimates of Lemma P or the claims about all rectangular loops. The argument does not identify a free relativistic one-particle pole of a rotation-invariant scaling limit.

**PROVED — embedding.** It suffices to take \(M=1\), even \(K\ge 8\). Along each forward coarse edge mark the six fine links parallel to it at axial interval \([2,3]\) and transverse offsets \(\pm e_j\), \(j\) transverse, and their late partners at \([K-3,K-2]\). Parallel marks at the same axial coordinates differ transversely by at least two in graph distance. A perpendicular marked link cannot meet one, since the latter's axial interval is at distance at least two from the coarse grid in that axis and the former has offset at most one. Thus the marks are conditionally independent given ordinary links. The conditional distribution function of the half trace of the square towards the coarse line, evaluated on that square, is uniform. The density of the link is positive continuous, level sets of the half trace are Haar null, and dominated convergence gives continuity in the ordinary field and the argument. Multiply by \(2\pi\). The early sum minus late sum is a uniform circle variable \(\alpha_L\) per edge, independent across edges. Tilting by \(\prod_P\theta_e((d\alpha)_P)\) gives exactly the Villain law on these variables and leaves the ordinary marginal unchanged.

For a box of side \(K\) to contain every mark of an edge its transverse intervals must contain the centre and both unit offsets, fixing the grid coordinate uniquely, and its axial interval must contain the endpoints at 2 and \(K-2\), fixing the starting multiple of \(K\) within two of the box start. At most one edge per direction is fully covered. These edges form a forest, also across a seam for the periods in question. Integrate one free uniform mark of every uncovered edge. The residual integral is independent of the covered phases by vertex gauge invariance of the circle law on a forest. Thus even conditioning on the ordinary links and this box leaves the original mean tilt. Reflection exchanges early and late on crossing edges. Their plaquette phase is a difference of reflected half phases (each staple stays in its half). The positive coefficients \(e^{-e^2m^2/2}\) give the same squared-modulus proof as for 15. This construction supplies a continuous bounded factor per face, and the earlier event comparison applies. Its neutral angles do not pick up a coarse centre twist. The same construction in signed local plaquettes leaves \(Z'[k]/Z'[0]=Z_W[k]/Z_W[0]\).

**PROVED — non-summability.** Take \(t=e^2=1/20\) and cubic coarse tori of side \(D\ge4\), \(V=D^4\). It suffices to prove one case. Fourier expansion and link integration give integer face currents \(m\) with \(\partial m=0\), weights \(e^{-t|m|^2/2}\). For real finitely supported face tests \(f\), the needed estimate in infinite volume is
\[
 \liminf_{D\to\infty}\mathbb E(m,f)^2 \ \ge\ 19\,\|P f\|_2^2 ,
\]
where \(P\) projects onto coclosed square-summable forms. Here \(\mathbb E(m,f)^2\) means the expectation of the square. I give details because finite-volume low flux levels alone need not show a local massless mode.

Pass to dual closed integer two-forms \(q=*m\), and dualize the test as well. At fixed periods write \(q=h+d(A_0+k)\) with \(h\) the constant real representative and \(k\) integer modulo closed one-forms. Indeed the stack representatives and the cut-and-propagate proof above work additively over the integers and reals, with oriented signs. Fix a spanning tree and four axis-closing links, choosing the tree to include the open coordinate axes from the origin. Subtract the unique closed form with the prescribed tree and closing values (vertex potential on the tree, then the four periods). This works integrally. Hence \(d\) on the remaining coordinates is injective and parametrizes the exact lattice. Define
\[
 H(A)=\sum_k \exp(-t|d(A+k)|^2/2).
\]
Poisson summation of this finite-dimensional Gaussian gives Fourier coefficients, up to a common positive constant, \(e^{-2\pi^2 M(J)}\) on integer one-currents annihilating closed forms. Indeed the dual integer functional extends uniquely by the same subtraction, so these are exactly the divergence-free currents with zero winding, and
\[
 M(J)=\sup_B\{2(J,B)-t|dB|^2\}\ \ge\ |J|^2/(16t).
\]
The last bound follows by Fourier transformation, since the squared multiplier norm of exterior differentiation is at most \(4\cdot4\). Thus \(2\pi^2 M(J)-24|J|^2\) is a positive semidefinite quadratic form on that real subspace (\(\pi>31/10\)). Represent its negative exponential by a centered Gaussian characteristic function there, extended by zero covariance on the complement. Average also over four independent uniform cut phases to impose zero winding. This yields \(H(A)=c\int F(A+Y)\,d\nu(Y)\) with a probability law independent of \(A\), where
\[
 F(A)=\sum_{\partial J=0}e^{-24|J|^2} e^{2\pi i(J,A)} .
\]

Here is a direct convergent-series check in place of quoting a polymer theorem. Split \(J\) into connected, nonzero divergence-free currents on edges, compatible when vertex-disjoint. Mark each such piece \(\gamma\) with its own activity variable. Use the absolute power-series norm that charges it \(e^{-24|\gamma|^2+16|\gamma|_1}\), where \(|\cdot|\) is the Euclidean norm. The norm is submultiplicative. Let \(F_S\) be the formal gas on vertex subset \(S\). For \(v\in S\), the norm of \(\log F_S-\log F_{S-v}\) is at most 1. Induct on \(|S|\). In \(F_S/F_{S-v}-1\) select the piece containing \(v\). Its coefficient is \(F_{S-\mathrm{vertices}(\gamma)}/F_{S-v}\), of norm at most \(e^l\) by telescoping and induction if the support has \(l\) edges (at most \(l+1\) vertices). There are at most \(8(14e)^{l-1}\) such supports, since an edge has 14 neighbours. The sum over possible nonzero integers per edge, including that \(e^l\), costs at most \(2\sum_{j\ge1}e^{-7j}<1/400\). Hence the ratio minus one has norm at most \(8/(400-42)<1/2\). Its logarithm has norm at most 1. The finite-volume series are absolutely convergent at the stated activities, also for countably many pieces by the same bounds or truncation. Exponentiating gives \(F\), real and positive by symmetry and this convergent logarithm.

Disconnected monomials in the logarithm vanish because setting all other variables to zero factorizes the gas over the disconnected parts. Monomials touching \(v\) are exactly the terms retained by the log difference. Thus for clusters \(\alpha\) of total length \(j=\sum|\gamma|_1\), the sum of absolute log coefficients **including** their activities at real \(A\), times \(e^{16j}\), over clusters touching each vertex is at most 1. Their phases are \(e^{2\pi i(J_\alpha,A)}\) with \(J_\alpha=\sum\gamma\).

For \(j<D\) the cluster lifts to the grid (a winding cycle would cost at least \(D\)). Its current is a sum of loops of total length \(j\) and bounds an integer surface of area in multiplicity at most \(j^2\), by sweeping each loop to a point coordinate by coordinate inside its box. Each original edge sweeps at most the sum of the coordinate spans, at most the length of its loop. Such a cluster has \(j\ge4\). By weighted Cauchy–Schwarz the squared pairing with \(B\) is bounded by \(j^2\) times the sum of \(|dB|^2\) with surface multiplicities. For a given face the multiplicity is at most \(j^2\), and a cluster using it has a vertex in a box of at most \((2j+1)^4\) vertices about a fixed corner. Thus the coefficient cost times that squared pairing, summed over short clusters, is at most
\[
 |dB|^2\sum_{j\ge4} j^4(2j+1)^4 e^{-16j}<10^{-8}|dB|^2
\]
by \(j,2j+1\le2^j\) and \(e>2\). For \(j\ge D\) use \(j^2\le e^j\) and sum over all vertices. Consequently the centered second difference of \(\log F\) in steps \(\pm sB\) is bounded in absolute value by
\[
 s^2 L(B)=4\pi^2 s^2(10^{-8}|dB|^2+V e^{-15D}|B|_\infty^2).
\]
Cauchy–Schwarz on the two translates under the common \(\nu\) gives the **lower** second-difference bound \(-s^2L(B)\) also for \(\log H\).

Choose \(B\) perpendicular to closed forms with \(t\,dB=P_{\rm ex} f\), the projection onto exact forms on the dual torus. Completing the square at fixed periods gives the moment generating function for \(t(dB,q)\) as \(e^{s^2t|dB|^2/2}H(A_0-sB)/H(A_0)\). This variable differs from \((f,q)\) by a constant at fixed periods. Taking the centered difference divided by \(s^2\) and sending \(s\to0\) bounds its conditional variance below by \(t|dB|^2-L(B)\). The nonzero Fourier frequencies give \(|B|_\infty\le |B|\le C D|dB|\), so the volume error tends to zero. Since \(t=1/20\) the asserted 19 follows after averaging, undoing duality and taking the Riemann-sum limit of the bounded projection symbol, continuous except at zero.

Finally \(g_P=(\log\theta_e)'((d\alpha)_P)\) is bounded, local on this scale and centered by inversion. Off the diagonal its two-point function is \(-\mathbb E m_Pm_{P'}\) by differentiating the two factors. The diagonal current moment is \(-\langle\theta_e''/\theta_e\rangle\), uniformly bounded and also has a limit along any converging sequence of local laws. If all six rows of correlations were absolutely summable, the matrix current covariance symbol \(C(k)\) would be continuous. It annihilates \(\xi(k)\wedge v\), \(\xi_i=e^{ik_i}-1\), by the constraint, and dominates 19 times the projection onto their orthogonal complement away from zero, by the test bound (localize Fourier tests and use continuity). Along axis 1 the 12 diagonal entry is zero, along axis 3 it is at least 19. This contradiction proves a locally visible failure of exponential decay in every such limit. The coarse observable law is independent of the fine cutoff. This is what is needed from the photon construction, without extrapolating low levels or assuming Wilson has a gap.


### What can actually be ruled out

**PROVED — Theorem 15.** The counterexample defeats every universal implication to centre confinement or a cold box on the allowed sizes whose premises hold throughout this example, even using *together* the exact joint marginal in (b), smooth positive gauge-invariant SU(2)-only weights, bounded per-face distortion with some absolute constant, locality on the cell scale, the specified wall reflections and translations, the conditional Wilson cross-ratio control, and even equality of the weight near flat fields at each cutoff. These are one-box laws, not arbitrary joint laws of separated boxes. Wilson has exact unit translations. Here the density ratio depends nontrivially on the axial link from \(2e_1\) to \(3e_1\) (choose all cutoffs one, all \(q\)'s one by the independent transports, then vary this link). Its translate by \((0,4,4,4)\) occurs in no path or staple in 676–678, even at \(K=22\). Thus even all two-step translations fail. In particular the example cannot have all site reflections, whose compositions include these translations. It also lacks a fixed fine range and a single action of the form \(e^{-\beta S}\). It excludes no general proof of a neutral gap from smooth data. The gapless example used at 759 has a different regularity assertion.

**PROVED — Theorem 14.** Even together, a fixed bounded local addition to Wilson, arbitrarily small in sup norm per hypercube, one \(\beta\) multiplying the whole action, gauge and flat-centre symmetry, lattice symmetries, range one hypercube, positive weights and reflection positivity in all coordinate site planes with a slice of links as the only interface do not force confinement or a cold box at any sufficiently weak coupling, including if the proposed argument uses all large \(\beta\) together. Wilson's elementary action is continuous with a fixed quadratic expansion around flat fields. The indicator fails continuity there, by the good fields in 642 versus exactly flat fields. Also the cost here diverges at fixed positive size in Wilson units along growing \(n,\beta\), so the example does not test arguments using the bounded-cost input in 160–163 or the full conjunction of both lists. No conclusion about a local massless particle follows.

**PROVED — Corollary.** The smooth alternative also defeats a guarantee on the specified interval uniform over all such penalties, or the use of finitely many couplings in that interval even with exact equality near flat fields. It does not defeat “for each fixed smooth action, eventually”, a bound in terms of the size of the Wilson neighbourhood, or a fixed-action continuum argument. Wilson has the same one-link conditional law at **all** amplitudes. Here the extra density is nonconstant (zero penalty at flat fields, positive penalty on suitable noncentral violated fields). Hence at least one conditional law differs, since invariance of a continuous density ratio under changing every single link would make it constant.

**ARGUED — hypotheses and use.** Neither construction inserts the desired area cost as a premise. The local sign test in 14 was designed to enforce a topological obstruction, but entropy and the common low-cost set have to be proved. In 15 the independent conditional coordinates are a fact about the Wilson density and the large coupling is purchased with the allowed distortion. The application of (K-unif) imports a substantial Wilson estimate at each fixed size, with no control asserted as the size tends to infinity. It is not the sought large-distance decay. In contrast “a Wilson box with margin” already contains the hard input for this proposed sufficient test. A theorem assuming it is a stability theorem. Exact matching of small laws is a very strong hypothesis, but (b) realizes it without computing those laws. The finite-volume flux test and a neutral mass gap have different content. I would keep any approach using the exact conditional distribution across all amplitudes and scales in conjunction with translation symmetry. I would stop an inference only if all its assumptions can actually be passed to the **same** counterexample with its quantifiers intact.


**PROVED — from the photon test to a gap obstruction.** For these fixed cell observables a unique-vacuum transfer gap would give exponential decay in the separation in any one time direction by the spectral bound on centered states. The prefactor can be taken uniform under transverse translations by Cauchy–Schwarz, since they are unitary and the observable has fixed support and bounded norm. Use each axis in turn, taking the largest coordinate of a displacement. The Villain law has these symmetries and wall positivity, so the result would be summable. This explains the sense of gap excluded. It does not exclude a gap for an algebra that throws away the hidden observables when taking a limit.

### Source and verification record

**CHECKED.** This review uses the definitions at 157, 263–264, 287 and 295–298. For the target proofs I read 613–705 including the numerical guides as text only. From 12 the dependencies are the group and twist conventions (499–503, 510, 527–528) and the box argument (544–546). From 13 only the site-reflection reasoning cited at 627 is needed, supplied directly above. No estimate of 12 or 13, Hartman–Watson formula, previous referee verdict, release proof, or simulation is used. The only outside Wilson input to 15 is conditional in (e). The ancillary photon claim needs the part of Theorem T identified above. I used `drafts/push/README.md` as background, not evidence.

**PROVED — finite part only.** `work/Finite.lean` computes cross products and verifies the exact table, nondegeneracy, strict order and small arithmetic bounds. `work/gram.py` uses dot products and the Gram determinant instead (`work/gram.log`). `work/Bounds.lean` checks the moment bounds below and rational estimates for the log expansion. For example \(12\sin(\pi/12)>31/10\) follows by squaring \(7200-3600\sqrt3>961\), and \(21/8<e<11/4\) by the exponential series through degree four with the remaining tail bounded by a geometric series. These are kernel decisions under Lean 4.36.0, run serially with `./lean1 -M 500`, no native decisions or admitted results in the successful runs. The logs are `work/Finite-2.log` and `work/Bounds-2.log`. The first Finite run failed on a reserved identifier, and the timing utility could not obtain a system statistic (`work/Finite-1.log`). I renamed the identifier and dropped that utility. The initial Bounds run checked a mis-scaled polygon comparison (`work/Bounds-1.log`), corrected before using it. `work/moments.py` and `work/moments.log` are an exact search for a convenient integer, not the proof. The measure, geometry, estimates with variable sizes and spectral arguments are paper proofs. No claim of an end-to-end Lean formalization.


**PROVED — periodic spans.** `work/Geometry.lean` (`work/Geometry-1.log`) also checks the exclusion of both endpoints from a single allowed box for the two projected spans, quantifying over every integer wrap and circumference at least \(4K\), and the numerical angle budgets. Identifying the relevant endpoints, the incidence counts and the lift arguments remain paper steps.

## New arguments and next step — UNCHECKED by another reader

The following are my additions. **PROVED** here has the paper-proof meaning given at the start, including when the finite arithmetic was kernel-checked. None is an imported premise for the two area bounds.

### A much smaller sufficient distortion in 15

**PROVED.** One can take **\(\kappa=34\)** and, for instance, \(r_0=1/1024\) in 682. This is a sufficient value, with no optimality claim. The reason the large estimate in 708 can be avoided is that the denominator pays for the possible defects.

Fix the set \(S\) to be erased and write \(J^{\rm out}\) for \(J\) with these couplings set to zero. Pointwise in \(J\),
\[
 Z_J[1]\,e^{-2\sum_S J_P}\ \le\ Z_{J^{\rm out}}[1],\qquad
 Z_J[1]\ \ge\ Z_{J^{\rm out}}[1]\prod_{P\in S}\cosh J_P .
\]
The first follows term by term in link signs, even with 2 replaced by 1. For the second expand \(e^{J f}=\cosh J+f\sinh J\). All surviving coefficients are nonnegative and one may keep just the coshes on \(S\). The outside partition and all these coshes are increasing functions of independent coordinates. The same elementary covariance argument now gives
\[
 \mathbb E_\nu e^{-2\sum_S J_P}
 \le \frac{\mathbb E Z_{J^{\rm out}}[1]}{\mathbb E Z_J[1]}
 \le \big(\mathbb E\cosh J_P\big)^{-|S|}.
\]
No loss of 96 and no independence assumption on adjacent faces.

For each Haar loop, \(\Pr(|w|<b)\le4b^3/(3\pi\sqrt{1-b^2})\) by integrating the two polar caps. Except on two such events with \(b=1/8\), a cross product smaller than \(1/1024\) requires sine of the relative angle below \(1/16\), of probability at most \(1/256\) by uniform cosine. The combined bound is less than \(1/100\). Each \(\chi\) thus equals one with probability at least \(99/100\). The half-trace density above gives \(\mathbb E q^{2m}=C_m/4^m\), \(C_m=\binom{2m}{m}/(m+1)\), by integration by parts (successive ratio \((2m-1)/(2m+2)\)). Therefore
\[
 \mathbb E\cosh J_P\ \ge\
 \sum_{m=10}^{17}\frac{34^{2m}}{(2m)!}
 \left(\frac{99 C_m}{100\,4^m}\right)^4
 \ \ge\ 1400000\ >\ 20(11/4)^{11}\ >\ 20e^{11}.
\]
The middle bounds use the sum of the floors and integer comparison in `work/Bounds.lean`. This meets exactly the exponential budget of 703. There is still ample room between this example and a perturbation preserving a small cold-box margin.

### What changes if “all lattice planes” includes half-integers

**PROVED for the smooth construction.** The stronger reading fails for the actual penalty 652. In a fixed finite spatial volume let \(K_0(X,Y)\) be the one-step Wilson kernel, \(K_1\) the smooth modified one including the same spatial weights. They are continuous, \(0<K_1\le K_0\). For every \(X\) in an open neighbourhood of the identity slice, **the whole row agrees**. Every crossing hypercube contains a small spatial face on that slice, whatever the temporal links and \(Y\). Yet \(K_1(X,X)<K_0(X,X)\) for some \(X\) at \(\beta J>0\). Take a spatial face of negative trace well away from the centre. All other plaquettes of its hypercube can be kept noncentral on a positive-measure open set of temporal links and generic spatial links. With \(\eta\) small enough, the violated penalty there is one. Shrinking \(\eta\) was free in the proof. Equivalently one can impose vector lengths above \(\eta\) on the finite list by choosing a generic diagonal configuration first.

Half-integer reflection positivity on the torus would make \(K_1\) positive semidefinite. Indeed use functions of all slices in a half torus, integrating temporal links. Divide the test by the positive product of the internal kernels of that half, bounded away from zero in finite volume. The two remaining seam factors give \(K_1\otimes K_1\), up to reversal of the order of the slice labels. Test against a constant at one seam, then approximate point masses at the other. This requires positivity on arbitrary finite lists of slices.

Wilson \(K_0\) has Hilbert space feature vectors \(v(X)\) analytic in \(X\). To see this directly, the temporal-gauge single-link kernel \(e^{\beta\langle x,y\rangle}\) has features \(\sqrt{\beta^j/j!}\,x^{\otimes j}\). Take finite products, project by averaging the slice gauge group (integrating the temporal links), and multiply by the scalar spatial half weight. The series converges locally even on complex coordinate neighbourhoods. Features on any nonempty open subset span a dense subspace of the full feature span, since an analytic scalar product vanishing there vanishes on the connected slice manifold. If \(K_1\) were positive semidefinite, its features on the open set of equal rows could be identified isometrically with those of \(K_0\). For any other \(X\), projection onto this span would have to equal \(v(X)\) by row equality, forcing \(K_1(X,X)\ge K_0(X,X)\). Contradiction.

Thus the unqualified extension to *both* sorts of plane cannot be inferred from this pair of examples. The first invalid step would be the split at 627. The row argument uses 652 specifically. I have no half-integer positivity verdict for the raw indicator separately, and make no impossibility claim for other constructions. This extra issue does not affect the site-plane theorem.


### An actual pair of outcomes for the coarse comparison, with its limitation

**PROVED — at fixed lattice coupling.** The Wilson side of a logical comparison need not be left conjectural if we ask the class-wide question. Take a strictly positive \(\beta\) with \(p_0=1-e^{-2\beta}<1/800\). The following elementary argument verifies both opposite behaviours without assuming a Wilson result at weak coupling.

Drop a volume constant and expand each Wilson factor as \(1+v_p\), where \(v_p=e^{\beta(1+B_p\operatorname{tr}U_p/2)}-1\ge0\). Call a face active if its \(v_p\) is used. Conditional on the links, activations are independent with probabilities at most \(p_0\). For a given active set, any background which is a coboundary on that set can be removed there by a link change, so this term of the partition sum is identical in both theories. Otherwise, by linear algebra over the two-element field there is a two-cycle of active faces pairing oddly with the twist. Split it through shared links. Some component still pairs oddly, hence also pairs oddly with at least one elementary stack class. All translates of that stack are equivalent, so it has at least \(n^2\) faces. There are at most 20 neighbours through links. In each background the exceptional probability is bounded by
\[
 6n^4\sum_{j\ge n^2}400^{j-1}p_0^j
\]
by the tree-walk count. The common nonexceptional sum therefore occupies a fraction tending to one of **both** partitions. This proves \(F_k\to0\).

In two independent untwisted copies take the union of active sets. The covariance of two bounded local observables is half the expectation of the product of their replica differences. Unless the union connects their supports, swap the two copies on the link components meeting the first support, including isolated links, swapping active labels there too. This preserves the weight and reverses that product. Thus the absolute covariance is at most twice the product of sup norms times the probability of connection. For fixed supports at graph separation \(d\) in face steps, a self-avoiding path gives an upper bound \(C\sum_{j\ge d}20^j(2p_0)^j\), uniformly in volume. This proves exponential clustering, including for observables of any fixed finite cell size. In a translation-invariant torus limit, reflection positivity gives a transfer gap on the cyclic space of local observables. Indeed a centered vector's even time moments are bounded by this exponential with one common rate, so its positive spectral measure has no support above the corresponding decay factor in absolute value. Such vectors are dense off the vacuum. The field fluctuates, since conditional on the exterior the law on a fixed set of links is bounded above and below by positive constants times Haar independently of volume.

At this **same** \(\beta,K\), Wilson itself has factors 1, 15 has area cost, and 6 has a gapless sector while retaining the Wilson twist ratios. They meet one common finite factor bound and agree on the small boxes in question. This makes the ambiguity genuine for the general lattice class, even showing why flux alone cannot diagnose the local spectrum. One may choose the cell scale freely. This strong-coupling check supplies no gapped continuum pure Yang–Mills theory at weak coupling. It cannot justify substituting a small-\(\beta\) fact for the missing Wilson margin along the physical sequence.


### The Wilson estimate I would try next

**ARGUED — choice.** I would work on the neutral box at one physical size in pure SU(2), using two properties simultaneously. All communication between the two time halves goes through the actual slice links, and differentiating the log density gives exactly the six Wilson plaquettes at a link. The first property fails for the cell theories when a crossing interaction must also be passed through the wall. The second fails for 14, even in its smooth version. The aim is to measure the response between **separated** layers after conditioning, avoiding a sum of the individual costs of cutting touching cells.

**PROVED — reduction, not the smallness estimate.** On the short Wilson box \(n\times(2n)^3\) take even \(n\ge4\) and record the two spatial slices \(X,Y\) at separation \(n/2\). With \(A=T^{n/2}\) and \(Z=\operatorname{Tr}T^n\) their density with respect to product Haar is \(P(x,y)=A(x,y)^2/Z\). The nonnegative kernel \(\sqrt P\) has squared Hilbert–Schmidt norm one. If its singular values are \(s_i\), then \(\sum_i s_i^4=e^{-p(n)}\). Test it on the two unit vectors given by square roots of the marginals. By Jensen under \(P\),
\[
 \max_i s_i\ge\int\sqrt{P P_X P_Y}\ \ge\ \exp[-I(X;Y)/2],
 \qquad p(n)\le2 I(X;Y).
\]
There is no identification of \(p\) with a mutual information of arbitrary projected pins. The square-root kernel identity is essential.

Apply independent heat noise of times \(s,t\) to the two slices, with generator the sum of link Laplacians \(\Delta=\sum D_a^2\) in orthonormal invariant directions, and denote the resulting density by \(P_{s,t}\). These are auxiliary smoothing times. Let \(I(s,t)\) be its mutual information. Set
\[
 M(s,t)=\int P_{s,t}\,\|\nabla_x\nabla_y\log P_{s,t}\|_{\rm HS}^2.
\]
The mixed derivative \(\partial_s\partial_t I=2M\). In fact the first derivative is minus the \(x\)-Fisher integral of the joint density plus that of its \(x\)-marginal. For each \(x\)-derivative put \(u=D_x P_{s,t}, v=P_{s,t}\). Both satisfy the heat equation in \(y\), so
\(\partial_t\int u^2/v=-2\int v|\nabla_y(u/v)|^2\)
by integration by parts. The marginal term is constant in \(t\). Everything is smooth and strictly positive at finite cutoff. Integrate over rectangles and take the sides to infinity, where the smoothed variable tends to independent Haar. This gives
\[
 \boxed{\quad p(n)\le 4\int_0^\infty\!\!\int_0^\infty M(s,t)\,ds\,dt.\quad}
\]

There is a particular reason to try the right side for Wilson. Write \(B_{e,a}=D_{e,a}(-\beta S_W)\) on the **original** links. For edges \(e,f\) in the two respective slices,
\[
 D_{x,e,a}D_{y,f,b}\log P_{s,t}(x,y)
 =
 \operatorname{Cov}\!\left(B_{e,a},B_{f,b}\mid X_s=x,Y_t=y\right).
\]
Indeed invariant differentiation commutes with the bi-invariant heat convolution. Move the derivatives to the original density and use the product rule. The direct mixed derivative of its log vanishes because no elementary plaquette meets both slices, even at \(n=4\). Each force is an explicit bounded function at fixed \(\beta\), a sum of six trace derivatives. Thus \(M\) is a sum of squared conditional connected responses, with no disconnected contribution. The integral is uniformly **finite** at fixed physical geometry given S3. A log cross-ratio bound \(K\) for \(A\) gives \(P\le e^{2K}P_XP_Y\) by integrating over the other two pins, hence \(I\le2K\). This gives \(\int\!\int M\le K\), without the smallness needed.

**GUESS — first experiment on paper.** Split the two noise times dyadically and use spatial translations to keep one edge fixed and sum the other edge over separations. Seek a summable bound on these squared conditional forces, with the slice multiplicity restored, using the exact one-link Wilson convolution and the gauge Ward identities to cancel pure gauge derivatives before taking absolute values. The initial test is whether the bound on the sum over the small-noise rectangles stays uniform as the cutoff is removed and retains decay in the *physical* separation. For the illustrative entrance \(1/46\) named at 758 one would need the total integral below \(1/184\) at one admissible size, or use the matching threshold of another verified entrance theorem. The heat identity gives no such estimate. This is a stronger sufficient target, potentially as hard as the box problem. It is falsifiable without assuming centre confinement and it involves the neutral states too. I would not pursue it further if the estimates reduce to the separate sizes of the two slice forces or simply return the S3 constant.


RESULT: Theorem 15(a)–(e) HOLDS, with (e) conditional on the matching Wilson bound. Theorem 14 and its Corollary HOLD as stated for site planes, with a separate smooth penalty for each bounded interval. No unproved internal step remains in these claims. The between-site extension would first fail at 627. “Why a number is needed” HOLDS AFTER CORRECTION to implications from the shared data alone. The first unsupported inference at 759 is from fixed-box stability to a general decision about the phase. Wilson smallness at one physical size and the continuum gap remain unproved.
