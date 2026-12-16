# Independent local-inclusion replicas: hard-end kinetic law rate globally through softening

R21 same-lineage complement to [replica21](replica21.md). Conditional on its actual simultaneous softened cube occurrence RL21.2, on H17.1 and the Wilson orientation moment folds. This is a genuinely uniform charge-law bound at all temporal softening parameters, improving R20 RE20.3-4 also for arbitrary growing local regions. It does not remove the extensive factor from an actual scalar normalized heat estimate, nor settle the constrained-to-unrestricted adjoint comparison.

## RG21.1. Connected colored unions, charging multiplicity not only support

Use n>=5, P>=4, 0<eta<1, v=v_{beta,min(n,P)} as in RL21.2. A one-layer actual cube word w is an Eulerian dual-edge set. Every nonempty connected component has length>=4. Let R be any deterministic subset of the layer faces (dual edges), k=|R|, with no shape or separation constraint. The lifted actual kinetic parity probability on R and its biased independent reference have exact chi-square identity RL21.4, using two **independent whole actual period-P experiments**:

    1 + chi² = sum_{A subset R} x^|A| P(A subset w)^2, x=eta^(-2)-1 >=0.

For each nonempty A, if A is contained in w, retain the full connected components of w meeting A and discard all others. Their union W satisfies A subset W and every connected component of W meets A. Let C(A) be all possible such retained unions, finite, relaxing exactness or winding restrictions for an upper bound but retaining each component Eulerian. By the actual local bound RL21.2, not a ratio to a defect-free background,

    P(A subset w) <= sum_{W in C(A)} P(W subset w) <= sum_{W in C(A)} (eta v)^|W|.

Square by taking separate candidate unions W,W' for the two independent experiments. All terms are nonnegative, allowing exchange of sums over A,W,W'. Each connected component gamma of W union W' (adjacency at dual vertices, not only common edge) has **both colors**: every mono-color connected component retained in W or W' meets A, and A is a subset of both words. In particular gamma contains an overlap edge in A subset R. The restriction W∩gamma is a union of whole Eulerian components of W, and the same is true of W'∩gamma, so both have at least four edges. With m_gamma the number of distinct edges in gamma and s_gamma=|W∩gamma|+|W'∩gamma| the edge multiplicity (shared edges counted twice),

    m_gamma <= s_gamma <= 2 m_gamma,  s_gamma >=8.

For each candidate (W,W') after sum exchange, relax the requirement that A meet every *individual* mono-color component but keep A nonempty within each union component. Put I_gamma= R intersect W intersect W' intersect gamma. Then the sum of x^|A| over allowed A is at most the product over union components of [(1+x)^|I_gamma|-1]; a component with I empty contributes zero and can be omitted from the enumerator. Combining each factor with the inclusion price,

    (eta v)^s_gamma [(1+x)^|I_gamma| -1]
     = v^s_gamma eta^(s_gamma-2|I_gamma|) (1-eta^(2|I_gamma|))
     <= s_gamma (1-eta²) v^s_gamma.                                              (RG21.1)

The exponent of eta is nonnegative since each edge in I is charged twice. This is a local overlap cancellation, not a loss of a normalization constant to the whole spatial-volume pressure.

Now count each possible colored connected support gamma rooted at an overlap edge in R. There are at most k choices of root, at most D^m rooted connected supports of size m, and at most 3^m color labels per support (first-only, second-only, shared). Multiplicity s is determined by a coloring, with m<=s<=2m and s>=8. Consequently the sum of all positive activities in RG21.1 is at most C k (1-eta²) sum_{s>=8} s (C'v)^s <= C'' k (1-eta²) v^8 for v sufficiently small. For any admissible pair W,W', its connected union components are vertex-disjoint colored supports, and these define the pair uniquely; summing without their mutual exclusion only increases the nonnegative sum. With the empty family term 1 from A empty, this gives at most the finite product over all such supports of (1+activity)<=exp(sum activity). No factorial from ordering components is needed, no independence of the activated actual components is assumed. Thus

    log(1 + chi²(nu_lift,R || rho_prod,R)) <= C |R| (1-eta²) v^8.                 (RG21.2)

This replaces the fixed-k binomial envelope RL21.5 by an entropy price proportional to any deterministic region size, even if growing with n or containing widely separated pieces. The appearance of v^8 rather than v^4 is due to **two** nonempty length-four-or-longer color words in every connected union, not a claim that their *distinct* union has eight edges (they may coincide). It is valid in particular for R the whole layer. In R20 the local inclusion probabilities of the actual deformed word were not yet known; the whole-period Hölder approach had to charge all single-color words even away from the marked overlap, giving t^4 max(eta,t)^4. This argument uses RL21.2 precisely to avoid paying them.

## RG21.2. Actual thermal versus actual Perron, arbitrary local and global charge tests

The relative entropy to the common product reference on R is <=log(1+chi²) by Jensen. Pass P->infinity at each fixed n,beta,eta, before varying n: finiteness of the charge and word spaces and simplicity/compactness of the actual Perron transfer give the stationary law as in SE20.2. The bounds now use v_{beta,n}; reference is exactly the same for period u and stationary. For the two actual lifted marginal laws, Pinsker and the triangle through the common reference, or Bernoulli product sequential maximal coupling (HE20.3), give respectively

    TV(nu_{u,lift,R},nu_{0,lift,R}) <= min(1,C sqrt{|R|(1-eta²)} v_{beta,min(n,u)}^4),
    W1_Ham(nu_{u,lift,R},nu_{0,lift,R}) <= C |R| sqrt{1-eta²} v_{beta,min(n,u)}^4. (RG21.3)

For any deterministic spatial edge set E0, choose R the union of its incident faces, |R|<=4|E0|. The restricted d^T map on these faces determines exactly the actual parity q on E0. Project both couplings: TV cannot increase and changing one face bit changes at most four edge parities. In particular the full actual kinetic Hamming discrepancy satisfies

    W1_Ham(nu_{u,lambda},nu_{0,lambda}) <= C N sqrt{1-eta²} v_{beta,min(n,u)}^4,    (RG21.4)

throughout finite softening, with v=C beta^(9/2+63/(2 min(n,u))) exp[-(6-3sqrt(3))beta/4]. This has the hard-end exponential order exp[-(6-3sqrt(3))beta] for every eta, including fixed eta away from zero, and slightly greater finite-short-period polynomial cost than HE20.3. Near eta=1 it tends to zero, consistent with the point-mass q=0 endpoint; local lift at eta=1 is likewise the point mass all face bits zero (conditional reference supported there). At eta->0 we pass at fixed cutoff, where the reference becomes uniform and all parity probabilities are continuous (positive simple top and normalized trace finite; fiber reference law also continuous near eta=0). Thus RG21.3-4 include hard eta=0 by limit; there HE20.3 already has the slightly sharper finite-period polynomial. For eta=1 the kinetic discrepancy is zero directly, no division by zero reference mass needed.

On η<=η_* the D20.6 actual normalized derivative bound becomes C u N eta^4 sqrt{1-eta²} v^4. Integrating pays C u N (ηv)^4; this is **not** numerically better than SE20.1 direct positive-pressure subtraction (which has t^4 instead of v^4 and is available throughout eta). New content is the law control on all charge Lipschitz tests and arbitrary regional marginals. It still permits substantial thermal-minus-Perron differences for sums of extensively many local observables when uN v^4 is large, as at the hypothesized one-loop scale. This does not prove a gap or any nontrivial matched physical reconstruction. In particular no multiplication by an assumed independent block count is legitimate.

The exact independent-experiment overlap and nonnegative weighted character reduction are motivated separately by the same OpenAI and Alpöge source readings and pinned limitations as replica21.md (no new primary source claim). The finite [diagnostic](replica21-global.py) checks exact candidate enumeration/reordering and overlap multiplicity factors on overlapping Eulerian loops and explicit numerical entropy inequalities, not the infinite lattice statement. A trivial-parity massless tensor factor preserves all these inequalities and fails the physical heat test. A model with a weak local bias but a shared slow continuous background can retain extensive pressure sensitivity (audit21 gives a signed-history-cost control); no generic deduction of temporal mixing from these local estimates. Remaining obligation: obtain actual connected local thermal-versus-ground insertion bounds, not just common reference marginals; compare decoded zero-class normalized transfer through the other fugacity deformation; and separately establish coupled continuous heat and matched noncontact observables. Same-lineage working argument only; general compact simple group extension not addressed.
