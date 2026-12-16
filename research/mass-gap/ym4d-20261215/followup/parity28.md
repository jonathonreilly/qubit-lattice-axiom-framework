# PR28. Forest interface obstruction for replica parity and unordered link pairs

16 December 2026, same-lineage OpenAI GPT-6.3 Astra (persistent worker selection) research. At the actual ordinary isotropic Wilson SU(2) cutoff, the R27 parity equations are **infeasible with probability tending to one** in the growing-box regime below. A much larger family of transports also fails, even without local marks. The proof combines a Haar density bound for a raw root path with a mixed-plaquette test across a strip of boxes. This obstruction concerns a specified retained path record. It gives no lower bound on physical endpoint TV after that record is integrated out.

## PR28.1. Setting and bounds

Two independent Wilson circles of period 2s≥4, side n, inverse coupling β≥2, probability Haar, are put in the same deterministic BR27.3 forest chart. The partition is static in time into disjoint coordinate boxes of side lengths at most R in sites, R≥2 integer, n≥10R. Staggered partitions are allowed, including boxes wrapping a coordinate cut as a proper cyclic interval. In each box take a fixed spatial tree to a fixed root site at each time and the temporal root line through all steps except the closing step. BR27's axial tree is a special case. Only nontree variables are counted. Write μ for this normalized two-circle law, h(q)=1−Re q, with Re the normalized trace. Set

    L=ceil(4β+1),  J=max(1,floor(s/L)),  1≤w≤floor((n−6R)/(4R)).

Constants below are absolute. Use the actual BR27P marks, separately the BR27 cluster marks. A local row on an active cluster face may equivalently enforce equality via all pairs. For either law let D be infeasibility with the prescribed spatial masks 0 at time 0, 1 at time s. For a suitable C,

    q₀=C (β+R²) β^(−3/2),
    Pr(D^c) ≤ J (8 q₀^(1/4))^w / (1−8 q₀^(1/4)).                    (1)

Here and below a geometric bound is used only when its base is below one, otherwise take the trivial bound 1. In fact with at least one minus the displayed error the active row span contains the sum of two coordinate unit vectors, one at each endpoint. No use is made of small internal four-body density.

More generally let (X,Y) be **any** coupling of μ with itself. At a nontree link e set

    d_e=min_(π in S₂) max_(r=1,2) |Y_e^r−X_e^(π(r))|

in unit quaternion chord. For δ=0 let S be the event of unchanged spatial elementary plaquette traces of each copy at 0 and interchanged traces at s. This includes the required swap of gauge orbits. For δ>0 use the stronger S of unchanged and interchanged ordered forest spatial coordinates respectively, as in BR27's construction. For β≥exp(2) and 0≤δ≤1/2 put

    qδ*=C(β+R²) [max(log β / β, δ²)]^(3/2).

Then

    Pr(S and all d_e≤δ) ≤ J (8 (qδ*)^(1/4))^w / (1−8 (qδ*)^(1/4)).      (2)

At δ=0 the record of unordered pairs can even be limited to the edges of the strip used below. Let A be that record and E the two ordered endpoint trace records. The laws of (A,E) and (A,swap E) have 1−TV at most the RHS ε of (2). Indeed any coupling of these records lifts by disintegration to a coupling of μ with itself, and maximal equality probability is their common mass. Thus their affinity is ≤sqrt(2ε) by Cauchy–Schwarz on min and max densities, and either KL is ≥−log(2ε) by Jensen. The same statements hold with gauge orbits or the complete unordered record retained. This estimates the actual weighted overlap, not the dimension of a binary support. The unaugmented endpoint law can have much larger affinity.

For R=O(sqrt β), s≤exp(D₀ β), w≥Kβ/log β, K>8D₀ fixed positive and w in range, both (1) and (2) at δ=0 vanish exponentially in β. This includes the growing induced blocks of BR27.11 when n is exponentially large. The estimates are finite and assume no β-to-spacing matching. A quantitative lower bound on the number of moved pairs is given in PR28.5.

## PR28.2. A strip in an arbitrary box partition

Fix y,z and look along increasing x in the periodic spatial lattice. At each k=0,...,w take the first positively oriented x edge with tail x≥2R+4kR joining different boxes. Its tail x_k lies within the next R sites inclusive of the initial site, because no box occupies more than R consecutive sites. Use this spatial edge at all times as rail k. Join consecutive rails at a fixed time by a deterministic sequence of interbox edges, every consecutive pair on one xy plaquette. In the z-plane a box visited between these crossings is a rectangle. Travel from the entering x edge up the left exterior boundary to the largest y of this rectangle in its lifted y interval, across its upper boundary using outward y edges, then down the right exterior boundary to the exiting x edge. These are edges crossing that boundary, not edges running along it. Consecutive crossings on a side or at a corner share a plaquette. A width-one rectangle also works. All vertices lie at y offsets 0 through R. Each visited rectangle costs ≤3R plaquettes, and at most 5R rectangles occur between consecutive rails, so each joining sequence costs ≤15R². The iterative path may revisit edges, which does not change the argument.

Partition [0,s] by integer points T₀=0,...,T_J=s, lengths from L to 2L except when J=1 and s<L. A tile (k,j) uses the two rail chains of temporal plaquettes across [T_j,T_(j+1)] and the spatial joining sequences at both ends. Its tests concern equality of two distinguished interbox-edge masks on each plaquette. At most 4L+30R² tests per tile. A successful tile forces equality at its four rail corners. Nearest-neighbor successful tiles share a corner. A bottom-to-top path therefore forces equal masks at an initial and a terminal rail.

Color by (k mod 2,j mod 2). For one color, tiles in a common time row have disjoint box sets and spatially nonadjacent roots. Indeed their face vertices have x in [x_k,x_(k+1)+1], and their roots have x in [2R+4kR−R+1,2R+4kR+6R−1]. The next same-color left endpoint exceeds this upper bound by at least R+2. The slack in n prevents wrap-around conflicts. Different time rows of a color have a whole intervening interval. In particular all tested plaquettes picked one per same-color tile are distinct.

## PR28.3. The exact mixed-word cost

Fix r tiles of one color, one test face p and one local swap mask b per tile that gives unequal bits to its two distinguished crossings. Tree slots may be assigned zero. Let W_p be the first-replica word after this face mask in the forest chart, H_p the sum of the two original h actions. Then for t>0,

    E_μ exp(−t Σ h(W_p)) ≤ [C_H c_t]^r,
    c_t=∫ exp(−t h(q)) dq ≤ C t^(−3/2).                              (3)

The same inequality with the extra factor exp[(β/4)ΣH_p] on the left costs an additional 2^(3r/2) on the right.

To prove it, work before gauge fixing. At a vertex v in box B at time u the forest gauge for replica a is

    g_a(v,u)=Z_(B,a) P_(B,a)(0,u) S_(B,a)(v,u),

where P is the product of raw root temporal links up to u, S the spatial tree product at u, and Z an independent Haar matrix per box and replica. Gauge links as g(tail) U g(head)^−1. These extra Z do not change μ. They act by constant gauge rotations on forest components, preserving tree identities, nontree product Haar and the action. Use the raw Wilson law times these independent Z to calculate (3).

The box labels encountered around each test plaquette are consecutive runs, with no box occurring in two separated runs. For spatial rectangles opposite corners in a single box imply all four corners in it, and a temporal test has two consecutive vertices in each box. At least two interbox slots have different mask bits. Therefore one box run has different replica choices on its entering and leaving crossing. Somewhere along that run two successive slots change replica. For our four-slot plaquettes with at least two boxes no run has three vertices (three corners in a rectangle imply four), hence there is exactly one such change on the run, even with an internal tree slot. Choose this box B deterministically. In the real trace of the mixed product one can cyclically group gauge factors at vertices. Equal replica choices cancel. At the change the factors are g_a^−1 g_(3−a), leaving exactly one occurrence of the first replica's common root prefix or inverse for this B. All other factors on that run either cancel their gauge prefixes or use the second replica. The raw links in the face and spatial trees are retained. This argument uses the exact product, without replacing internal links by the identity.

For j>0 reserve the first replica's L raw temporal root links during [T_j−L,T_j), and for j=0 reserve Z_(B,1). Conditional on the raw exterior and unreserved Z, the reserved links are independent normalized vMF variables with resultants ≤6β. No plaquette contains two, since times differ along a root line and equal-time roots are nonadjacent. The conditional law of each reserved length-L product has density ≤C_H with respect to Haar by BL27.1–2: in degree l≥1 its operator coefficient is bounded by (4β/(4β+1))^(Ll)≤exp(−l), so take C_H=Σ_(l≥0)(l+1)² exp(−l). An initial Z has density one. The native H_p do not involve reserved links: the temporal faces use steps inside their tiles, and the reservations occupy a preceding gap with no selected tile. Spatial faces use no raw temporal link.

Integrate reserved products from latest selected time row to earliest. Later words may involve earlier products. After later words are bounded, no earlier word involves the current reserved product, and no other word of the same row uses its box. In its own real trace the product occurs once, hence integration costs ≤C_H c_t by Haar invariance. The bound on c_t follows from the Haar density (2/π)sqrt(h(2−h)) on [0,2]. The remaining simultaneous native moment is bounded by KT27R.3 at θ=1/4 for each independent replica. This proves both claims, including the initial tile. The reservation is deterministic for each fixed witness choice, before the union bound. No independence of unconditioned plaquettes, forest links or tiles is assumed.

## PR28.4. Active rows and arbitrary couplings

For a fixed local mask b, the conditional probability that no BR27P row forbids b at p is

    exp[−2 Σ_(S: S·b=1) (J_(p,S))_+] ≤ min(1,w_p(bX)/w_p(X)),

since the ratio has exponent −2 Σ_(S: S·b=1) J_(p,S). For the BR27 all-edge mark the same upper bound holds for any mask separating the distinguished pair, by the defining minimum. Both are bounded by exp[(β/4)(H_p−h(W_p))] after taking the fourth root and dropping the second mixed action. Given both fields the mark events on distinct faces factor. By (3) with native moments, a specified set of r witnesses thus costs at most (C β^(−3/2))^r. A tile fails if some test admits a separating local mask. There are at most 16 masks per test. A union bound gives q₀^r for r fixed same-color tiles to fail. If no mask separates, the two-coordinate equality row lies in the local active row span by binary orthogonality of row space and kernel. Equality rows along a successful path add to an endpoint pair row. This is a direct dual certificate, even if other hidden variables could be freely chosen.

For a coupling call an edge damaged if d_e>δ. On undamaged edges choose a minimizing mask, except that in the positive-δ version give the specified endpoint masks precedence whenever the ordered endpoint match holds. Tree variables stay fixed. Call a tile conflicted if it has a test whose edges are undamaged but its distinguished masks differ. For any fixed collection of witnesses, let V_p denote Y's first word. If the witnesses occur, the chord triangle, including inverse slots, gives |V_p−W_p|≤4δ, hence

    h(V_p) ≥ h(W_p)/2 − 8δ².

For 0<α≤1/2 the joint witness probability is bounded by

    exp(2αβδ² r) E exp[(αβ/4) Σ h(V_p) − (αβ/8) Σ h(W_p)]
    ≤ {exp(2αβδ²) 2^(3α/4) [C_H c_(αβ/[8(1−α)])]^(1−α)}^r.          (4)

Indeed the first integrand, including the scalar prefactor, is ≥1 on the event. Hölder with powers 1/α and 1/(1−α) separates the actual Y moment KT27R.3 and X moment (3). No assumption on the coupling is needed. Put b*=max(log β/β,δ²), α=1/(β b*). The exponential factor is ≤exp(2), and (b*)^(−3α/2)≤exp(3/2). Thus a tile costs qδ* after the same union bound, simultaneously on any specified same-color set.

At δ=0 on event S every undamaged endpoint spatial test face must use the prescribed mask on each nontree link, almost surely. If a fixed local mask violates it at e, the mixed trace contains the wrong replica variable at e once, while the requested trace does not contain it. Conditional on all other nontree variables in X this equality has probability zero, by equivalence to product Haar and nonatomicity of Haar trace. Take the finite union over masks, faces and endpoints. This also holds for adaptively chosen masks. Thus a tile path with no damage and no conflicts is impossible on S. At δ>0 this follows directly from the ordered endpoint condition. Endpoint rail edges always occur on a spatial test since adjacent rails are distinct and joined by at least one plaquette.

If there is no successful nearest-neighbor bottom-to-top path of tiles, there is a self-avoiding left-to-right path of failed tiles allowing diagonal adjacency, by the rectangular site duality of BR27.2 (trace the external top boundary of the accessible bottom cluster). For length m≥w counted in tiles, there are at most J·8^(m−1) choices. Some deterministic largest color class on that path has ≥m/4 tiles. Applying the respective witness bounds and summing proves (1) and (2). In (2) one may require d_e≤δ only on the strip. The cost in (4) handles even adaptive, nonlocal choices made using Y as well as X.

## PR28.5. Cost of breaking the unordered-pair record

Take all n values of z and y=0,R+1,2(R+1),... for floor(n/(R+1)) starting positions. There are M=n floor(n/(R+1)) such strips with disjoint tested edge sets, since each uses only x,y,time directions and y offsets 0 through R. The root reservations for different strips need not be disjoint. For a fixed strip each damaged edge spoils at most four tiles by the color disjointness. If fewer than w/8 edges in that strip are damaged, a failed path of length m≥w on S must have at least m/2 conflicted tiles. Sum over at most 2^m subsets, then choose a largest color in that subset. For this strip the joint probability of S and fewer than w/8 damaged edges is at most J b^w/(1−b), where b=16 (qδ*)^(1/8)<1. By linearity and Markov applied to the number of such strips,

    Pr(S and #{e:d_e>δ} < Mw/16) ≤ 2 J b^w/(1−b).                     (5)

For R≤C₀ sqrt β, n/(R log(2s))→∞ and β→∞, take w maximal. For ordered endpoint success choose δ=c β^(−1/3) with c>0 sufficiently small depending only on C₀. Then qδ*≤C(1+C₀²)c³ eventually and b can be bounded by 1/2. In particular outside an event of probability o(1), on S at least c' n³/R² pairs move by more than δ and Σ_e d_e²≥c'' n³/(β^(2/3)R²). For trace or orbit success, (5) with δ=0 gives the same count of pairs changed exactly, with no displacement lower bound. Neither statement lower-bounds an action, log Jacobian or thermodynamic entropy of a continuous transport. It rules out a sparse exact repair of this mask scheme in the indicated chart.

The same counting also forces many dual constraints on distinct strips. For fixed w and (1) error ε, the expected fraction of strips lacking an endpoint-pair row is at most ε. With probability at least 1−2ε, the subspace of the row span supported only on endpoints has rank ≥M/2, because successful strips supply disjoint pairs. No independent strip probabilities are multiplied. This does not give M/2 independent transmitted bits: other rows can identify all those pairs with one another.

## PR28.6. Weighted tensor on a common unordered record

Retain the complete unordered nontree record A and order each pair by a fixed Borel convention. Link coincidences are null. Conditional on A, all orientation masks have positive weights proportional to the two-copy Boltzmann density, since the reference Haar product makes the masks uniform. In BR27P with marks also observed, compatible orientation masks are uniform on an affine binary coset: every active row forces its sign to be positive when its absolute coefficient is nonzero, and surviving active factors and all inactive factors depend only on A and the marks. A dual endpoint row thus fixes a relative bit with certainty under this conditional law.

Even after integrating out every mark, let M_A(x,y)=sqrt(Pr(x,y | A)), where x and y are the orientation masks of the spatial variables at 0 and s. Let F₀,F_s complement every bit on the respective slice. Global replica symmetry gives F₀ M_A=M_A F_s. With a_A=⟨M_A,M_A F_s⟩_F, the Frobenius weights in the two parity blocks are

    ||M_A (I±F_s)/2||_F²=(1±a_A)/2.

The blocks have orthogonal input and output spaces, so the largest squared singular value is ≤(1+a_A)/2. The marginal A is common, so E a_A is exactly the affinity of the enriched ordered endpoint laws. The maximal-coupling argument after (2) applies to these masks, since A and the mask reconstruct ordered endpoint coordinates. Therefore E ||M_A||_op² ≤ (1+sqrt(2ε))/2 for ε the RHS of (2) at δ=0. This uses actual conditional amplitudes, without assuming a multiplicity benefit from the number of rows. Neither the amplitude tensor nor its singular values commute with averaging away A.

One can drop **all lift signs** from the unordered record in (2) and (5). More precisely replace the single-pair distance by

    min_(π in S₂) max_(r=1,2) min_(z=±1) |Y_e^r−z X_e^(π(r))|.

This retains only unordered SO(3) pairs in this forest chart at zero tolerance. For δ>0 the endpoint condition can likewise be exact ordered matching in SO(3). In a witness, the first-copy plaquette word approximates either W_p or −W_p depending on the product of the four selected signs. Sum over two choices per face in (4). Equation (3) holds for either sign by the same single-occurrence Haar integral. At δ=0, equality even of the absolute spatial endpoint traces forces the required mask on an undamaged test, as either sign of a trace level is null for the wrong variable. All bounds persist after increasing C. This extension controls arbitrary center relabeling coupled to a link exchange. It still fixes the adjoint forest coordinates, not merely adjoint gauge orbits of the paths.

## Scope, controls, sources

For the critical inference check, a simple finite control is two independent fair endpoint bits X,Y, with extra retained parity A=X+Y modulo two. The physical law of (X,Y) and its Y-flipped version agree, while retaining A makes their common mass zero. There is an exact two-replica version: take two independent continuous iid endpoint pairs (x_i,y_i) and retain A=x₁y₁+x₂y₂. The Y-swapped endpoint law is again identical, but its record differs a.s. since (x₁−x₂)(y₁−y₂)≠0. This explains why (2) cannot be reversed into a physical conclusion. For a massless oscillator at fixed period T the normalized spectrum (1−r)r^j, r=exp(−Tω), gives purity (1−r)/(1+r)→0 as ω→0. For the LP25.4 rare reversible two-state control, λ=exp(−a²), ρ=exp(−1/a²), s=ceil(T/(2a)), the off-diagonal J entries are ρ(1−ρ)(1−λ^s)²/(1+λ^(2s)); actual endpoint marginals tend to fair, so reverse information diverges by the off-diagonal event. Appending either independent factor preserves a failure based on retained unordered records, while changing physical heat. These are tests of logical scope outside Wilson theory.

Local source record at jonathonreilly/qubit-lattice-axiom-framework 433cc2c06d5b30062d169ec7f1f9728d2c9bcacd, research/mass-gap/ym4d-20261215/followup. Read R27-REPLAY.md, bridge27.md lines 5–33, 43–69 and 91–111 (actual law, geometry and local cuts), bridge27-parity.md lines 5–20 (mark algebra), independent27.md lines 7–49 (BL27 vMF and all-degree Fourier bound, following the earlier Simon–Yaffe and Sourav Chatterjee perimeter mechanism credited there), decoded27.md lines 5–54 and decoded27-rotate.md lines 5–24 (KT27 and KT27R.3), lift25-phase.md lines 102–110 (rare control), reading-openai.md lines 5–35 (distinguish shared support from physical weights). Scoped local search also checked the R27 block and vMF arguments. The comparison uses one common pair of genuine circles and the actual weighted overlap. No arithmetic height, multiplicity theorem, extra primary-source verification or independent/formal check. The BR27 gauge disintegration, face minimum, joint-action exponent and conditional-mark argument withstand this same-lineage review. The local induced-cut upper bound excludes interbox faces explicitly. Even if its input is only available at θ=1/4, retuning the exponential Markov denominator from 2A_R to 4A_R in BR27.10 preserves the stated scaling. Its four-body estimate is unconditional after averaging the fields. None of these local bounds implies small global d.

At most seven rows per native face and polynomial finite binary elimination suffice once two actual circles are available. The proof uses no additional full samples, and conditioning on raw root links is analytic. Actual independent field preparation retains the spatial-exponential AL26P burden in the earlier work. The finite diagnostic parity28.py tests mixed orientation, local row probability, geometry, sparse supports, the path-count implication and failure controls. The next open task is a transport changing unordered link pairs with actual joint action/Jacobian control or a direct comparison after eliminating this record. The matched continuum theory, uniqueness and positive physical spectral edge remain open.
