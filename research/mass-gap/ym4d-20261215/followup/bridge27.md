# Nonlinear replica cluster transport, raw gauge obstruction and true growing-block time cuts

R27, 16 December 2026 UTC, OpenAI GPT-6.2 same-lineage working deduction. Actual **ordinary** isotropic Wilson circles, probability Haar, no heat or continuum premise. This gives a different nonlinear transport from RQ26-bridge (conditional Gaussian recentering): the augmentation has the exact true normalization and permits volume-preserving swaps with zero action/Jacobian cost on compatible clusters. A high-density estimate falsifies this route in the original raw gauge coordinates. In deterministic spacetime forest gauge one can get genuine all-unmarked time cuts inside growing induced spatial blocks at subphysical horizons, conditional only on the inherited ordinary S19.3 fractional marked-face estimate. Interblock active paths are not controlled: no global passing heat/gap seed. This does not presume the arithmetic or theta-lift statements transfer.

## BR27.1. Exact normalized two-circle auxiliary cluster transport

Take spatial n>=6, N=n^3, temporal period 2s>=4 integer, and two independent, actual ordinary Wilson circles X^(1), X^(2). All links, including temporal, are retained. A deterministic forest gauge will be allowed below; first work in raw probability-Haar variables. For an edge pair u_e=(u_e^1,u_e^2), its binary flip interchanges the two coordinates. For a face p write

    w_p(u)=exp[-beta(h(U_p^1)+h(U_p^2))],
    m_p(u)=min_(sigma in {0,1}^E(p)) w_p(sigma u)>0,

where E(p) is its variable-link support (up to four distinct links), and sigma flips the edge pairs on that support. Then m_p is invariant under every supported flip, and w_p under the simultaneous flip of every supported edge (interchanges the two plaquette products, including inverses). Thus

    w_p=m_p+(w_p-m_p),

both terms nonnegative. Introduce one mark b_p in {0,1} with unnormalized term m_p for b_p=0 and w_p-m_p for b_p=1. Sum over marks: exactly the original two-copy action and precisely the denominator Z_W(2s)^2. Conditional on the two independently sampled whole circles, marks are independently drawn with

    P(b_p=0 | u)=m_p(u)/w_p(u).                         (BR27.1)

No independent Wilson samples are created by these marks. Call b_p=1 active. Build a graph on variable links, joining all members of each active support E(p). Given b, simultaneous flips on any union of connected components preserve the augmented density: active terms see a complete interchange or none, and inactive terms are invariant under every flip. Such an involution, even chosen as an arbitrary measurable function of b alone, preserves the product reference Haar (and the mark counting measure), with no transport Jacobian charge. In particular this is exact at strong or weak coupling, no chart or small-field discard.

Let L_0,L_s be the sets of spatial variable links at opposite times. Let D be the event some active component meets both L_0 and L_s. When D fails, flip exactly the components meeting L_s (including isolated variables), none meeting L_0. On D leave everything unchanged. This is an augmented, reference-preserving involution, keeping b fixed and preserving its normalized law, which on D^c realizes the exact full endpoint swap Y_1<->Y_2 without moving X_1,X_2. The construction is on hidden path variables as well as endpoint variables and is not a presumed equality of conditional bridge laws.

Project the true two-copy law to opposite endpoints: P=J tensor J as in L25/LP25 with J=T^s(x,y)^2 dx dy /Tr T^(2s), Q the Y-swapped law. Coupling Q's swapped endpoint of the original sample with P's endpoint of its augmented involuted sample gives

    TV(P,Q) <= P_aug(D),
    p_2 = Aff(P,Q) = E_P W >= 1-P_aug(D),               (BR27.2)

using sqrt(pq)>=min(p,q) and the exact L25.1 affinity identity. Hence for normalized heat eigenvalues c_0>=c_1>=... (sum 1), p_2<=c_0 and c_1<=1-c_0 give c_1/c_0 <= d/(1-d) if P_aug(D)<=d<1. A uniform d<1/2 at a true common physical period 2sa bounded above gives a direct positive cutoff spectral edge, with no separate bounded-heat premise. Reverse endpoint KL is also bounded if d is small enough: L25.3's uniform endpoint derivative bound gives |log W|<=6 pi beta N for two copies (ordinary, s>=2); using D(P||Q)+D(Q||P)=int(p-q) log(p/q), the symmetry under exchanging Y and ||p-q||_1=2 TV yields

    2 (I_plus+I_minus) = D(P||Q) <= 12 pi beta N d.      (BR27.3)

Here log(p/q)=-2 log W and the symmetry halves the Jeffreys divergence. This is an upper bound on the actual normalized reverse endpoint information, not an equality or a bound on the augmented conditional remainder. The cluster method would thus solve the harder connected comparison if a true no-spanning estimate were available at matched physical times. The next result shows why raw coordinates cannot do it.

## BR27.2. Active crossing in raw gauge at large beta

Use precisely the inherited fractional ordinary S19.3 (sharpen19, after formula S19.3): for any deterministic set S of distinct native faces,

    E_W exp[(beta/2) sum_S h(U_p)] <= K^|S|,

with K independent of all sides >=4 and beta>=2. The rest of this section is conditional on that working lemma; no new independent proof of its fold. For both replicas the corresponding moment is K^(2|S|), because complete circles were independently drawn.

At a fixed face p choose 3 of its 4 edges forming a spanning tree of its four distinct vertices. Let w_{p,e} be the product weight after that single-edge pair flip, and U'_p(e) the resulting holonomy in replica 1. Write H_p=h(U_p^1)+h(U_p^2). Since m_p/w_p<=1 and <=w_{p,e}/w_p for each e, take the square root of the geometric mean of these three upper bounds to obtain pointwise

    m_p/w_p <= exp(beta H_p/2) prod_(e in tree) exp[-beta h(U'_p(e))/6].   (BR27.4)

The other mixed holonomy cost is nonnegative and was dropped. For a collection S of vertex-disjoint faces independently randomize replica 2 gauge at all vertices with fresh Haar. This leaves its **complete normalized Wilson law** unchanged, and H_p unchanged pathwise. Conditional on both starting fields, the replica 2 transformed link values on the union of the chosen local trees are independent Haar: integrate a root gauge and successively each child gauge, a triangular Haar change of variables. This works for either edge orientation. The replica 1 mixed holonomy U'_p(e) is a product with only this one new Haar (or inverse) factor and fixed others, so these 3|S| mixed holonomies are independent Haar conditional on the starting fields. This is a calculation over auxiliary gauge seeds, not independent original plaquettes. Apply (BR27.4), integrate those seeds, then S19.3. With c_t=int_SU2 exp(-t h(q)) dq,

    P_aug(all p in S inactive) <= [K² c_(beta/6)^3]^|S| <= q_beta^|S|,
    q_beta = min(1, C K² beta^(-9/2)).                  (BR27.5)

For the last bound use h(q)=1-cos(theta), density (2/pi)sin²(theta) on [0,pi], h>=2 theta²/pi² and sin²(theta)<=theta², giving c_t<=C t^(-3/2). No face conditional independence under the physical measure; conditional independence of the auxiliary marks in (BR27.1) plus Haar tree integration suffice.

Restrict to a nonwinding rectangular sheet of spatial-coordinate x temporal plaquettes, fixed transverse coordinates, w columns (1<=w<=n-1), s rows between 0 and s. Each horizontally or vertically nearest-neighbor pair of active sites (faces) shares a variable link. An active bottom-to-top nearest-neighbor path connects L_0 to L_s. If none exists, there is a left-to-right *-connected path (diagonals allowed) of inactive cells of length ell>=w, which can be chosen self-avoiding. This usual finite rectangular site duality follows by surrounding the open cells accessible from a fictitious full open bottom row by their edge boundary: since the top row is not reached, the upper boundary traverses from left to right, with successive closed cells adjacent by an edge or corner. If the reachable set is empty above the fictitious row the first row itself is the closed crossing. Corners and holes may be resolved by always following the boundary on the exterior reached side; deleting loops gives the self-avoiding path. The finite diagnostic independently exhausts small rectangles for this duality.

For any chosen self-avoiding path of ell cells, one of the four coordinate parity classes has >=ell/4 faces. These faces have disjoint vertices (there is no wrap in this sheet). Thus (BR27.5) bounds the probability all path cells inactive by q_beta^(ell/4). There are at most s starting cells and <=8^(ell-1) choices of a path of ell cells. Consequently for q_beta^(1/4)*8<1,

    P_aug(D^c) <= s sum_(ell>=w) [8 q_beta^(1/4)]^ell
       = s [8 q_beta^(1/4)]^w / [1-8 q_beta^(1/4)].     (BR27.6)

In particular if n>=w+1, s<=exp(D_0 beta) for any fixed D_0, and w>=ceil(C_0 beta/log beta) for C_0>8D_0/9 (with C_0>0 if D_0=0), this tends to zero exponentially (strict inequality in rate). Indeed log[8 q^(1/4)]=-(9/8)log beta+O(1). **Raw gauge path cluster transport therefore fails to supply a passing BR27.2 no-spanning bound even when every true native plaquette has the small-action simultaneous moment.** The inequality does not prove the true reverse KL diverges: it rules out this exact raw mark/no-spanning mechanism. It is not a failure of the actual L25 integrated bridge comparison. The obstruction is an auxiliary gauge randomness penalty, not a physical IR effect.

## BR27.3. Exact spacetime forest repair and local induced block time cuts

Gauge-fix any deterministic spanning forest of the full four-dimensional graph by choosing identity gauge at each root and tree-path products to the vertices. The change to tree variables (equivalently nonroot vertex gauge values) and all gauge-transformed nontree links is triangular Haar: first choose the independent tree link variables, then conditional on them rotate each remaining independent Haar link by its fixed left/right gauges. Every plaquette action is unchanged. Thus under the actual Wilson probability the tree gauge variables factor out as independent Haar, and the nontree-variable law has exactly the original partition normalizer with tree links set to identity. For an endpoint spatial orbit [x] under its whole-slice gauge action, this gauge map preserves [x] pathwise even if some tree gauge depends on other times.

The endpoints in L25 have separately gauge-invariant density with respect to product spatial Haar. For the projection to endpoint gauge orbits, both P and Q have a likelihood ratio constant on every orbit fiber; their conditional Haar-fiber measures given orbit coordinates agree. Thus Hellinger and KL are unchanged under this projection (disintegrate the common reference), and a full endpoint swap on gauge-fixed nontree variables realizes the needed swap of orbit coordinates. Apply BR27.1 and the BR27.2/3 criterion in these coordinates with E(p) only the nontree links of p. This exact gauge use needs no field-dependent soft-gauge Jacobian and no equality of raw gauge coordinates.

Partition the spatial lattice into disjoint nonwinding coordinate boxes B with integral side lengths <=R, R>=2, each with a root at its minimal corner. In each box at each time choose the oriented coordinate-ordered axial path from root to v, a deterministic tree (every path prefix is another such path), and connect the roots of that box through all time crossings except the closing seam. These form a forest. At time t, the actual gauge-fixed value of an internal spatial edge has h equal to the h of its loop consisting of root paths and that adjacent spatial edge (common root-to-time path merely conjugates). To fill this loop commute the single last unit step past at most two segments of length <=R-1 in the axial order, and cancel collinear segments. This uses at most 2R unit spatial plaquettes within B at t (or t+1). For an internal temporal link through t->t+1 away from the closing seam, the local loop goes out along the axial path, crosses time, returns along the other axial path, and back on the root temporal link. It fills by a strip of at most 3R unit mixed plaquettes along that path. This holds at every time on the cut circle including t=0, without any smallness or independence assumptions. For any such link e and either replica, using unitarity, triangle inequality for chord |1-q|, and h(q)=|1-q|²/2,

    h(u'_e) <= m_e sum_(f in its filling) h(U_f),  m_e<=3R.               (BR27.7)

Native filling plaquettes are the original true Wilson plaquettes; conjugations and orientations do not change h. For fixed chosen time layer t, let F_t(B) be all temporal faces through t,t+1 wholly within the spatial box, i.e. spanning its internal spatial edges. At any flip pattern on a face p in F_t(B), the two mixed plaquette actions obey

    H_p^mixed <= 4 sum_(e in p) [h(u'_e^1)+h(u'_e^2)].

Indeed for each copy use squared chord triangle on at most four quaternion factors; across the two copies every edge pair's values occur exactly once (inverses same h). Tree edges equal identity. Put

    Z_t(B)=4 beta sum_(p in F_t(B)) sum_(e in p) [h(u'_e^1)+h(u'_e^2)].

Since w_p<=1, (BR27.1) gives for fixed fields

    P_aug(all F_t(B) inactive | u) >= exp[-Z_t(B)].      (BR27.8)

Via BR27.7, Z_t <= beta sum_f a_f h(U_f) over native faces of both replicas in B at t,t+1 or the mixed layer, with integer coefficients a_f>=0 obeying

    total a_f <= C_2 R^5;    max a_f <= C_1 R^4.          (BR27.9)

To see this explicitly, at most 3R^3 temporal faces have 4 links each, each occurring in 2 replicas. Each link contributes coefficients from its <=3R fill of size at most 3R, multiplied by 4. Thus total <=4*3R^3*4*2*(3R)^2 <=864 R^5, max <=4*3R^3*4*2*(3R)<=288 R^4 (same bound if a face occurs once per fill, as these axial strips/rectangles can be chosen without repetition; allow absolute constants to include two commuting rectangles if needed). Edge/face tree link zero terms can be dropped.

Weighted extension of S19.3: for weights 0<=w_f<=1, log E exp[(beta/2)sum w_f h_f] <=(log K) sum w_f. To prove, express a weight vector as convex combination of its {0,1} vertices (e.g. use product Bernoulli probabilities with means w), and use convexity of log mgf by Hölder and the deterministic-set bound. For both independent fields together the same holds separately and multiply; **this interpolation introduces no independent native field**. For j different layer indices separated by >=2, avoiding the closing seam, their native filling faces are disjoint. Thus for any selected r such layers the same weights divided by A_R=C_1 R^4 apply jointly, and

    P(Z_t(B)>C_3 R^5 at all r specified layers)
       <= exp[-r R (C_3/2 - C_2 log K)/C_1] <= 16^(-r),                 (BR27.10)

choosing absolute C_3 sufficiently large depending only on the inherited K, all R>=2. This is Markov on exp(sum Z/(2 A_R)), not a conditional Gibbs mixing claim. On a given good layer Z<=C_3 R^5 the true conditional mark cut probability is >=b_R=exp(-C_3 R^5). Conditional on both complete fields the seeds for different layers are independent, even though good-layer indicators are not. Of any even M such deterministic candidate layers in an arc, a union over M/2 specified bad layers costs <=2^M 16^(-M/2)=2^(-M). Therefore

    P_aug(no all-inactive internal cut among M candidates)
        <= 2^(-M)+exp[-M b_R/2] = delta_R(M).            (BR27.11)

In the induced active graph using only faces wholly in B, all-inactive F_t(B) disconnects links strictly before/after that layer in the cut temporal direction: spatial plaquettes do not cross time, temporal link variables participate only in faces of their own crossing layer, and all crossing faces inactive. On the circle choose a cut in each of the two half-arcs 0->s and s->2s->0 (avoid closing seam). Then there is no induced-block path from time 0 to s, with failure <=2 delta_R(M). With s>=2M+2, such deterministic candidate sets of M layers separated by >=2 exist on both arcs. Union across all spatial boxes costs at most 2 N delta_R(M). No spanning tree gauge is assumed smooth or globally aligned, and no boundary-exterior conditional mark comparison is used.

For any fixed Q,C>0 and n<=exp(C beta), take R=floor((D log beta)^(1/5))>=2 for any fixed D>0 and M the least even integer >=2 exp(C_3 R^5) (Q+3C+2) beta. This is polynomial in beta, and 2N delta_R(M)=O(exp(-Q beta)). More generally R=floor(beta^alpha) with fixed 0<alpha<1/5 gives subexponential M=exp(O(beta^(5 alpha)))poly(beta), so on any physical trajectory with s exponentially large in beta the growing block cuts fit. At R proportional to beta^(1/5) a sufficiently small prefactor also fits a specified positive time exponent. Exact finite inequalities do not assume a matching trajectory. These are **true actual two-circle induced-block** cut estimates, not the bounded interacting line erasure of CP26; they have a component path interpretation and use the full nonlinear quaternion action plus a reference-preserving forest gauge.

The marked graph of the original Wilson law includes all faces between different boxes. These may connect both endpoints through indispensable excursions out of a block. One cannot omit them in BR27.2: it is possible for every induced block to be disconnected at its own time cuts while the union with interblock faces has a long connecting component. In an arbitrary path graph of two columns, alternating horizontal connections bypass two staggered cuts in the columns, even if neither column alone connects bottom to top. This is an exact combinatorial control in the diagnostic. No assertion of effective interblock decoupling follows from BR27.11. For comparison, a stitching attempt flipping each box on its own interval between successful cuts can preserve all marked intra-box factors, but the interbox faces cost up to 4 beta per touched face and selected cut displacement may span O(M) time layers. The worst charge is O(beta N M/R) for regular boxes (plus failures); M grows exponentially in R^5, so this crude stitching does not improve the extensive actual RQ26 upper bound. That is a failed budget estimate, not an obstruction theorem for all interface surgeries.

## Controls, sources and next obligation

In BR27.1 marks are exact finite per-replica auxiliary operations: evaluate at most 2^4 weights per face, O(Ns) operations plus finite graph connectivity, after two true independently generated Wilson circles. They have no additional partition estimate, no sample multiplication. Exact iid circle generation is paid separately by the spatial-exponential AL26/AL26P oracle (ideal arithmetic); Gibbs samples within one path are not independent. This borrows the distinct saved OpenAI tensor simultaneous comparison and Alpöge common-period averaging agendas in R26-REPLAY and reading-openai/reading-alpoge, with actual normalization and one shared field for all local constraints. No new external theorem used and no additional primary retrieval by this lane. The December collaborative unofficial mirror and original remark remain separate; no mirror identity or local Lean check claimed.

Massless falsifier for inferring global gap from induced-block cuts alone: append an independent collective harmonic oscillator factor of frequency omega->0 to any array with exactly fresh independent short-window hidden variables. All induced hidden-block cuts/swap coordinates can be perfect. At period 2sa=T fixed the normalized oscillator eigenvalues are (1-rho)rho^j, rho=exp(-T omega), so actual p2=(1-rho)/(1+rho)->0 and no positive physical edge. Likewise the LP25 rare two-state transfer with lambda=exp(-a²) and stationary rare probability exp(-1/a²) has actual I_minus diverging at fixed T, despite perfect local hidden erasure. Neither example is microscopic Wilson; they disprove inferences based on local cut success ignoring the retained full physical orbit. The finite diagnostic bridge27.py tests normalized mark cancellation, exact flip invariance, finite rectangular site duality, quaternion forest/mixed-action bounds, noncommensurate cut interface obstruction and the massless/rare normalization. No proof verification implied.

Next concrete obligation: choose the exact forest decomposition/corrected swap orbit so that switched frontier interblock marks admit a controlled simultaneous probability or action/Jacobian cancellation at physical block scale, including the many boundary gauge variables. The raw gauge obstruction (BR27.6) forbids extrapolation from naive replica marks; valid one-box cuts (BR27.11) supply a growing-block mechanism but not this collective step. Alternatively bound actual retained heat independently. Neither matched isotropic SU(2) continuum existence, unique vacuum nor the strictly positive physical edge is proved. Full compact simple groups distinct.
