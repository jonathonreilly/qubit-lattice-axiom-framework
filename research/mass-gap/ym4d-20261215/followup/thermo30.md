# A bounded response to continuous data on a distant cubical shell (TH30)

16 December 2026 UTC. Working derivation for the supplied isotropic SU(2) model [PT20.1](polymer20.md). Inputs are [MA29](marks29.md) §§1–3 and its hard-face extension, [TR28](triangle28.md), [F20](flux20.md), [DR25.1](repair25.md), [AF22.2](replica22-fouraxis.md). Same-lineage only. The new price for a continuous-record comparison is essentially the full available single-event exponential rate. This does not prove that the continuous laws are close enough.

## 1. Statement

Use the MA29 scales n=exp(cβ+o(β)), P=exp(dβ+o(β)) with c,d>0, and its decoded thermal and stationary laws at the same real orientation fugacities. Use even sides, or assume the odd-side denominator extension where needed. A designated cube at 0 has fugacity x in (0,1]. The other orientations can be hard. Let C denote its bad event, p and p' its probabilities. In a stationary mixture buffer the fixed entire patch strictly between the segment endpoints as in MA29. No state conditioning outside that experiment is imposed.

Write ρ=399/200 and let y be the maximum fugacity of the three other cube orientations. Given 0<ε<ρ, D>0 and any fixed inner radius, there is a **fixed finite annulus** A outside that radius and a constant K (possibly extremely large), independent of the cutoffs and fugacities, such that for all sufficiently large β,

    |p−p'| ≤ K x² y² exp(−(ρ−ε)β) W_A + K x exp(−Dβ).             (TH30.1)

Here W_A is the infimum over couplings of the two actual continuous raw link records in A of the expectation of

    min(1, β max_{links e in A} |U_e−U'_e|),

with unit-quaternion distance. The required links are only those of a fixed-thickness neighborhood of one cubical boundary. No latent sign bits enter this metric. One can use total variation of these records in place of W_A by coupling the common part. The same conclusion holds for the uncompressed laws, where no decoder argument is needed. The radius and K depend on ε,D and are chosen **before** the limit. The record is larger and different from the magnitude and syndrome record in MA29. This is a bound on the signed subtraction, not on every term after taking absolute values inside its switching estimate.

For example a uniform exponential decay rate of W_A strictly greater than 3c+d−ρ suffices for vanishing total log-heat discrepancy on the MA29 coordinate path (choose ε within slack, D>3c+d). Integration is in dx here because x cancels the logarithmic singularity. The bound only needs the corresponding integrated estimate. For preservation of a polynomial heat exponent it suffices that NP exp(−(ρ−ε)β) times the sum of the integrals of x y² W_A in dx is o(log L) in MA29's regime. No such full rate is proved.

## 2. Cubical extension with a summable cost over translations

Use an integer four-cube Q of radius r≥4 in max norm. Its boundary is the cubical subdivision of a three-sphere. Write h_f=1−(−1)^b_f Re U_f. There are deterministic weights w_g≥1 on boundary faces, depending only on the shape and translated with Q, such that

    Σ_g w_g ≤ C r⁴ log(2r).                                    (TH30.2)

If the boundary b is closed there, the boundary links and bits extend into Q with no bad cubes and with **total** face action at most Σ_g w_g h_g. Here and below, a boundary cell is one contained in the geometric boundary, regardless of its orientation. Only terms inside Q are counted.

Indeed, on this three-sphere the boundary cocycle is a coboundary, since H²(S³;F₂)=0. Absorb its primitive by link signs, leaving ordinary boundary links with the same h_g. Construct the interior links with zero bits, then undo the signs using any extension of the primitive (e.g. zero on the remaining links), adjusting the bits by its coboundary. This restores the boundary and preserves every signed face action.

To construct ordinary interior links center Q at 0. Send vertex v≠0 to the nearest coordinate rounding of r v/||v||∞, fixing boundary vertices. Send 0 to r times the first coordinate unit vector. An oriented edge joining vertices with images y,z is sent to a boundary path joining y,z, using its reverse for the opposite orientation and the original edge on the boundary. It can be chosen with a bounded number of straight coordinate segments and length ≤C||y−z||∞. In a common facet change coordinates there. In distinct nonopposite facets move to their intersection by setting the second defining coordinate, then finish in the second facet. Choose common or nonopposite facets whenever possible. The only remaining opposite-facet edge connects the image of 0 to the negative first axis. Bridge it via the positive second facet, using no other coordinates, at cost O(r). Use the product along the path as the new link.

For a unit face f put k=max(1,min_{v in f}||v||∞). Its boundary maps to a closed path of boundedly many straight segments, length ≤C r/k by the normalization map and rounding. It admits a boundary filling by at most C(r/k)² unit squares counted with multiplicity, in the sense of a word product of conjugated square loops. Here are details to avoid using a homological filling for noncommuting holonomies.

* For a face not incident to 0, its vertices belong to a common closed orthant. The same holds for the rounded images and the paths just specified, which only vary coordinates between the endpoints. Thus no coordinate of the loop meets both opposite facets. In each coordinate take as target the boundary extreme when met, and otherwise that coordinate of the first vertex. Contract the loop one coordinate at a time, each step sending each vertex one unit toward the target coordinate unless already there. Every vertex keeps a boundary coordinate already at its extreme. Any moving edge transverse to the swept direction traces a square in a common boundary facet, while parallel edges only produce path cancellations. Indeed two neighboring boundary vertices share an extreme coordinate, and a transverse moving edge cannot be at the target extreme in the moving direction. Steps take at most four times the loop's original max-norm diameter. Length never increases.
* For a face incident to 0, k=1. Its boundary paths use at most three axes: the two face directions and the first axis, or those face directions and the second axis if the opposite-facet bridge is used (in which case the first axis is a face direction). Push the entire loop along a spare coordinate to its positive facet, then contract the other coordinates to zero there. This takes at most 4r steps, with the same square and cancellation rules.

At each step one can insert connecting vertex paths and their inverses between edge factors. The resulting strips exhibit the original loop as a product of conjugated square loops, with at most the original length times the number of steps squares. This gives the stated bound without commuting any holonomies.

For the filling list of length m_f, bi-invariance of the chord metric and Cauchy give h_f≤m_f Σ_{g in list}h_g with repetitions. Empty lists cost zero. Give each boundary face weight one plus its contributions in this sum over interior faces. There are O(k³) faces per k. Thus the total weight is at most C r³ + C Σ_{k≤r} k³ (r/k)⁴, proving (TH30.2). This does not assert a pointwise bound C r log r on each w_g.

Fix 0<δ<min(ε/4,6−3√3), and call the boundary cheap if Σ w_g h_g≤δ. Its b is automatically closed because a bad boundary cube costs at least 6−3√3 on its faces. Take r_j=r_* 2^j for j=1,...,J, with r_*≥32 a fixed integer multiple of 4, and use **all** integer centers a with ||a||∞≤r_j/4. Every corresponding boundary lies in the annulus between 3r_j/4 and 5r_j/4 about 0. These annuli are disjoint. At a given scale the average weighted cost over centers is at most

    C log(2 r_j) Σ_{g in that annulus} h_g.

For each fixed face g every fixed template face can hit it under at most one translation. Divide (TH30.2) by the number of centers, of order r_j⁴. Consequently failure of all candidate boundaries to be cheap forces a deterministic total face action at least Σ_j δ/[C log(2r_j)]. This diverges with J. Fix J making the lower bound >D+2. By MA29.1–2 at full attenuation on that finite union, with the root cube marked as well,

    Pr(C and all candidates fail) ≤ K x exp(−Dβ).             (TH30.3)

The fixed power of k(β)^{-1} is absorbed by the slack. No entropy from independent boundaries is postulated.

## 3. Removing the decoder for a fixed patch

Take an outer centered cube Q_* with radius R so large that all candidate cubes lie strictly inside it and its boundary is as distant as needed in §5. For both laws, except on an event F,

    every change of all interior links of Q_* keeps the decoder zero,
    Pr(F) ≤ K exp(−Dβ),    Pr(C and F) ≤ K x exp(−Dβ).         (TH30.4)

One may use any larger fixed exponent here. To see this, use the TR28 two-slice slab repairs with cutoff floor(β^{1/4}) for each affected slice. In each buffered law, the MA29 simultaneous marks on a fixed time window cost at most 16 times the full factors, also for arbitrarily many spatial faces. With C added each probability bound gets an additional factor at most 2x, by the simultaneous cube mark even if some faces are incident. In particular the long-component failure costs at most K N exp(−c₁β^{5/4}) with the same extra factor when C is required. On success the repaired spatial word is closed. For any l specified faces its discrepancy set with the original preferred word contains those faces with probability at most K exp(−c₂β^{1/4}l) on success, by the separated-source counting of F20.4–5 and TR28.3, again with extra 2x if required.

Exclude the existence of a connected dual edge support of size m≥n with at least m/2−b_* original discrepancies, where b_* bounds the fixed number of spatial faces touched per slice by changing the patch. The same count as TR28, at most 3N·12^{2m} supports and 2^m subsets, is superexponentially small since m/2−b_*≥m/3 eventually. On the complement every nearest closed cochain for **any** changed preferred word has the repaired class. Otherwise toggling a nontrivial component of its difference from the same repaired word would force at least half changed-word discrepancies on that component. The unchanged word is among the completions and has label zero. Thus all completions retain label zero, including ties of minimizers. The repair is a comparison word from the original sample, never recomputed after the change.

More precisely use for F the exterior-measurable event that, allowing every binary preference on all touched spatial faces, at least one choice fails to give zero. The preceding counting dominates F on the original law. This choice permits conditional integration; conditioning on success of a repair depending on interior links would be invalid. Use a union bound over finitely many slices. Endpoint Perron weights and any hard communication classes are unaffected because the patch is strictly inside the segment and all original cube factors are kept.

## 4. Truncating the common finite-domain conditional mean

The exterior of a cube fixes all links and face bits except those cells contained in the cube but not in its boundary. Every interaction involving a free cell belongs to the cube. On the robust exterior of Q_* the conditional distribution inside has ordinary probability-Haar and probability-bit references times the PT20.1 weights, with tangential boundary data fixed. Spatial half-weights have recombined. This also applies to each candidate cube given its exterior on the same robust event. For the stationary law keep endpoint factors beyond the entire patch. These facts follow by factorization of the finite density, including hard zero factors. The robust event is measurable outside each candidate.

Let q(Y) be the ordinary conditional probability of C in Q_* as a function of its boundary links and face bits Y, with no decoder in the integral. Set it zero on infeasible boundary bits, whose feasibility depends only on bits. For a cheap candidate boundary, conditional on its exterior and robustness, the numerator for C is at most x² y² exp(−ρβ). The local witnesses in DR25.1 and AF22.2 are entirely interior because the root is deep inside. In detail, a bad edge belongs to an elementary four-cycle or a connected six-edge subset by local Eulerian parity and the large periods. Their action costs ≥ρ. Omit terms entirely on the boundary in both numerator and denominator.

For the x² y² factor, every boundary cube is good on a cheap boundary. Thus the bad cubes in Q correspond to a finite dual graph on the four-cells of Q with no escaping stubs. Every vertex has even degree since d²b=0. A circuit through the root has zero displacement in each coordinate. It uses the root direction at least twice and at least one other direction at least twice. This includes y=0, where C is impossible at such a boundary.

The denominator is at least c_* exp(−2δβ). Use the extension of §2, keeping its exact free bits and an open product neighborhood of its free links. For the finite number of candidates continuity of face products gives a common positive Haar and bit volume c_* such that the face cost increases by at most δ. All free cube factors are one. Thus on each cheap candidate the conditional probability is at most c_*^{-1} x² y² exp(−(ρ−2δ)β).

Let B=K₀ x² y² exp(−(ρ−ε)β), with K₀ large enough to sum over every candidate. On a robust outer exterior,

    q(Y) ≤ B + Pr(C and all candidates fail | outer exterior).

Indeed bound each event C and candidate cheap by conditioning on that candidate's exterior, where cheapness is already known, then use the tower property. This avoids selecting a favorable shell by peeking inside it. Equations (TH30.3–4) imply for q_B=min(q,B), under either actual law,

    |Pr(C)−E q_B(Y)| ≤ K x exp(−Dβ).                         (TH30.5)

On F use Pr(C and F)+B Pr(F), with no inverse boundary probability. As a check, on every feasible outer boundary the untruncated q is at least u/(1+u) for u=x² y² exp(−2β). Indeed choose a face of the root cube whose four incident cubes have fugacities x,x,y,y. The flip toggles C with weight ratio between u and 1/u when u>0, and u=0 is trivial. This is the conditional version of AF22.4. In particular the **same** [0,B]-valued test of distant boundary data works for both laws. For fixed boundary bits and two link records with maximum distance t, each free partition integral changes by factors between exp(±K_R βt) by telescoping the products at incident faces. Hence

    |q_B(U,b)−q_B(U',b)| ≤ K_R B min(1,βt).                  (TH30.6)

Zero numerators and infeasibility agree at fixed bits. The bound follows by taking log ratios where positive and using 1−exp(−z)≤z after clipping.

## 5. Switching actual bits, without a sign threshold in the metric

Take Ω to contain every face within m steps of the boundary face set S of Q_* in the adjacency by sharing a cube, with m fixed and (m+1)/4>D+1. Use for A the links of Ω. R can and will exceed the prescribed inner radius plus 2m+10. Couple the continuous records arbitrarily and draw private completions independently given the records. Write t for the maximal link distance in A. For t≥1/8 use the trivial B bound for the difference of the clipped tests. Otherwise corresponding face traces differ by at most 4t≤1/2. Whenever the two **actual raw bits** differ on a face, at least one marginal action there is ≥1/2. For j prescribed distinct disagreements on t<1/8, assign each to a witnessing marginal. Some marginal has at least ceil(j/2) witnesses. Thus probability is at most

    16 · 2^j [k(β)^{-1} exp(−β/2)]^ceil(j/2)

for sufficiently large β by the marginal mark bounds. Summing over simple paths from S of length m gives ≤K exp(−Dβ) for reaching the inner edge of the buffer (the distance-m layer) on t<1/8. This estimate uses only original marginals.

Exclude that event and switch the two copies' raw bits on the union of all disagreement components meeting S. Every affected cube has all differing faces exchanged, so the paired syndrome weights are unchanged, even on hard constraints. The exchanged set, both continuous fields, endpoint weights and decoder are unchanged. The conditional laws on free bits have the original local relative weights, since conditioning only fixed continuous records. The absolute log ratio on a two-point orbit is at most K_A βt by telescoping traces. On S the complete bit words are exchanged. If Δ is the first clipped test minus the second, its value after the swap equals −Δ up to 2 K_R B min(1,βt) by (TH30.6). Averaging with the true orbit weights therefore gives absolute mean at most K_A B min(1,βt), by the hyperbolic-tangent ratio bound. This also covers fixed points. The excluded event costs at most K B exp(−Dβ). Combining with (TH30.5) and taking the infimum proves (TH30.1).

One can allow alignment of A by site gauges and arbitrary link signs before computing t. Conditional completions transform with the corresponding gauge action and bit coboundary. Equivalently to avoid measurability of optimal alignments, round via finite nets and average over a *common* independent Haar gauge and uniform link signs after alignment. Each marginal is then restored by invariance of its orbit law. For stationary laws invariance of the interior raw link marginal follows by the same local changes in a buffered segment. Sending the net mesh to zero at fixed cutoff proves the quotient-cost variant.

## 6. A second-moment gain on the original small record

For comparison, keep the **original** MA29 fixed continuous magnitude and preferred-syndrome record R₀, or any record of continuous links alone. Under either law put q₀=E[1_C | R₀]. Then

    E q₀² ≤ K x k(β)^{-145} exp(−2.15β).                      (TH30.7)

For the event of a connected six-edge bad subset at the root, use conditional Jensen and AF22.2 at k=6 with π>3.14. The cost exceeds 2.15. There are finitely many such subsets. For each elementary square A through the root take the event that all its four cubes are bad, allowing overlap with other events. Square the sum bound using Cauchy over the fixed number of alternatives. For an individual square, condition further on everything except its central face bit. Flipping that bit removes precisely those four defects. If s=π−θ as in DR25.1 on the present configuration, the conditional probability of the present event is at most exp(−2β max(cos s,0)), since the four fugacities are ≤1 and the absent alternative is admissible. Jensen and the tower property bound its conditional second moment in expectation by the expectation of this exponential **on the present event**, with the indicator retained. If the four syndromes cannot all be bad the contribution is zero. No uniform bound on a posterior given an arbitrary continuous record is used.

Write K₁=871/207. If all twenty noncentral angles are ≤π/2, DR25.1 before expanding the cosine gives the lower bound for the effective action

    1+cos s + 2 max(cos s,0) + 2s²/K₁ − .0033 s⁴.

On [0,π/2] it decreases since 3 sin s≥6s/π>4s/K₁ for positive s. On [π/2,π] it increases since 4/K₁−.0132π²>2/π≥sin(s)/s. At π/2 it exceeds 2.15 by 3.14<π<22/7. If any noncentral angle is larger, the other three cubes give the alternative bound 2+cos s+2 max(cos s,0)+15(1−cos(s/5)) by RP22.1. This exceeds 2.15: for s≤π/3 use cos s≥1/2, for π/3≤s≤π/2 use 15(1−cos(π/15))>.15, for π/2≤s≤2π/3 use cos s≥−1/2 and 15(1−cos(π/10))>.65, and above 2π/3 use 15(1−cos(2π/15))>1.15. Full attenuation on the 145 faces with the designated cube mark proves (TH30.7).

In the MA29 common-record argument, Cauchy with the difference of square roots now costs ≤2h[(E q₀²)^{1/2}+(E' (q'₀)²)^{1/2}] for unnormalized Hellinger h, plus its original switch boundary error. Indeed on the side where density u exceeds v, u−v≤2√u(√u−√v), and similarly on the other side. This improves the sufficient small-record Hellinger rate threshold from 3c+d−399/400 to 3c+d−1.075. The extra √x factor remains integrable in d log x. This result and (TH30.1) concern different records.

## Checks and scope

MA29's hard-constraint crossing classes and maximum-branch differentiation are compatible with these proofs. A tied active branch at a differentiability point has the same derivative by tangency. Interior switches preserve every endpoint and every paired hard constraint. One must retain endpoint weighting when conditioning inside a stationary segment. Neither a chosen class nor a time slice is a separately normalized experiment.

The local search covered MA29, F20, TR28, RC23, DR25, AF22, EC24 and searches for cone extension and radial projection in the follow-up notes. GitHub code search on the default branch for “cone extension” and “Wilson” returned zero items with incomplete_results true; the corresponding open PR search returned none. A literature search for cubical extension, small lattice curvature and Wilson monopoles located E. T. Tomboulis, [Dynamical Monopoles and Confinement](https://lss.fnal.gov/archive/other/ucla-92-tep-28.pdf), pp. 2–3, equations (1)–(6), on the continuous field and plaquette sign representation. That text is background. The supplied PT20 interpolation and the extension argument above use no claimed confinement implication. Prior distinct arithmetic primary reading, mirror and verification limitations remain as in MA29 §4. No arithmetic inference or novelty claim.

The [finite checks](thermo30.py) test the geometric and algebraic estimates and a deliberately invalid control. They do not verify the asymptotic statement or provide independent assurance. The unresolved input is a quantitative discrepancy of the two continuous laws, or a stronger signed cancellation for the clipped boundary test. No adjoint heat estimate, physical matching, uniqueness or spectral lower edge follows.
