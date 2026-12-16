# Entire-color short-window erasure via actual inhomogeneous Wilson temporal lines (TL25)

16 December 2026 UTC, R25 lead, same-lineage working result. This is a different collective comparison from CP24: it conditions on a short **time window** of the complement, not on a single spatial exterior at the center. It can erase an extensive independent spatial-link color at once, in operator norm on every physically bounded energy band in a specified trajectory, without a per-link acceptance price. It is not a proof of homogeneous gap or matching.

## TL25.1. Exact finite segment and arbitrary exterior

Use CF22's actual isotropic unprojected transfer T, unit Perron vector phi, r and stationary reversible PSD Markov operator P in pi=phi^2 dx. Restrict physical states to simultaneous gauge and flat-center invariant subspace (phi and r unchanged). All spatial periods >=4, beta>0. On a finite integer time segment [a,b] the stationary path density is exactly

    r^{-(b-a)} phi(x_a) phi(x_b) prod_{t=a}^{b-1} T(x_t,x_{t+1}).

Choose any deterministic subset I of k spatial links such that no spatial plaquette contains two members. A fixed greedy coloring of the spatial link conflict graph gives a bounded number of such classes, each potentially order n^3 (each link is in four faces, so degree <=12 and 13 colors suffice). Condition on every non-I link in this segment and on I coordinates at both endpoints. The phi factors and endpoint half spatial actions are fixed. Each remaining spatial plaquette contains at most one free link. Thus the conditional law on the I interior coordinates factors into k **conditionally independent full temporal chains**, each on S^3 with arbitrary time-varying linear fields from the four outside spatial staples. Dropping fixed factors, each line has density

    prod_{t=a}^{b-1} exp(beta v_t dot v_{t+1}) prod_{a<t<b} exp(beta A_t dot v_t),

with |A_t|<=4 and fixed endpoints. Haar probability is the reference; no temporal link gauge fixing at finite period is required for this stationary segment identity. The temporal-gauge transfer is exactly CF22, whose restriction is physical. The exterior may be arbitrarily atypical and k may be extensive. The following bounds even allow arbitrary positive unary weights; they do not assert independence of the unconditioned lines.

## TL25.2. Uniform conditional maximal correlation in one line

For an arbitrary positive unary weighting from the future, the one-step forward kernel has the form

    K(v,dw)= exp(beta v dot w) g(w) dw / int exp(beta v dot q) g(q)dq,

with g positive. For two input rows the max/min likelihood ratio range is at most exp(4 beta), since the oscillation of beta (v-v') dot w is at most 4 beta. If two probabilities have likelihood ratio R in [l,h], E R=1 and h/l<=D, their total variation is <=(sqrt(D)-1)/(sqrt(D)+1). Indeed convexity of |R-1| gives TV <= (h-1)(1-l)/(h-l), and maximizing with h=D l over l in [1/D,1] gives l=1/sqrt(D). Consequently the row total variation coefficient is <=delta=tanh(beta). The reverse conditional kernel has the same structure, now with a unary weighting from the past, hence the same bound. These statements hold for every fixed exterior and endpoints, on interior adjacent times.

To pass to L2 use the actual adjacent pair marginals mu,nu. K from L2(nu) to L2(mu) and its true reverse K* are contractions preserving constants; K*K is compact positive self-adjoint at this fixed finite line, by the strictly positive continuous pair kernel on compact S^3 and positive smooth marginals. (All unary weights here are finite integrals of smooth positive kernels.) On a centered nonzero eigenspace of K*K with eigenvalue lambda>0 the eigenfunction has a continuous version, since the kernel is smoothing. For a real eigenfunction its oscillation is nonzero, and the oscillation contraction for a probability kernel is exactly bounded by its row TV coefficient. Thus

    lambda osc(f) = osc(K*K f) <= delta^2 osc(f).

Real eigenfunctions suffice since the kernels are real. It follows by compact spectral calculus that the centered L2 operator norm of K is <=delta. For endpoints at times 0,u in the interior, the conditional line is Markov (by the displayed nearest-neighbor law), hence the corresponding operator norm <=delta^u between its actual time marginals. For each of the k lines use this estimate on its own actual normalized pair law. The product conditional pair operator has centered norm <=delta^u too: decompose each one-line space into constants plus its centered complement and tensor these orthogonal decompositions. Every nonconstant sector contains at least one centered factor; all other factors have norm <=1. This is not k independent complete Wilson fields, nor a product of costs.

## TL25.3. Marginal comparison after discarding distant line endpoints

Fix L>=1. For each color line, given its exterior spatial staples on [-L,L] and fixed link endpoints, the central density is a product of the central field and a positive left and right message. Consider two alternatives for one boundary link, all interior exterior fields unchanged. At distance one from that boundary the log ratio of the two messages has oscillation <=4 beta (the difference of two boundary linear forms). One application of

    F_g[m](v)=int exp(beta v dot w) g(w) m(w) dw

contracts log-ratio oscillation by delta. To see it without importing an abstract projective theorem, put m_s=m_0 exp(s log(m_1/m_0)). The derivative of log F_g[m_s](v) is the expectation of log(m_1/m_0) under its normalized kernel row. The difference of two such derivatives is bounded by delta times that function's oscillation, uniformly for s in [0,1], by TL25.2. Integrate over s and take the oscillation. Iterating gives oscillation <=4 beta delta^(L-1) for a message from a boundary L steps away. Vary both endpoints, getting <=8 beta delta^(L-1) for the unnormalized central density log ratio. Normalizing by its probability integral implies the **pointwise** central density ratio lies in [exp(-epsilon_1),exp(epsilon_1)] with epsilon_1=8 beta delta^(L-1). Hence any two fixed endpoint alternatives for the entire color have pointwise central density ratio in [exp(-epsilon),exp(epsilon)], epsilon=8 beta k delta^(L-1). The product is taken here only over the conditionally independent lines. Every mixture over endpoints preserves these pairwise bounds, even a correlated law of those endpoints. In particular no assumptions about the rarity, independence or sampling of the omitted boundary fields.

## TL25.4. Entire-color projection for the stationary physical band

For integer u>=1 take the true stationary segment [-L,u+L]. Let E be the sigma-field of all exterior (non-I) links throughout this segment and all selected line coordinates at -L and u+L. Let B be the smaller exterior-only record for times [-L,L] (not the selected endpoints). For any real or complex f in L2(pi) (central slice function), set F=f(X_0), G=f(X_u). The conditional pair law under E is the exact product TL25.1. Holding the central non-I coordinates fixed in each f, TL25.2 and conditional Cauchy yield

    E[|F-G|^2 | E] >= (1-delta^u) (Var(F|E)+Var(G|E)).

This follows by expanding |F-G|² about the conditional means and bounding the real part of centered covariance by delta^u sqrt(V_F V_G). Taking expectation and using the exact stationary pair at lag u gives

    E Var(F|E) <= 2 <f,(I-P^u) f>_pi / (1-delta^u).

Under E, the central selected-coordinate distribution is a mixture over endpoints of the short window [-L,L]; conditioning also on those endpoints removes all more distant influence by the local path law. Under B only, it is likewise a (possibly correlated) mixture of the same conditional product laws. In both, the central outside coordinates are fixed by B. Hence TL25.3 gives pointwise density ratio between these two central joint laws bounded by exp(+-epsilon). Taking variance as the infimum of squared deviations from an arbitrary constant shows Var(F|B)<=exp(epsilon) Var(F|E), for almost every compatible exterior E. Integrate. For the common orthogonal conditional projection Q_{I,L}=E[.|B] on the true stationary segment space and the isometric embedding J f=f(X_0),

    ||(1-Q_{I,L}) J f||_2^2
       <= [2 exp(epsilon)/(1-delta^u)] <f,(I-P^u) f>_pi.    (TL25.1)

No spectral rank, sup norm, higher moment, typical staple, bad-event union, time-aspect estimate, or volume factor outside epsilon is used. For each cutoff the bounds also apply on finite stationary segments with larger endpoints; only the stated segment is necessary. Q acts on path functions, not on single-slice L2(pi); its range is determined by the exterior short-window record. It preserves simultaneous gauge/flat neutrality by equivariance. The proof uses true conditional densities, not independently resampled copies of the Perron law or a normalized trace with a replaced top.

For beta>=1, 1-delta >= exp(-2 beta). For any k>=1 choose

    L=1+ceil(exp(2 beta) log(8 beta k / epsilon0)),
    u=ceil(exp(2 beta) log(1/xi)),

with 0<epsilon0,xi<1. Then epsilon<=epsilon0 and delta^u<=xi. For k=0 erasure is vacuous. Suppose along a family n<=exp(C beta), lattice spacing a<=exp(-(2+d)beta) for fixed d>0, and beta->infinity. The rates on n,a are explicit hypotheses here; no RG scale matching is assumed. Set epsilon0=xi=1/2 (or inverse powers of beta). Both L and u are O(beta exp(2 beta)) with aL,au->0. For every fixed finite physical energy upper H and every norm-one neutral state in spectral band [exp(-a H),1] of P, <f,(I-P^u)f><=a H u, so

    ||(1-Q_{I,L}) J Pi_[exp(-aH),1]||^2 <= C a H u ->0.

This is a uniform approximation of the **entire physically bounded energy band** by all-but-one-color short path information, not just a slow eigenvector or polynomial-size erasure. The 2 in the rate comes from actual uniform conditional cross-ratio contraction, not from a Gaussian or physical gap assumption. If the particular physical matching has a slower exponential rate than 2 the last subphysical conclusion is unavailable. At beta fixed the inequality remains valid with the stated finite u,L.

## TL25.5. Adversarial limits and obligation

Projection for every color separately does not imply that projections can be composed to erase all colors: conditioning for another color can reintroduce the previously removed path variables. The intersection can retain collective information, and no uniform angle between these subspaces is established. A two-bit correlated law concentrated on equal bits with tiny mass on unequal bits has a centered unit label reconstructible from either single bit, while their sigma-field intersection is trivial for every positive tiny disagreement. The projection angles tend to zero. This falsifies simply iterating (TL25.1) with a bounded number of colors. It is not a microscopic Wilson counterexample.

A regulated massless scalar Gaussian stationary model also reconstructs collective long-wave low-energy states from a high-density complement; e.g. the constant mode of a lattice Gaussian with stationary precision Q=sqrt((m^2+Laplacian)(4+m^2+Laplacian)) has unit normalized sum, conditional variance upon erasing an independent spatial-site set of size k <= k sqrt(m^2(m^2+4))/(N(6+m^2)) as in CP24. For m=n^-2 and k even comparable to N this tends to zero while nE_0 tends to zero. The exterior short time window only adds information. The Gaussian control does not have the compact cross-ratio bound; it tests the inference from the erasure conclusion to a gap.

A concrete next obligation is a homogeneous Wilson bound on the **angle/alternating conditional projections** between overlapping color-exterior time records *in the actual stationary trajectory measure*, on functions at the center with bounded energy, or a stable common reconstruction that eliminates one more interacting color without reintroducing the old one. The local conditional chain theorem by itself does not give that. Also seek a bound on connected thermal-vacuum local collars with the appropriate true normalizers; (TL25.1) makes no direct claim on finite-period vs Perron expectations. No matched nontrivial OS limit, unique continuum vacuum, physical positive edge, or broader group result.

Proven here directly from Wilson temporal kernels. Distinct inspiration: the common normalized comparison, surviving ranks and simultaneous local marginals of the OpenAI tensor/adelic readings, and the separate Alpöge common-period comparison idea, as recorded in reading-openai.md/reading-alpoge.md and R24-REPLAY. This lead reuses those readings; agent source follow-ups record new locations. No arithmetic theorem is imported. The k-line factorization is within one common exact field law, conditional on its full complement and boundaries; it is not a claim of efficient independent full-system sampling. For m independent full configurations one would pay m genuine field sampling costs; the projection estimate requires no simulated replicas or partition-function oracle. The diagnostic timeline25.py checks the normalized finite-state cross-ratio and operator bound, message contraction, correlated endpoint mixtures, product centered norm and a massless and correlated-label control. Same lineage only.
