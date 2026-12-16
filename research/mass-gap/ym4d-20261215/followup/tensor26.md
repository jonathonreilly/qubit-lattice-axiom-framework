# One-budget local conditional entropy in arbitrary physical slow states (TE26)

16 December 2026 UTC, R26 tensor lane, OpenAI GPT-6.2, same-lineage working derivation. The finite-cutoff advance is a true Wilson aggregate estimate, independent of spatial volume and spectral rank, for a local conditional discrepancy of a normalized stationary **amplitude-tilted** slow state. It does not require TP25's bounded heat/isolated near-top band or its cells. For the actual positive killed states of TP25/SP25 it gives an exact entropy rate and a rarity-independent local specification bound. It is not a comparison of exterior marginal laws, a heat upper bound, or a mass-gap proof.

## TE26.1. A stationary nonlinear lift with exact entropy-rate budget

Use CF22, B24.3 and TP24: at fixed finite spatial torus side n>=4, N=n³, beta>0, unit quaternion links, the actual full temporal-gauge transfer T=M_s C_beta M_s, probability slice Haar dx, positive simple top r and normalized Perron vector psi. The normalized kernel and its stationary pair are

    R(x,dy)=T(x,y) psi(y)dy/[r psi(x)],
    pi(dx)=psi(x)^2 dx,
    J(dx,dy)=pi(dx)R(x,dy).

R is self-adjoint PSD in L2(pi), fixes 1 and is compact. Physical gauge-neutral functions give the same R action on their reducing subspace as the gauge/flat-center-averaged kernel; perform the path comparison in the **unaveraged temporal-gauge raw link representation**, where local action factorization holds. No replacement of the actual vacuum top. The strictly positive continuous T kernel implies psi and the density of R relative to pi are bounded above and bounded below away from zero at each fixed cutoff, without uniform constants.

For any unit possibly signed or complex physical g in L2(pi), let f=|g|, E=1-<g,Rg>, d_f=1-<f,Rf> and C=<f,Rf>. By the actual stationary Dirichlet identity and | |z|-|w| |<=|z-w|, 0<=d_f<=E and C>0. Define

    J_f(dx,dy)=C^(-1) f(x) f(y) J(dx,dy),
    nu_f(dx)=C^(-1) f(x) Rf(x) pi(dx),
    Q_f(x,dy)=R(x,dy) f(y)/Rf(x).

These are exact probability laws; Q_f is reversible/stationary for nu_f by the symmetry of J_f. Here one accepts a single common source pair with its amplitude weight, not independent stationary endpoints. At f=0 the Q_f row formula still makes sense since Rf>0, although such x has zero stationary probability. For any finite path length L>=1 let P_f be the Q_f-stationary path law of (X_0,...,X_L) and let P_ref use the **same** initial nu_f and the original true R thereafter. The relative entropy rate is exact:

    D(P_f||P_ref)=L k_f,
    k_f=E_(nu_f) log[f(X)/Rf(X)]
       = -(1/C) int_(f>0) f^2 t log(t) dpi, t=Rf/f,
    0<=k_f<=-log C.                                      (TE26.1)

Indeed each row likelihood is f(Y)/Rf(X), and invariance of nu_f makes its log expectation independent of time. At the fixed cutoff Rf is bounded and has a positive minimum, since f>=0, int f dpi>0 and R has bounded positive density; f|log f| is integrable by f in L2. No infinite log quantity occurs on the support of P_f. Jensen for convex t log t under the probability f² dpi, whose t mean is C, gives the upper bound. In particular for any g in the unit spectral band [exp(-a H),1] of the true R,

    k_f <= a H,                                          (TE26.2)

where lattice spacing a>0 and energy parameter H are just cutoff parameters, no matching assumed. This uses no unknown heat or eigenfunction moment. The tilted stationary marginal satisfies

    ||nu_f - f² pi||_TV <= [sqrt(d_f)+d_f]/[2(1-d_f)].    (TE26.3)

Expand f Rf-f², use Cauchy--Schwarz and PSD to obtain ||Rf-f||₂²<=d_f (since (1-lambda)²<=1-lambda), then account for C. This is a global TV bound; do not multiply it by N to claim uniform state-wise volume estimates. TE26.1 applies to the *specific* stationary tilted law nu_f, not to an arbitrary path starting with f² pi.

Specialization to a killed phase: take a gauge/flat-neutral cell A of positive pi mass and K_A=1_A R 1_A with top theta>0 and positive normalized Perron f supported on A. Then Rf=theta f on A; C=theta, nu_f=f² pi and Q_f equals its actual ground-state transformed killed transfer on A. Hence k_f=-log theta exactly. This is the same normalized law as TP25.5--8, not an independent new proof of phase existence. TP25.5 gives theta>= (1-eta)^(1/u), hence k_f<=-log(1-eta)/u, with no log(1/pi(A)) overhead because the two path laws start from the **same** phase marginal. Equivalently, the killed stationary length-L path is the unrestricted true R slab weighted only by f at both endpoints, conditioned to survive in A; its reference normalization is <f,R^L f> >=theta^L and <=1. The resulting conditional reference entropy is at most -L log theta. These two reference paths need not have the same exterior marginal, but have precisely the same interior Gibbs specifications.

## TE26.2. One entropy pays the sum of actual local boundary errors

At any fixed L>=2, let V be a deterministic family of interior patches of raw spatial links at time indices 1,...,L-1. Require them pairwise disjoint and **interaction-separated**: no temporal crossing or spatial plaquette in the exact path action contains variables in two different patches. Write E for all coordinates outside their union, and b_A=partial A for the set of exterior variables incident to an action term containing a variable in patch A. Then under P_ref, conditioning on E gives the exact product of local Wilson conditional probabilities

    P_ref(X_V | E) = product_(A in V) mu_A(X_A | b_A).    (TE26.4)

Check in T form: multiplying R densities along a path telescopes all Perron ratios into psi(X_L)/psi(X_0), and the product of positive spatial half weights gives one complete spatial weight on each interior time. Initial nu_f density, that Perron ratio, temporal-gauge normalization and remaining spatial half weights involve only fixed endpoint slices. Each interaction in the interior is exactly the original Wilson spatial plaquette or temporal crossing with weight exp(beta Re quaternion product). With no term touching two active patches, the integral normalization factors. This is not a replacement by independent *unconditional* Wilson fields and does not require sampling any reference Gibbs state.

The chain rule of relative entropy with respect to E, followed by the product-reference identity, yields

    sum_(A in V) E_(P_f) D(P_f(X_A|E)||mu_A(.|b_A))
       <= D(P_f||P_ref)=L k_f.                           (TE26.5)

For general conditional distributions the missing term is their nonnegative multiinformation D(P_f(X_V|E)||product of its marginals). Convexity of entropy in its first probability permits reducing the conditioned record to b_A alone: define

    Delta_A = E_(P_f) D(P_f(X_A | b_A)||mu_A(.|b_A)).
    Then sum_(A in V) Delta_A <= L k_f.                   (TE26.6)

All quantities are in one stationary phase/tilted path. Conditional marginal laws on (A,b_A) do not depend on L if the patch stays interior: the path is Q_f-stationary. Even if f depends on every link this proof is valid.

**Do not replace b_A or E in this sum by each full patch complement.** Revealing other active coordinates can increase conditional divergence. For one patch only (TE26.5) does apply to its full complement. For multiple patches one can also sum the exact chain-rule divergences conditioned successively on E and prior patches, not all full complements. Uniform even parity on k fair bits with product fair reference has global D=log 2, while conditioning each bit on every other bit produces local D=log 2, sum k log 2. The local-boundary restriction in TE26.6 is essential.

For the simplest useful case let A be a single spatial link e at one interior time. Its reference conditional law mu_e is vMF on S³ (probability Haar) with resultant B_e determined by its four spatial staples and two temporal neighboring link values, |B_e|<=6 beta. b_e consists of the neighboring link variables needed to compute those staples and the two temporal link values. Write Delta_e for the stationary conditional divergence using this local record. Color the spatial link conflict graph by adjacency in one spatial face: max degree 12, so <=13 colors by greedy coloring. For any one color take all links of that color at every odd interior time (no consecutive times). Conditions of TE26.4 hold even when the color contains order N links. For fixed cutoff and f, let L tend to infinity (or use L=2m, m odd-time slots exactly). Then L times the entropy rate divided by the number L/2 of repeated times gives

    sum_(e in color) Delta_e <= 2 k_f.
    sum_(all 3N spatial e) Delta_e <= 26 k_f <= -26 log C. (TE26.7)

For L=2m this is exact at every m; even L is enough, so no long-time/cutoff limit exchange. For a physical H-bounded vector the RHS is <=26 a H. This is a volume-free actual local-marginal consistency bound measured in the amplitude-stationary path law, uniform for every such g (not a statement identifying one common f-independent tilted law). Conditional Pinsker gives sum of the expected squared local TV discrepancies <=13 k_f. In particular if f is translation-invariant (including modulus of a translation character eigenvector), Delta_e is translation invariant at each orientation and each <=26 k_f/N. For an exactly equivariant cell from SP25 its killed positive eigenfunction is invariant under the translation stabilizer H_A by simple positivity; orbit size of the cell is <=r, so |H_A|>=N/r. Each Delta_e is constant on a link orbit of this subgroup, thus <=26 r k_f/N. For a hypothetical vanishing physical energy phase from TP25/SP25 this is o(1/(N u)) in relative entropy. No rarity charge in pi(A), but no bound on probabilities of its exterior records relative to the vacuum.

For an arbitrary fixed patch shape A with b link variables in a finite time window, the same argument packs its translates under the spatial stabilizer H (or any available invariance subgroup, H possibly trivial) and time. Each link variable touches at most 12 spatial face neighbors and 2 temporal neighbors, plus itself. Two shifted patches can conflict only if a pair of their link variables coincide or are neighbors, each pair giving at most 15 spatial-time shifts (with orientations taken into account, an upper bound is enough). Thus the conflict graph on all such translates has degree <=15 b². For L sufficiently large to fit the temporal footprint away from endpoints, there are |H|(L-O_A(1)) shift indices, which can be greedily packed in a fraction >=1/(1+15 b²) (coincident placements treated as conflicting shift indices). Stationarity and H-invariance give by TE26.6, taking L->infty at each finite cutoff,

    Delta_A <= (1+15 b²) k_f / |H|.                      (TE26.8)

At fixed cutoff there is no boundary-identification issue provided the patch is an embedded subset of the torus; the counting bound even allows duplicate shift images, which conflict. No size-uniform estimate beyond this explicit b² price.

## TE26.3. Genuine local Ward residual and weighted probability readout

Let p_b=P_f(X_e|b_e=b), mu_b density exp(B_b dot x)/Z on S³, with |B_b|<=6 beta. Define score S_X(x)=B_b dot (X x) in a unit imaginary quaternion direction X. Haar invariance gives E_mu exp(B_b dot (exp(t X)x-x))=1, for any real t. The second derivative of B_b dot exp(tX)x is bounded in absolute value by |B_b|, so pointwise t S_X <= B_b dot(exp(tX)x-x)+|B_b| t²/2. Hence log E_mu exp(t S_X)<= |B_b|t²/2, with both t signs. Entropy variational inequality (Jensen applied under p_b to exp(t S_X)dmu/dp_b) gives

    |E_(p_b) S_X| <= sqrt(2 |B_b| D(p_b||mu_b)).

This includes |B_b|=0, when score is zero. For three left-invariant quaternion generators let S_vec be the vector of scores in the orthonormal frame. Supremizing over unit X gives the same bound on its conditional mean Euclidean norm, even for X depending measurably on b. Consequently

    sum_(all spatial e) E_(P_f) || E_(p_b) S_vec ||²
         <= 12 beta sum_e Delta_e
         <= 312 beta k_f <= 312 beta a H.                 (TE26.9)

This is an actual aggregate residual of the locally normalized Wilson force (a conditional Ward identity), not a volume times single-link estimate. It also bounds any unit-norm-in-aggregate bounded linear test of these conditional means by Cauchy--Schwarz. It does not bound all gradient/force fluctuations or prove susceptibility upper bounds. The residual is small in a tilted state's own exterior law, which matters: comparing the *same* conditional score zero under different exteriors cannot distinguish phases. Oscillator or ordered models with distinct global states can obey their common local specifications.

For a patch event U determined by X_A and b_A, set p=P_f(U) and w=E_(P_f) mu_A(U|b_A). Compare the true joint law of (X_A,b_A) to the same-outer-record reference with conditional mu_A. By conditioning and data processing, binary D(p||w)<=Delta_A. The Hellinger lower on relative entropy follows from Jensen for the square root likelihood; in particular |sqrt(p)-sqrt(w)|²<=Delta_A. Thus

    |p-w| <= 2 sqrt(w Delta_A) + Delta_A.                (TE26.10)

This is useful if one separately has a rare-event estimate on the actual average conditional probability w, unlike a pure worst-case TV error. No such bound on w for arbitrary compact tilted exteriors is asserted. In the physical regime H->0, u~1/a, N~a^(-3), and phase symmetry stabilizer of bounded index, Delta_A=o(1/(Nu)) for fixed A. This does **not** give |p-w|=o(1/(Nu)) without additional rarity or much smaller entropy, and w itself still depends on the phase's exterior law. In particular CT25 thermal-minus-Perron continuous marginal mismatch is not proved. Matched continuum, heat, vacuum and edge all remain independent obligations.

## TE26.4. Independent replication, source scope, failure tests

The normalized comparison uses one stationary path with initial nu_f in both measures; independent copies add L k_f exactly. There is no charge for choosing many patches within that one path since entropy chain rule and a conditional product (not independent full Gibbs fields) pay the sum. This is in contrast to making actual independent copies for sample means. To make k independent tilted pairs given an independent source |g|² pi sampler and forward true source R, use TW24's exact symmetric proposal with density [f(x)²+f(y)²]/2 relative to J, accept with 2 f(x)f(y)/(f(x)²+f(y)²), mean acceptance C. Per independent tilted pair costs expected 1/C such proposals, each requiring one amplitude-prepared slice and one true step; from ordinary pi with exact f² importance weights the fractional normalization variance is (E_pi f^4-1)/k (may be huge), and no independent R sampler or label evaluator is solved here. Given exact Q_f conditional samples one can simulate its stationary path after preparing nu_f by the same pair procedure; no iid-from-one-trajectory claim. For killed f use TP25.8's actual complete-period conditioning route, with its stated expensive oracles, then separately pay the local conditional generation. No arithmetic input is substituted for state preparation.

Exact rare two-state control: pi=(rho,1-rho) with any rho>0, R=lambda I+(1-lambda)Pi_pi, f=1_rare/sqrt(rho), C=theta=lambda+(1-lambda)rho. Tilted chain stays rare, k_f=-log theta independent of log 1/rho. With lambda=e^(-a²) the physical gap closes despite arbitrarily small k_f. This is not microscopic Wilson. The parity control in TE26.2 checks the extent of conditioned entropy. For a true local **massless scalar Gaussian** temporal nearest-neighbor lattice action (spatial nearest-neighbor gradient and mass regulator m=a²), the zero-momentum oscillator frequency per step omega=arcosh(1+m²/2) ~a², so unit normalized zero-mode linear eigenfunction g has E1=1-e^(-omega)=O(a²), while omega/a->0. Its amplitude tilted stationary pair normalization C=E[|X||Y|]=2/pi [sqrt(1-lambda²)+lambda arcsin(lambda)] for standard normal zero-mode X,Y correlation lambda=e^(-omega), so C>=lambda and entropy rate tends to zero. For Gaussian local conditional laws the product and chain rule arguments hold unchanged, using finite Gaussian moments to justify entropy (for this g, f log f and log Rf are integrable under nu_f). The zero-mode occupation alone gives heat >=1/(1-e^(-u omega))->infty when u~1/a. Thus these entropy/conditional consistency results cannot imply a gap or yield the unknown physical heat upper bound from locality alone. The actual vMF force bound is SU(2)-specific; general compact simple-group extension is not asserted.

Fresh primary retrieval from original OpenAI/math pinned d8a83e95f2784780115951f4e26343f0de305676: Euclidean intro.tex 12--80 (local restrictions, independent wires additive, shared-label mean width and compatible placements), Arithmetic main.tex 432--520 (identity block survives Frobenius error; divisible-vs-real minor lower/upper estimate), Adelic main.tex 368--459 (Theorem A.1, nonnegative comparison losses sum bounded by global height), Simultaneous main.tex 683--864 (single compatible functional, laws with closed coherent support, common-scale dilation, joint convex midpoint compared by halving unwanted coefficients), Dedekind application main.tex 5813--5876 (rare activation binomial price, subtract dummy pressures, one common limiting family before differentiation). See [reading-openai](reading-openai.md) for original links. Here the concrete adaptation of the common budget is elementary **one KL of one path** paying many conditional losses; there is no arithmetic height, divisibility or adelic conclusion for real Wilson fields. The arithmetic abelian-code cut sections 6991--7084 and distinct Alpöge November remark.pdf items 8--10/12/14--16, December release/mirror modules, provenance and limitations are in the maintained R25-REPLAY and reading-alpoge/L25 records. No fresh Alpöge module retrieval by this lane, no mirror byte check/Lean replay; parallel Alpöge lane handles new reading. Neither number-theoretic claim is used.

Next concrete obligation: use TE26.7--10 to control a **common exterior law** across phases/true Perron and actual thermal endpoints, or an additional physical uniform inequality coercive in these local conditional consistency defects. A phase may satisfy almost the same local DLR specifications while remaining globally distinct; a merely small conditional entropy rate or total local KL does not control reverse endpoint entropy LP25, and replacing local boundary conditioning by full complement in the sum is false. Actual Wilson normalized heat, reverse endpoint information, nontrivial continuum matching, unique vacuum and the strictly positive physical spectral lower edge remain open already for SU(2); full general group problem separate.

The finite [diagnostic](tensor26.py) checks the normalized pair identity, entropy rate and path chain budget on a nearest-neighbor finite spin transfer, exact conditional boundary aggregation, rare-state and parity controls and Gaussian zero-mode scalings. These are same-lineage finite tests, not independent/formal verification.

## TE26.5. Full raw gauge Wilson local specification, including temporal links (stronger constants)

There is a useful extension eliminating the restriction to spatial links of the raw temporal-gauge representation. Let T_g be the actual ordinary gauge-averaged crossing transfer (one Haar gauge integration at every crossing); its positive simple top and Perron psi agree with the unaveraged ones by gauge invariance and commuting projection. Since f=|g| is physical gauge-invariant (and flat-neutral if this is imposed on g), T_g and the unaveraged T act identically on f, and the resulting ordinary normalized R_g satisfies R_g f=Rf with the same C, k_f and nu_f. Now use R_g rather than R in both stationary amplitude-tilted and same-initial reference paths. At each crossing attach the **actual** temporal-link Haar vector conditional on the two raw spatial slices: its distribution is proportional to the ordinary Wilson plaquette crossing weight, normalized by its Haar integral there. These attachments are conditionally independent between crossings given all slices, in each of the two experiments; they are the very same conditional kernel in both laws. The density ratio of the resulting augmented paths therefore remains the slice-path ratio, exactly, and their relative entropy is still L k_f. This is the actual normalized ordinary gauge Wilson path on all links, not a projected-twist ensemble (none is needed for a flat-neutral f).

In the reference law multiplying transfers and reattaching their temporal factors gives the ordinary exp(-beta H) density on the spatial and temporal links, with spatial endpoint half weights and additional factors depending *only* on the two fixed spatial endpoint slices. Thus the conditional product law of TE26.4 and the chain proof of TE26.5--6 apply to any interaction-separated interior patches, including temporal links. A temporal link at the first or final crossing is a valid active variable; it is not a spatial endpoint and no extra boundary factor depends on it. The local reference for each raw spatial **or temporal** link is now the actual ordinary Wilson vMF probability with at most six staples. The local tilted conditional laws in this extension are conditioned on all of their actual raw link boundary variables, including any temporal ones; they need not equal the earlier temporal-gauge conditional laws.

Color the finite spacetime link conflict graph of all non-endpoint spatial links and all temporal links by adjacency in a plaquette. Each link belongs to at most six plaquettes with at most three other links each, so max degree <=18 and a greedy coloring uses <=19 colors, regardless of n,L. Summing (TE26.6) across these colors gives a single 19 L k_f bound. The attached tilted law is stationary in the time variable, so for the stationary per-link local-boundary divergences Delta_e^(raw), separated by the four link orientations,

    (L-1) sum_(3N spatial e) Delta_e^(raw)
      + L sum_(N temporal e) Delta_e^(raw) <= 19 L k_f.

Let L->infty at each fixed finite cutoff. This proves

    sum_(all 4N e per time) Delta_e^(raw) <= 19 k_f <= 19 a H,
    sum_(all 4N e per time) E ||E(S_e | b_e)||² <= 228 beta k_f.  (TE26.11)

The second bound follows from the same true vMF score proof, now for *every* orientation. This includes a genuine temporal plaquette local Ward residual and improves the spatial-only constants 26 and 312 when these raw input records are used. Translation subgroup estimates hold analogously, with 19 r k_f/N for any one-link orbit of size >=N/r. Arbitrary embedded spacetime patches with b variables have the enlarged translate bound (1+19 b²) k_f/|H| by the same counting proof, since a link plus its graph neighbors has at most 19 elements. Taking this long-slab counting limit uses stationarity at the fixed cutoff and no simultaneous volume/continuum claim. All cost and massless limitations of TE26.4 continue to apply: attachment is a true normalized conditional simulation only if one uses such a sampler, and never creates independent full histories. This upgrade does not compare tilted and ordinary exterior distributions, nor solve the physical gap.
