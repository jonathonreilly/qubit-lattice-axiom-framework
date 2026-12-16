# Cross-period conditional transport of actual error-bit collars

16 December 2026 UTC, R25 same-lineage working derivation. This advances EC24.8/EP24.3 by eliminating the local **bit/orbit** part of the all-real-fugacity thermal-vacuum comparison with arbitrarily large fixed exponential rate. Unlike H18.5 it matches only a finite physical plaquette record, compares two *different actual periods or the actual Perron law*, and both approximate record matching and nonclosed soft defects are allowed. A weighted continuous-record transport remains indispensable and is not proved here.

## CT25.1. The common finite physical record

Use the full PT20.1 augmented isotropic Wilson SU(2) experiment at fixed beta,z,eta, with all reference face bits independent fair before weighting, probability Haar and actual normalized path law. Separately the same argument works in the constant true magnetic-zero, spatial-hard RL21.1 experiment, where spatial bits are fixed zero and temporal bits free. Both paths have the local cube penalties of their respective formulas. It does not claim the as-yet-missing within-decoded interior mark bounds.

For a face f put a_f=|Re U_f| and let b*_f be the preferred sign bit (one when Re U_f<0), e_f=b_f+b*_f mod 2, and w_c=(d b*)_c. Thus h_f^b=1-(-1)^e_f a_f and db=de+w. Trace-zero faces have probability zero at every finite cutoff (condition on all other links and sum the finitely many bit words; positive Haar density bounded at fixed parameters). Negative trace sign-error e_f=1 therefore costs h_f^b>=1. Lift signs shift b,b* by the same coboundary, leave e and w unchanged, and preserve all a_f. Ordinary gauge transformations preserve the traces. In RL21 spatial b=0, so e_f=b*_f there is fixed once continuous fields are fixed; the raw spatial sign record is gauge and flat-center invariant in that representation.

Fix an EC24 shape A of length m<K, with s vertical, q horizontal marked edges, q>=2. Let S be the finite collection of primal faces incident to all cubes corresponding to B(A), so e_S and w of those cubes determine 1_C_A exactly. Two faces are adjacent if they belong to a common cube, with degree at most D0=24. Let F_r be the closed r-step adjacency neighborhood of S, r>=1 fixed, and include every cube all of whose faces belong to F_r in the internal cube list. Periods and spatial lengths are large enough that both experiments contain precisely the same patch geometry, without identification/wrapping in it; for example all lengths > 16(K+r+1) suffice. The common physical record X consists of
* all a_f, f in F_r;
* all w_c in the internal cube list;
* **only for RL21**, the preferred bits b*_f for the fixed spatial faces in F_r (or their signed traces).

It is a deterministic finite continuous-field cylinder record; in the full model it has no raw lift-dependent labels. Do not condition on the entire adjoint field or on the same physical thermal history. Use any coupling Gamma of the law of X in actual Q=Q_(z,eta,u) and actual Q'=Q_(z,eta,P) with other period P, or Q_(z,eta,infty) at the **same fixed cutoff**, with its own Perron normalization. Sample the two configurations conditionally independently from their respective laws given their coupled records. This is a theoretical disintegration on compact Borel field spaces, not an algorithm for finding or sampling Gamma. The pair law J has exactly the two true marginals. A subprobability common-record coupling below has dominated rather than equal marginals.

The stationary case need not postulate an infinite Gibbs boundary decay estimate. Use a finite segment with buffer slices at both ends containing the patch, endowed with the exact stationary path law r_top^(-l) psi(x) (product of actual crossing weights) psi(y), i.e. the path-kernel version of the fixed-cutoff Perron insertion. All swaps below are interior, preserving the endpoint coordinates and their Perron factors. For the actual periods, use their exact normalized path laws. The marginal sparse mark bounds pass to this stationary segment by the fixed-cutoff periodic Perron limit, as in EC24; no uniform mixing across cutoff is assumed.

## CT25.2. An actual conditional cross-period disagreement switch

Let D={f in F_r:e_f != e'_f}. Let B be the bad event that a D-component meeting S touches the inner boundary of F_r (a face with a neighbor outside F_r). Such a component contains a rooted connected subset of r+1 differing faces. Let W be the event that both records agree on all their internal w labels and, in RL21, on all fixed spatial preferred bits. On W minus B, exchange e,e' on the union of the D-components meeting S, leave fields and everything else unchanged. The transformation I, extended by identity on the complement, is an involution: D, B, W and the selected components are invariant. In RL21 D contains no fixed spatial bit on W, so no fixed bit is exchanged. Convert the new e into the new b using the original b* in each configuration.

Check all actual local weights. A cube incident to a swapped face is wholly inside F_r; every differing face incident to it belongs to the same D-component, hence all its differing faces are swapped. The two values de, de' therefore exchange on such a cube. On W the two w are equal, so the product of the actual cube weights is unchanged, including any hard zero fugacity (a positive pair remains positive). Unaffected cubes keep their values. Face-weight normalization constants and uniform reference bit factors cancel. On each swapped face the two different error bits are exchanged; for the positive pair density w_J at fixed fields and records,
   
    |log[w_J(I y)/w_J(y)]| <= Delta(X,X'),
    Delta(X,X')=2 beta sum_(f in F_r) |a_f-a'_f|.               (CT25.1)

Indeed the exact log ratio is 2 beta sum_over_swapped (a'_f-a_f)(-1)^e_f. This conditional change of variables also preserves the record-coupling law Gamma, every complete continuous-field value and every conditional normalizer of the two bit distributions (normalizers are functions of the unchanged fields). This is a ratio of true normalized *pair* probabilities, regardless of the different period partition functions. No claim of measure preservation is necessary when a differs. For decoded G, field-only constraints would be preserved too; its missing rarity estimate is not supplied by this algebra.

On W minus B, I exchanges every error bit in S and leaves the two target syndrome-label records identical. Hence the two component indicators C=1_C_A, C'=1_C'_A exchange. Write J_H for the restriction of J to H=W minus B, and J_cap=min(J_H,I_*J_H) (common part of the two finite positive measures). It is I-invariant because I^2=id. By CT25.1,

    d(J_H-J_cap) <= (1-exp(-Delta)) dJ_H.

Thus the integral of C-C' cancels exactly on J_cap, and on its residual
it is bounded in magnitude by the integral of (C+C')(1-exp(-Delta)).
This use of the common minimum avoids the e^Delta amplification of a raw odds-ratio comparison.

The bad-component error has a true all-eta bound. From SR22.1 with no cube tilt, or separately RL21.1, for any deterministic k-face set F, in either actual ensemble

    Q(e_f=1 all f in F) <= kappa_L^k,
    kappa_L=C beta^(3/4+9/(2L)) exp(-beta),   L=min(n,u,P)

(where omit P in the stationary case and take C enlarged). The shorter L controls both. Under J, each f in D is a sign error in at least one copy. For k prescribed distinct faces sum over the 2^k assignments to experiments and apply Cauchy--Schwarz to the product of the two marginal indicators. This gives

    J(F subset D) <= (2 sqrt(kappa_L))^k,

with no independence of the common field records. A rooted connected k-face set has at most D0^(2(k-1)) candidates by deterministic spanning-tree walks. Therefore
   
    J(B) <= eps_r=|S| theta_L^(r+1),
    theta_L=2 D0^2 sqrt(kappa_L),                              (CT25.2)

for beta sufficiently large (theta_L<1). The same estimates hold when J has marginals dominated by the actual probability laws.

Let p=Q(C_A), p'=Q'(C_A), and define the cost
     
    a_cost(X,X')=1_(not W)+1_W (1-exp(-Delta))  in [0,1].

Split the total expectation on H, on not W and on B intersect W; on the latter |C-C'|<=1 and |C-C'|<=C+C'. The exact true-normalizer connected estimate is

    |p-p'| <= E_J[(C+C') a_cost(X,X')]
                     + min(eps_r,p+p').                       (CT25.3)

One can replace the first term by (sqrt(p)+sqrt(p')) (E_Gamma a_cost^2)^(1/2), by Cauchy--Schwarz under the true pair law. Stronger rarity-weighted couplings can retain the first term as written. This is a local deterministic switching cancellation for continuous records only, not a claimed low-cost or already-small transport of the full fields. In particular the coupling need not preserve or transport the other plaquette bits or the orbit/filling label. The finite patch can be enlarged to include any desired fixed K-component collar. All constants in the bad-component term are independent of n,u,P,z,eta apart from L and the specified fixed patch.

## CT25.3. Perfect common record, conditional channel and Hellinger refinement

For two local record marginal laws xi,nu let lambda=min(xi,nu). This is defined with densities against xi+nu, irrespective of existence of Lebesgue densities. Use the diagonal common-record law lambda and the conditional product of the private configurations, a subprobability with both marginals bounded by the actual marginal laws. Here W always holds and Delta=0. For any record-dependent test taking values in [0,1] of the target error bits e_S, the same switch exchanges the tests on minus B, with complete product weights preserved. Optimize over the finite conditional bit alphabet by choosing the set of words with positive conditional probability difference as a measurable function of X. Thus the **actual conditional bit channel mismatch** satisfies

    integral lambda(dt) TV( Law_Q(e_S|X=t), Law_Q'(e_S|X=t) )
                                      <= eps_r.              (CT25.4)

TV convention is half L1. This gives in particular integral lambda |p_Q(t)-p_Q'(t)|<=min(eps_r,p+p'), where p_Q(t)=Q(C_A|X=t), etc. Both conditional probabilities condition on the SAME fixed local gauge-invariant record, even though the actual continuous field law outside it, the global periods, and the unconditioned bit distributions can differ. No equality of conditional Gibbs normalizers is needed.

Consequently an alternative direct connected estimate, without choosing an approximate matching plan, is

    |p-p'| <= integral p_Q(t) d(xi-lambda)(t)
            + integral p_Q'(t) d(nu-lambda)(t)
            + min(eps_r,p+p').                               (CT25.5)

Let h(xi,nu)^2 = integral (sqrt(dxi/dsigma)-sqrt(dnu/dsigma))^2 d sigma, with sigma=xi+nu (no 1/2 convention). On xi>=nu, d(xi-lambda)<=2 sqrt(dxi/dsigma)|sqrt(dxi/dsigma)-sqrt(dnu/dsigma)| d sigma. Cauchy--Schwarz and 0<=p_Q(t)<=1 bound the first integral by 2 sqrt(p) h(xi,nu), and the other by 2 sqrt(p') h. This proves

    |p-p'| <= 2(sqrt(p)+sqrt(p')) h(xi,nu)
                    + min(eps_r,p+p').                        (CT25.6)

It can be useful to retain both weighted integrals in CT25.5 instead. These are genuine rarity-weighted bounds; naked TV of the continuous record was not required to be o(1/(Nu)). Conversely there is no estimate on h here. A small conditional bit-channel discrepancy alone cannot prove a small unconditional connected response.

## CT25.4. Integrated remainder at exponential boxes, uniform to the hard endpoint

From SR22.2 or RL21.2 for A, p+p'<= B_beta eta^q, B_beta=2 z^s v_L^m (z^s=1 on the constant-zero route). For a fixed finite patch and beta sufficiently large, B_beta<=2. Uniformly 0<=H<=1, z<=1,

    integral_0^H min(eps_r, B_beta eta^q) d eta/eta
       <= (eps_r/q) [1+log_+(2/eps_r)]                         (CT25.7)

for eps_r<=1. In fact the integral is B_beta H^q/q if B_beta H^q<=eps_r, otherwise eps_r/q times 1+log(B_beta H^q/eps_r); if B_beta=0 it is zero. This is why no fugacity-integrability loss occurs in CT25.3 or CT25.6 despite CT25.2 lacking eta powers.

For n=exp(c beta+o(beta)), u=exp(d beta+o(beta)), fixed c,d>0, first choose the EC24 component cutoff K with K alpha/4>3c+d, then choose fixed r with (r+1)/2>3c+d. Thus 3Nu times the CT25.7 integrated error tends to zero, even after the fixed finite number of shapes per root, uniformly z,H<=1. This holds directly for Q' equal to the actual Perron law, and no large P trace denominator is divided. Using EC24.3 the derivative integrals can now use the actual C_A probabilities instead of logistic estimates. Together with EC24.8 this proves that the finite-eta normalized heat comparison reduces, with an explicitly vanishing absolute remainder, to the rarity-weighted **invariant plaquette-record transport** CT25.3 or CT25.5 over a finite larger patch. For instance a sufficient Hellinger form of the remaining estimate for a shape of size m is

    Nu v_L^(m/2) sup_(0<eta<=1) h(xi_(u),xi_(infty)) = o(1)

since sqrt(p)+sqrt(p')<=2 z^(s/2) eta^(q/2) v_L^(m/2) and its d eta/eta integral is finite. At u/n in a compact positive interval a local Hellinger estimate O(beta^p n^-4), for any fixed p, would suffice. No such estimate is derived; in particular ordinary e^(-beta) sign rarity does not imply it. The new switch removes the previous explicit bit-orbit mismatch and common-exterior requirement at any fixed bulk exponential rate, but does not control the real interacting continuous marginal. In the individual decoded interior the same conditional switching identity holds, yet CT25.2 and the min bound still require genuine within-decoded mark estimates, exactly as in EC24.4.

## CT25.5. Replication price, failure control and next attack

The common-record coupling is *not* supplied by independent complete-period samples: matching even one real trace magnitude exactly has probability zero. More quantitatively, conditional on all other links and all bits, one link has density proportional to exp(R dot u) on probability Haar S^3, |R|<=6 beta (six staples of arbitrary signs). The maximum of its normalized density is <=C (1+|R|)^(3/2): integrate a geodesic cap of radius (1+|R|)^(-1/2) around the maximizing point, whose Haar mass is >=c(1+|R|)^(-3/2), and exponential loss <=e^(-1/2). The Haar absolute projection onto any unit direction has density at most 4/pi. Choose J specified plaquette traces with one private link each, no plaquette containing two selected links; then given every other link and every bit the selected link law factors. For a second independent actual whole-period sample to have all J magnitudes within tolerance delta of the first one's chosen values has probability at most

    min(1, C (1+beta)^(3/2) delta)^J.

This follows by integrating the conditional product estimate, uniform in the first sample's values; it is not unconditional independence of physical fields. At delta=exp(-b beta), b>0, even for fixed J, the average number of independent proposed complete samples per matched success is at least exp(J b beta)/(C(1+beta)^(3/2))^J. Stationary local conditional link law follows equally from a buffered path segment. This is a lower bound on this particular independent rejection/matching scheme, not on all methods of coupling. No assumed independent matched samples, density oracle or free replication of common records enters CT25.1--7.

For a failure control take a positive two-state transfer with stationary probability pi=(1-p,p) and normalized Markov operator P=r I+(1-r)1 pi, r in (0,1). The thermal one-state probability of the rare state at time u is [p+r^u(1-p)]/(1+r^u), since the true trace is 1+r^u, while the stationary probability is p. Take r^u=p, p=exp(-b beta). Regard the state itself as the physical record, with the marked local bit determined by that record. The conditional channels coincide exactly, yet the connected mean difference is p(1-2p)/(1+p), of order p. Hellinger distance is of order sqrt(p), so the rarity-weighted Hellinger cost can actually be of order p. For 3c+d>b, volume times that difference is not small. This is not microscopic Wilson dynamics; it isolates the false implication from exact conditional bit matching to unconditional equality. An independent gapless neutral oscillator appended to both transfers is still invisible to successful collar cancellation, as in EC24.4; neither exact normalized fugacity stability nor the conditional channel theorem proves a physical mass gap.

Source scope: same-lineage R25, new direct Wilson switch using SR22.1--2, RL21.1--2, EC24 and the earlier H18.3--5 whole-adjoint hard-closed twin method. Reuse distinct primary pinned reading records in R24-REPLAY, reading-openai and reading-alpoge, including OpenAI Euclidean/adelic/simultaneous/arithmetic/Dedekind and separately Alpöge original outline and December collaborative modules; no fresh source retrieval or mirror byte verification by this worker. Here common probability overlap and weighted record comparison are calculated using the actual Gibbs factors, not an arithmetic tensor-height theorem or automorphic period identity. The earlier H18 switch required the same *whole* adjoint record, hard closed disagreement components and products of conditional sign words in a single experiment; CT25 needs only the shared finite patch's local physical record, exchanges cube penalties of possibly nonclosed soft components, permits two different actual normalizers, and handles nonidentical magnitudes by the common minimum. The distinct conditional experiments are a common-record disintegration, not independent unconditioned physics experiments. The diagnostic eta25.py checks the actual 4D periodic face/cube incidence switch, SU(2) trace action ratio, arbitrary soft and hard factors, toy exact normalized conditional cancellation and cost controls; no independent/formal verification.

Next: construct a cutoff-uniform local Hellinger or rarity-weighted coupling of the finite invariant record across true periodic versus Perron laws (target CT25.6 at physical aspect). This can be attacked without ever coupling full orbit labels; the finite patch radius is chosen once after the exponential scale and EC24's truncation. Control the true preferred syndrome labels too; their dependence on the continuous record is not free. Separately derive genuine within-decoded mark probabilities; no claim of a nontrivial matched continuum, its unique vacuum or positive vacuum-complement physical lower edge in SU(2), and the general compact simple group problem remains separate.
