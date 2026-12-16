# Finite mixed-fugacity continuation by bounded exact component collars

R24 (16 December 2026 UTC), same-lineage working estimate. Main object is the actual isotropic SU(2) augmented bit model PT20.1, spatial fugacity z, three mixed cube fugacities all eta, with its own periodic trace and Perron top. Inherited SR22.1–2 and RL21.1–2 (for the separate constant true magnetic-zero spatial-hard model); MS21.5 compares the latter model to the decoded-zero heat. New: real-parameter all-order continuation of the VT23/RC23 local insertion strategy, with bounded logistic observables (not the unbounded raw sign flip), finite component-length truncation of the **derivative of the true normalized heat itself**, and exact multi-collar common-exterior identities. No complex global Taylor radius is assumed. The full model's tail is controlled; an interior decoded-block tail still needs its own relative estimates.

## EC24.1. The local component orbit, valid at every real fugacity

On the dual four-dimensional lattice let D=db be the Eulerian edge set of bad cubes. A fixed finite connected Eulerian edge set A, with size m<K and all periods >=4K+10, has a local filling a_A by primal face bits with d a_A=A. Indeed lift without winding (each cycle has length at most m), then decompose into Eulerian circuits and commute different-coordinate unit steps until opposite steps cancel. Each commuting pair introduces a unit dual square; the coordinate box stays within distance O(K) of the root, and at most m² squares are introduced in total, counted modulo two. Use deterministic tie breaking. This is PT20.4 geometry, not an arbitrary choice of closed global twist.

Let B(A) denote **all** dual edges with an endpoint at a vertex of A. Define the disjoint local events

    C_A = { D intersect B(A) = A }     (A is a full connected component),
    E_A = { D intersect B(A) = empty }.

Let s and q be the numbers of vertical and horizontal edges of A. For any fixed fields U, the involution I_A:b -> b+a_A swaps E_A and C_A, preserving their union and all other defects. Neither the continuous Haar measure nor the common reference bit factors change. In particular this involution **preserves every condition on the adjoint continuous field**, including the full periodic decoded-zero condition (G from F20). In the actual raw path measure, for the absent member of the pair put X_A^0=sum_(f in a_A) (-1)^b_f Re U_f. For the present member use X_A^0=-sum_(f in a_A) (-1)^b_f Re U_f; these agree on the orbit, and |X_A^0|<=|a_A|. The actual present-to-absent weight ratio is exactly

    R_A = z^s eta^q exp(-2 beta X_A^0).                         (EC24.1)

Consequently define

    g_A(U,b) = 1_(E_A union C_A) R_A/(1+R_A),                 (EC24.2)

zero outside the union. This is a finite-radius local function of signed plaquette traces and syndromes, invariant under lift changes. It is everywhere in [0,1], including near rare negative plaquettes. For any orbit-invariant integrable test H, in the actual finite-period law Q (full or decoded),

    E_Q [ H 1_C_A ] = E_Q [ H g_A ].                           (EC24.3)

Proof: pair the two positively weighted configurations at fixed U in the sum over bit paths. Their sum multiplied by the same g_A equals precisely the present weight. No independence or division by a small conditional configuration probability. For a forbidden component at a vanishing fugacity take g_A=0 and both sides zero; otherwise the same pairing works with all hard constraints preserved. Hard-axis endpoints follow also by fixed-cutoff continuity. This is a bounded conditional-expectation replacement, not an approximation of the untamed Gaussian sign-flip moment. It does not itself compare thermal and stationary expectations.

The statement is also exact in the **constant true magnetic-zero, spatial-hard** experiment of RL21.1 at z=0: the horizontal components live in their own single temporal layer and a small component has a spatial dual-square filling in that layer, i.e. one flips only temporal face bits. The spatial signs stay zero, with the exact neutral scalar normalization of RL21.1 unchanged. For z>0 the full joint bit reference of PT20.1 is required.

## EC24.2. Joint conditional collars and bounded real approximation

For finitely many components A_i with disjoint B(A_i) and disjoint filling supports a_{A_i}, each orbit flip preserves every other E/C event and its canonical X^0. On their union-intersection their bit orbit has relative weights product_i R_{A_i}^{x_i} (x_i indicates present). Hence for every subset J,

    E_Q product_(i in J) 1_C_Ai = E_Q product_(i in J) g_Ai.   (EC24.4)

This also holds with tests invariant under those orbit flips. Conditional independence here is only on the common orbit/exterior, NOT unconditionally, and all mixed cumulants of these separated occurrences (on distinct indices) equal those of their bounded collars by the partition-of-indices moment formula. For disjoint vertices but overlapping fills, one may pair only the completely present/absent words using the XOR filling, preserving the void event on the union of the neighborhoods; it yields an exact joint logistic ratio but not a product. If distinct sets A_i share vertices they cannot both be actual components, and no product of conditional odds may be substituted. The genuine continuous/exterior correlations remain even at pairwise large separation.

A second feature concerns the potentially singular real continuation integral_0^1 d eta/eta. For q>=1 put a=|a_A| and, before the union indicator, write g_A=eta^q F_{A,z,eta}(X_A^0) with

    F_(A,z,eta)(x) = z^s exp(-2 beta x)/
                     (1+z^s eta^q exp(-2 beta x)).

Use the natural continuous definition at eta=0. For a>=1, beta>=2 this function is analytic on |Im x|<=pi/(8 beta): the second term of the denominator has nonnegative real part, so the denominator modulus is at least 1. On a Bernstein ellipse for [-a,a] of parameter rho=1+1/[16(a+1)beta], its imaginary semiaxis is at most 1/(16 beta) and real semiaxis at most a+1. Therefore the function's absolute bound is exp(2 beta(a+1)), uniformly z,eta in [0,1]. The Laurent series of F(a(w+w^(-1))/2) and the Cauchy coefficient bound on |w|=rho give a real Chebyshev polynomial p_(A,z,eta) of degree D and uniform error <=2 exp(2 beta(a+1))rho^(-D)/(rho-1). For every prescribed L0>0, and fixed K, there is a uniform degree D=C_(K,L0) ceil(beta²) giving

    |g_A - 1_(E_A union C_A) eta^q p_(A,z,eta)(X_A^0)|
                        <= eta^q exp(-L0 beta).               (EC24.5)

The eta^q factor, deliberately removed before approximation, is necessary to justify integrating this error to eta=0. Coefficients may depend on real fugacities, beta and local shape; this is not a global complex-fugacity series. All fixed shapes have a<=K². Both indicators remain exact local bit functions. Unlike the straight RC23.4 polynomial collar, the unapproximated EC24.2 is a probability, not a positive moment growing like exp(2 beta ell). Neither degree nor pointwise boundedness is a physical IR estimate.

## EC24.3. Uniform finite-eta normalized heat formula for the actual full model

Write Q_(z,eta,u) for the true periodic full bit/Wilson law and Q_(z,eta,infty) for its true stationary law at fixed cutoff, with top lambda_(z,eta). Put M_(z,eta)(u)=Z_(z,eta)(u)/lambda_(z,eta)^u, N=n³, and F the 3N horizontal dual edges of mixed cubes in one time slab. For eta>0, fixed z>0, every factor is positive before integration, so the compact symmetric PSD transfer is positivity improving, with simple actual top. If z=0 use its nonzero allowed slice support on closed b, where the same positivity holds at eta>0. The exact finite trace differentiation inserts the total horizontal syndrome count in the u-slab path; stationarity divides by u. At fixed cutoff the eigenvalue derivative is the Perron pair insertion lambda'= <psi,T' psi>, with unit Perron vector and derivative of crossing cube weights. Thus

    eta d/deta log M_(z,eta)(u)
      = u sum_(f in F) [ Q_(z,eta,u)(f bad) -
                         Q_(z,eta,infty)(f bad) ].             (EC24.6)

The local stationary path law is equivalently the fixed-cutoff P->infinity limit of the periodic law (appropriate powers trace class, unique Perron top). No uniform mixing in the cutoff is assumed. At eta=0, log normalized heat is continuous from the positive real side even if an endpoint top is degenerate, by operator norm continuity and finite trace polynomial.

For each f, the bad event partitions disjointly by the connected component containing f. Let A_K(f) be all connected Eulerian shapes containing f of size m<K, on the common box with periods >=4K+10. Their number is bounded solely in K (at most sum_(m<K) D^m, D=14² from SR22.2). Each has q>=2: a closed Eulerian graph with only one horizontal edge is impossible on periods at least 6, by summing its signed net horizontal displacement over its directed Eulerian circuit. This is true even if large or winding. All full-model sets of m bad edges have true simultaneous mark cost of SR22.2, z^s eta^q v_L^m where L=min(n,u), v_L=C beta^(9/2+63/(2L)) exp(-alpha beta/4), alpha=6-3 sqrt(3). Root-count and sum **all** lengths m>=K for sufficiently large absolute beta so omega_L=D v_L<=1/2. Hence

    Q_(z,eta,u)(f bad with component size>=K)
                       <= 2 eta² omega_L^K.                 (EC24.7)

This uses the joint mark bound, not independence. The event on the left is local (exists connected bad subset of size K containing f); at fixed n,beta,eta take P->infinity in the periodic bound to get the stationary analogue with L=n. If z=0, the true constant zero model of RL21.2 has only horizontal edges, so its own bound is stronger 2 eta^K omega_L^K; still bounded by EC24.7 for K>=2. EC24.6 holds there with its own top.

Combining EC24.3,6,7, integrate along the actual real fugacity path for any 0<=H<=1:

    log M_(z,H)(u) - log M_(z,0)(u)
      = u sum_(f in F) sum_(A in A_K(f))
           integral_0^H ( E_(z,eta,u) g_A
                          - E_(z,eta,infty) g_A ) d eta/eta
        + Rem,
    |Rem| <= 6 N u H² omega_L^K.                             (EC24.8)

The factor 6 arises by adding the two tails each <=2 eta² omega_L^K, multiplying 3Nu, integrating eta d eta. The finite collar integrals converge at zero since actual probabilities obey the simultaneous bound including their positive eta factors (or use g_A<=eta^q exp(2 beta a) at each fixed cutoff). This is all-order real finite-eta continuation and not a global Taylor remainder for the top. It truncates actual connected *components*, regardless of the total number of defects, so the raw pressure can remain extensive as in AF22.5. Arbitrarily many distinct small components, with their actual correlations, are included in the expectation at each eta; replacing them by hard-background expectations is NOT justified.

For n=exp(c beta+o(beta)), u=exp(d beta+o(beta)), fixed c,d>0 choose any fixed integer K>=5 with K alpha/4>3c+d. Then EC24.8 remainder tends to zero absolutely uniformly z,H in [0,1]. Use EC24.5 with L0>3c+d; its integrated approximation error also vanishes (per shape <=2 exp(-L0 beta)/q, fixed finite count per root). Therefore finitely many local bounded logistics, or controlled polynomial/bit collar observables, suffice on this whole real path. Exactly the same statement (with the same exponential quantifiers) holds for the RL21.1 constant true-zero spatial-hard heat, and by MS21.5's **uniform own-normalizer endpoint comparison**, transfers its integrated result to the decoded-zero heat at z=0 up to o(1). It neither asserts a decoded-zero small tail throughout the interior z>0 nor equates full-model heat to fixed magnetic-zero heat there. To compare from hard-all to soft-all in the full model one can instead take a diagonal path z=eta=t and differentiate all four syndrome orientation counts; both mark tail and local logistic formula hold with t^(s+q), giving error <=16 Nu H^K omega_L^K/K by the same integral (4N roots per slice, two tails 2t^K omega_L^K). No continuum limit is interchanged with the fixed-cutoff Perron limit.

## EC24.4. What remains for the individual decoded interior and cost of sampling

At every z>0, eta>0 the same simple-top derivative identity and the exact EC24.1–5 hold in actual B_z(eta)=G T_(z,eta) G law, since the bit permutation preserves the entire G event. For the truncation, however, the **full** tail bound gives only 2 eta² omega_L^K/p_(G,u) at finite period, p_(G,u)=Tr B^u/Z. One cannot take P->infinity in that lower ratio when r_B<lambda; no uniform stationary compressed tail is proved. At z=0 use separate RL21/MS21 argument above, rather than assuming the quotient at arbitrary P. The interior needs a genuinely within-decoded mark estimate or other stationary comparison. This denominator problem is inherited from LG21.5; the local orbit identities themselves have no such loss.

The finite-temperature versus stationary collar difference still has to be summably small, e.g. for each fixed shape a sufficient but unproved form is

    |E_(z,eta,u) g_A-E_(z,eta,infty) g_A|
                <= eta^q C_K beta^p exp(-a0 beta) n^-4,
                a0>0, u/n in a compact positive interval,

or its signed averaged analogue after integration, with physically appropriate matched continuum input. A proof only at eta=0 of the second-order coefficient does not yield this. Indeed append a positive common scalar factor (1+h eta²)^N to every crossing of the AL22.1 local spin countermodel (a product of common tied length-two fugacity slots; not Wilson geometry). It cancels exactly from true normalized heat at every eta, and that model's first nonconstant non-scalar term has degree four. Thus its **normalized second-order coefficient is zero at every cutoff**, but AL22.2 retains hard-to-soft heat ratio tending to 1/2. Even zero EC24.8 connected integral would not imply a physical edge: tensor a sign-trivial scalar oscillator with lattice energy n^(-2), e.g. the regulated Gaussian zero-mode of VT23.4, onto both true transfers. All collar means and log-normalized heat differences for fugacity changes are unaffected, yet its own positive thermal factor (1-exp(-u/n²))^(-1) diverges and physical energy n times lattice energy tends to zero when u/n is bounded.

Here is a cost check for independent experiments. For an elementary dual square containing a horizontal edge, a_A is one primal face and R_A>=z^s eta^q exp(-2 beta)=:r_* (s+q=4). The probability of E_A in the full model is >=1-|B(A)|v_L by SR22.2 and union bound; thus by the actual pairing P(C_A)>= [r_* /(1+r_*)](1-|B(A)|v_L). Conversely it obeys SR22.2's absolute rarity bound, hence P(C_A)->0 uniformly z,eta. A raw indicator estimator averaged over k independent complete periodic experiments has exact variance p_A(1-p_A)/k; to resolve the mean at RMS tolerance epsilon/(Nu) it needs k>=c (Nu)^2 z^s eta^q exp(-2 beta)/epsilon² for positive z,eta at large beta. The same passes at fixed-cutoff stationary limit in the full model. For the bounded collar, E g_A=p_A and 0<=g_A<=1, so variance <=p_A(1-p_A) and in fact

    Var(1_C_A) - Var(g_A) = E[g_A(1-g_A)].

This is conditional Rao–Blackwell improvement, not a lower bound for its variance or for arbitrary algorithms. For a difference of fully normalized ensembles sampled independently the per-replica variances add, with no free independent sampling of the uN overlapping placements or of the 2^r paired bit words. EC24.4 gives an exact common-exterior identity for those words, preserving all unconditional correlations. No cost is removed merely by invoking a tensor or period count.

Sources: searched main at 8b11ae2bb95e641494fe75ed83d108ee712fa3a9 for defect-component fugacity logistic and open PRs for defect component fugacity; no matches. Branch prior digest: PT20.4 already truncates full partition large-component tails with a large common-period probe, AF22 gives sharp raw activation, MS21 gives sector normalization on z=0, RC23 integrates the leading full sign-flip Wilson tube. EC24 concerns the true finite-fugacity derivative directly and does not redo PT20.4 partition replacement; EC24.2–5 give new bounded orbit integration including joint connected moments. Distinct saved OpenAI primary reading pin d8a83e... (Euclidean intro 12–118, arithmetic 432–520/6991–7084, adelic 368–459, simultaneous 683–864, Dedekind 5813–5876, see CB23/TC23) and separately Alpöge November remark.pdf p.1,p.3,p.4 plus December collaborative source/verification/module mirror record in ALP23/R23-REPLAY are reused here. Common-exterior comparison, local phase-space filling and weighted repeated periods are **explicit Wilson** calculations, not adelic norm-height or automorphic multiplicity theorems. No new primary retrieval or archive/Lean verification by this worker; source mirror caveats remain. Reproducible finite [diagnostic](eta24.py) checks exact paired orbit normalization, cumulants, root derivative counting, wrong fugacity-cost control and endpoint cancellation variant. No independent proof verification.

Next: establish actual EC24.8 local connected collar estimates uniformly over real eta, paying near-empty geometry and global continuous-sector correlations; for the interior decoded block separately prove strong within-block large-component control. Do not retarget the failed full-cutoff Taylor radius or naive absolute rare-event suppression. A genuine nontrivial matched construction, unique physical vacuum and positive physical vacuum-complement edge remain open, even for SU(2); general compact simple group problem separate.
