# HC26: one-sided finite-memory action for the actual normalized Wilson heat

R26, 16 December 2026 UTC, same-lineage working deduction from the supplied isotropic SU(2) model, probability Haar. **Conditional on AG26.1–2 and the simultaneous actual ordinary/neutral Wilson moment bound S19.3 (fractional attenuation, H17.1/S19.2 inputs).** No independent/formal standing. This is an integration of a full plaquette-free spatial-link color, with its real Perron normalizer, not a passing heat seed. It uses a new one-sided action/Jensen comparison rather than a global good event or a state-weighted endpoint erasure.

## HC26.1 Exact conditional integration and a relative log trace estimate

Fix finite spatial torus side n>=6, period P, beta large, and a deterministic set I of k spatial links, no two in one spatial plaquette. Retain all other spatial links and all temporal gauge links as exterior W. The actual periodic path, with or without a flat electric twist tau, has independent selected time lines conditional on W. A line has exact weight (apart from the constant exp(-5 beta P), which can be retained in W's weight)

    Z_e(W) = integral product_t exp(beta A_t dot u_t + beta u_t dot O_t u_(t-1)) product_t du_t.

Here A_t is the sum of four exterior unit-quaternion staples at t, |A_t|<=4, O_t is the orthogonal left/right multiplication furnished by the exterior temporal links at the endpoints of e. In a fixed periodic indexing the center sign for e on the closing crossing is included in O_t. No gauge fixing or temporal holonomy approximation is made. Every selected spatial or mixed face is assigned exactly once; the retained face weights are positive. The flat signs on exterior links in a crossing are included in their corresponding mixed-face actions. Equivalently work on the time cover with twisted-periodic spatial fields, untwisted temporal links. The flat condition around each spatial plaquette says the sign of the three-link staple equals that of the missing link. Parallel transporting the selected line on any interval to a common frame (by the O_t's) transports all its staples to that frame; chord differences of consecutive staples are bounded by the sum of the three effective temporal exterior-link chord differences, including across a seam. Haar, dot products and the marking conditions below are unchanged. This treats arbitrary actual conditional gauge transport and seam signs.

Write M_t(v,w)=exp(beta A_t dot v + beta v dot O_t w), acting on densities in probability Haar. Let C=M_P...M_1. For P>=2 it is trace class (each factor is Hilbert–Schmidt), and its diagonal integral is the path integral Z_e by kernel composition. Strict positivity on the compact sphere gives a positive continuous Perron vector; choose normalized densities p_t and positive scalars g_t periodically via

    p_t = M_t p_(t-1)/g_t,   g_t = int M_t p_(t-1),   product_t g_t = rho(C).

The unnormalized output density ratio of any two probability inputs after one crossing lies, after taking log oscillation, within 4 beta: the unary cancels, and each averaged crossing is between exp(-beta) and exp(beta). This includes Dirac inputs. For any positive block kernel B, let delta be a uniform row TV diameter for its reverse kernel with arbitrary strictly positive input weight. For inputs f,g>0 the oscillation of log(Bf/Bg) is at most delta times osc log(f/g), by differentiating log B(g exp(s log(f/g))) in s in [0,1]. The reverse rows for two output values differ by TV<=delta; testing a bounded function costs at most its oscillation times TV. Normalization does not change log oscillation. For an arbitrary block delta=1 works. For an AG26 strong run, delta=1/4 by AG26.2, also in transported coordinates. Destination unary factors cancel in the reverse rows. If normalized densities have log ratio oscillation <=epsilon, their pointwise ratio is in [exp(-epsilon),exp(epsilon)] (both integral one).

Let ell=m+1 be the AG26 run length, O(log beta), and M>=2 even. Define L=1+M ell. For every t, reset p_(t-L-1) to uniform and apply M_(t-L),...,M_(t-1), normalizing at each step; call the resulting density phat_(t-1). Let ghat_t=int M_t phat_(t-1). After the first reset crossing, partition the remaining M ell crossings into M runs, only testing their strict interior staples and strict-interior crossings. Let s_j in [0,1] be a continuous strength score for run j: s_j=0 unless it satisfies the strong thresholds of AG26.1 (|A|>=3.9, transported neighboring unit directions within .05), and s_j=1 when it satisfies the stronger thresholds |A|>=3.95 and direction differences <=.025. Such a score is obtained by products of piecewise linear cutoffs in the minima/maxima, setting direction tests to zero when norm<=3.9 (no discontinuity at zero). Define

    b_t = product_(runs j) (1-3 s_j/4).

For each run the log-oscillation contraction coefficient is <= its score factor: strong coefficient <=1/4, otherwise 1. Thus |log g_t - log ghat_t| <=4 beta b_t, for every exterior configuration. Both quantities, and b_t, are periodic gauge invariant scalar functions of local exterior records (uniform reset transforms covariantly, by Haar). The result includes the seam with the same prescription for O_t.

For the cyclic trace itself compare two inputs x=Dirac_z and p_0 through C. The final normalized columns C(v,z)/m(z), m(z)=int C(v,z)dv, are within exp(+-4 beta b_1) of p_P(v) by considering the last L crossings, whenever P>=L+1 (indices taken modulo P). Integrate at v=z. Since int p_P(z) m(z)dz = rho(C) by the Perron relation,

    |log Z_e - log rho(C)| <=4 beta b_1,
    |log Z_e - sum_t log ghat_t| <=8 beta sum_t b_t.         (HC26.1)

The normalization in this cyclic comparison is essential: comparing just the trace diagonal to a fixed density would not recover the Perron scalar. All ratios are strictly positive; no local restricted cap has been substituted into the actual path weight.

Define the local lower action

    Ztilde_e(W)= product_t [ghat_t exp(-8 beta b_t)].
    0 <= log(Z_e/Ztilde_e) <=16 beta sum_t b_t.               (HC26.2)

This holds pointwise for **every** exterior, even a maximally bad history; it is not a uniform closeness assertion.

## HC26.2 Summing errors by the actual path, not the tilted one

For each run consider the stronger thresholds above. If |A_t|<3.95, then sum h_f>1/20 for the four incident spatial faces for every completion of the selected link (since u dot A<=|A|). If every temporal face of the at most 12 exterior staple-link crossings between two consecutive strict interior sites has h_f< h1=1/320000, each effective link chord is <1/400, hence |A_(t+1)-O_(t+1) A_t|<=12/400. If both staple norms >=3.95, their unit directions differ by at most 2*(12/400)/3.95<.025. This uses the covariant temporal transport specified above. Thus a run with s_j<1 has a witness from <=13 ell prescribed choices: a spatial four-face sum, or a designated exterior temporal face. Witnesses from distinct runs use distinct faces, because only strict interiors and crossings internal to them are tested. P>=L+1 avoids wrapping a site twice.

Use the prior actual periodic arbitrary deterministic marked-face moment at attenuation beta/2 from S19.3,

    E exp((beta/2) sum_(f in S) h_f) <= c_tau K^|S|,

with K independent of beta,n,P and S, c_tau=1 for ordinary and c_tau=8 for the actual equally weighted neutral mixture (NOT each arbitrary twist sector individually). The argument applies the mixture moment directly to its joint twist/exterior law. Assume periods in its proved range. All face actions include any prescribed seam signs. For a choice of r distinct run witnesses, their union has <=4r distinct faces and sum action >=h1 r. Markov and this simultaneous moment give

    Pr(r particular runs all have s_j<1) <= 8 [13 ell K^4 exp(-beta h1/2)]^r.

No independence is invoked, and the prefactor eight is only once. Denote p_beta=13 ell K^4 exp(-beta h1/2). At least M/2 very strong runs give b_t<=4^(-M/2); fewer imply at least M/2 failed runs. Hence for every e,t,

    E_actual b_t <= d_beta = 4^(-M/2) + 8 * 2^M p_beta^(M/2).  (HC26.3)

This is an expectation on the actual full Wilson law; the markers and scores depend only on W. It is uniform in P>=L+1 and n (in the range of S19.3).

Integrate all k selected lines exactly conditional on W, then substitute their lower actions. Let Z(P) be the original ordinary periodic partition, or W_0(P) the original neutral partition (the equal positive twist mixture), with its original scalar normalization. Let Ztilde(P) denote the corresponding lower-action integral with precisely the same retained weight, twist averaging, and reference factors. Pointwise lower action gives Ztilde<=Z. Furthermore the ratio Ztilde/Z is the expectation under the **original** exterior law of exp(-sum_e log(Z_e/Ztilde_e)); the exponential is convex. Jensen and HC26.2–3 prove

    0 <= log Z(P) - log Ztilde(P) <=16 beta P k d_beta.       (HC26.4)

This avoids estimating rare histories after changing the measure. There is no union over all P k positions and no loss proportional to the logarithm of an inverse thermal fraction. The error is additive in log partition with the explicit price per line and per crossing. The same inequality holds simultaneously for the ordinary and neutral choices, not by identifying their path measures.

## HC26.3 Comparison of the actual spectral normalizer

The effective lower action is a deterministic continuous, strictly positive finite-time-range weight of the exterior records, together with the retained Wilson factors. A record is an exterior spatial layer plus the entering temporal links; ghat_t uses at most L+1 consecutive records; b_t uses a subset. Group q=L+1 records into superlayers in the ordinary untwisted model. Every local factor can be assigned to its final record, depending on at most two neighboring superlayers. The grouped transfer B on the compact superlayer space (product probability Haar) has a strictly positive continuous, bounded integral kernel. Define rtilde=rho(B)^(1/q). For P=q j (j>=2) its ordinary cyclic trace equals Ztilde(P). At fixed beta and n, log Ztilde(P)/P -> log rtilde as j->infty. For example conjugate B/rho(B) by its strictly positive Perron eigenfunction into a Markov kernel. On the fixed compact space the Markov kernel has a positive uniform minimum and finite maximum (not uniform in beta,n,q); the Doeblin contraction gives uniform convergence of its iterated kernel to stationary density, by propagating a TV estimate one more step with the maximum density. Its diagonal integral tends to one. The conjugation cancels on the cyclic diagonal. No positive semidefiniteness of this memory transfer is presumed.

The actual ordinary Wilson transfer A is the original gauge-averaged positive compact transfer; let r=||A||, exactly the ordinary root. Strict positive Perron vector is gauge and flat-sign invariant, so the neutral projection has the same r. Fix the chosen memory M (even if chosen from a particular target period) and send the auxiliary period P'=q j to infinity in HC26.4 for the ordinary partition, at this fixed cutoff (no interchange of physical limits):

    0 <= log r - log rtilde <=16 beta k d_beta.             (HC26.5)

Thus if H(P)=Tr((A/r)^P) in the ordinary or neutral sector and Htilde(P)=Ztilde(P)/rtilde^P in the corresponding exterior lower-action model, subtracting the two one-sided differences yields the exact normalized comparison

    exp(-epsilon) Htilde(P) <= H(P) <= exp(epsilon) Htilde(P),
    epsilon=16 beta P k d_beta.                            (HC26.6)

The neutral Htilde uses the ordinary rtilde; no extra factor eight enters HC26.5. Htilde is a normalized partition quantity, not asserted to be a spectral heat of a reflection-positive Hamiltonian or to have Htilde>=1. The positive memory kernel becomes highly degenerate as beta, n or q varies; its mere finite-cutoff Perron gap gives no physical lower edge. This is a real actual normalized heat comparison to a model with k fewer spatial-link histories, not an upper bound independent of the interacting exterior.

## HC26.4 Quantifiers, price, and controls

**Unconditional slower comparison fallback.** No marked-face hypothesis or AG26 is needed for the same cyclic/Perron and lower-action construction if one instead uses individual crossings. For any input weighting the ratio of two normalized reverse rows has upper/lower ratio <= exp(4 beta). For densities with likelihood bounded in [m,M], m<=1<=M, TV is at most (1-m)(M-1)/(M-m) by convex domination of (x-1)_+ by its endpoint chord and expectation one. Maximizing at fixed M/m<=exp(4 beta) gives TV<=tanh(beta). Therefore set b_t=(tanh(beta))^(L-1), a deterministic smooth constant. HC26.1–2 and HC26.4–6 hold with d_beta=b_t on every exterior and any P>=L+1. One can take L=O((1+log(beta P k)) exp(2 beta)) for small prescribed log comparison error (increase the log by log(1/xi) to target xi). This baseline is useless when the physical period is shorter than that horizon. It distinguishes the exact finite-memory normalization argument from the new rapid memory estimate, and survives any failure in the marked-face or aligned-run inputs. It still leaves the exterior problem.

Take beta->infty with n<=exp(C beta), P<=exp(D beta) for fixed finite C,D (ordinary or neutral), k<=3n^3, and P large enough for P>=L+1. Let M be even, >=4 and at least ceil(C' [beta+log(1+P k)]), for an absolute sufficiently large C' (e.g. C'=10). Then epsilon->0 uniformly in that range and L=O(log(2+beta) [beta+log(1+P k)])=O(beta log beta). Indeed the first term has exponent -(M/2)log 4, overwhelming log(P k beta); log p_beta<=-c beta for beta large, and the second dominates any exp(O(beta)) loss. More generally M can target an arbitrary finite required epsilon by adding log(1/epsilon) and ensuring beta is above the absolute AG26 threshold. At physical P≈T/a with a beta log beta->0 and log(Pk)=O(beta), permissible windows fit; no matching/scale theorem for a(beta) is established. The surviving exterior retains full spatial correlations and an increasing-dimensional path action. Its transfer has memory L, and integrating a second color cannot reuse the independent Wilson line factorization: the new ghat and score interactions couple exterior histories. No recursive decimation claim.

No statistical sampling is used or independence of exterior histories asserted. Each conditional line's reset scalar is a ratio of path integrals with L and L+1 crossings, computed on a common probability-Haar reference. If discretizing S^3 by a Haar partition of chord diameter eta and O(eta^-3) cells, replacing each spin by a representative changes joint log integrand by at most C beta (L+1) eta (bounded unary |A|<=4, two crossings of each interior spin). Positive integration transfers this to relative log error of both integrals, hence <=C' beta (L+1) eta for one ghat. Dense matrix propagation costs O((L+1) eta^-6) arithmetic operations per e,t, apart from staple formation and cell weights. Target full log action error xi costs eta<=xi/[C' beta (L+1) P k]; this is a potentially very large deterministic quadrature, not a polynomial algorithm in the physical continuum precision scale nor a claim about sampling the residual field. Repeating independent **complete** replicas multiplies partition ratios and adds the error (HC26.4–6), with actual fresh Haar integrations per replica. The conditional lines in one exterior are independent **only conditionally**, and reusing that exterior does not supply independent full Wilson samples or a variance gain. This is the explicit normalization and replication bill of the simultaneous/common-period comparison; it draws on the distinct OpenAI and Alpoge methods only as a strategy, not as a physics implication. Source-specific readings are recorded in R25's saved notes and the separate R26 source lanes; no fresh primary locations claimed in this lane.

Massless control: tensor a strictly positive, strongly aligned independent conditional line with an exterior two-state reversible positive transfer T_a having eigenvalues 1 and exp(-a^2). The line reduction above (or exact line integration) leaves this factor unmodified; at P≈T/a its normalized heat 1+exp(-a^2 P)->2 at any fixed positive T, and its physical edge is a->0. Even exact reduction with zero comparison error does not supply a passing heat seed. The same issue is present if the exterior has massless Gaussian long waves (TL25 controls). The finite diagnostic heat26.py checks HC26.1–2 on random gridded inhomogeneous positive chains, a periodic rotated crossing, Jensen on a correlated mixture, and the slow exterior control; it does not verify AG26's continuum estimates.

Next concrete obligation: exploit the actual positive finite-memory exterior action, including its original normalizer, to obtain a P≈T/a upper heat bound below 2 at a matched nontrivial scale, or bound connected dependence across its retained colors. In particular test whether AG26/HC26 contraction extends to interacting bounded clusters with uniformly small accumulated cross-color error, and whether their local conditional integrations can be jointly factorized at physical block scale without losing the Perron normalization. One-sided local error alone cannot eliminate collective slow labels or guarantee unique continuum vacuum. SU(2) remains open; extending any result to all compact simple groups is a different problem.
