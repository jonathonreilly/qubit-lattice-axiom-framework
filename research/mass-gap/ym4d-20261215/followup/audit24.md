# Period-power local action bounds on the entire true slow spectral band

R24, 16 December 2026 UTC, OpenAI GPT-6.2 same-lineage audit lane; starting revision 8cd929d800cda3139aa40f3a435b9833ce044003. This strengthens the actual low-energy-state control in BC23.4/VS22 and avoids the heat-degeneracy factor in C18.5. It also identifies a precise limitation of this stronger estimate for the VT23.7 connected comparison. It is a finite-cutoff bound on the supplied model, conditional on H17.1, D19.1, S19.2–3 (ordinary and neutral), MS21.3–5, BC23.4/8 and VT23.1–4; not an independent check of those inputs.

## AB24.1. Actual moment-to-spectral-compression argument

Use isotropic Wilson SU(2), spatial torus side n>=6, N=n^3, beta>=2, action h_f=1-Re U_f, normalized Haar measures. Let A be the strictly kernel-positive PSD gauge-averaged Wilson transfer, with or without its commuting flat-center neutral projection, r=||A||, R=A/r. All these transfers have the same simple top and Perron vector as the unprojected temporal transfer before gauge averaging: the simple positive top is invariant under the vertex and flat-center symmetries. The uncompressed neutral transfer at the hard-temporal true magnetic zero point of MS21 agrees with this A up to a scalar independent of the slice coordinates. Allow also A_G=GAG, with G the neutral decoded-zero indicator of RC23; in that case r_G/r>=1-2delta, delta from MS21.4. Let R_G=A_G/r_G, retaining zero on its orthogonal complement. Write `R_*` for one of these actual normalized choices, `C_* = 1` if G is absent and `C_*=(1-2delta)^(-1)` if compressed. The spectral projection `Pi_rho=1_[rho,1](R_*)` for 0<rho<=1 has finite rank (compact at fixed cutoff).

For a nonnegative bounded spatial-slice multiplier D invariant under the symmetries projected out, use S19.3/MS21.3 in the actual uncompressed law at every period P>=6. Suppose

    E_{Q_P} prod_(j=0)^(P-1) D(X_j) <= c_P d^P,    limsup_(P->infinity) c_P^(1/P)<=1.    (AB24.1)

This is a simultaneous bound on the true periodic path probability (or its positive marked partition ratio), not a stationary one-time moment and not a sample-independence premise. Then the compact positive operator K=D^(1/2) A D^(1/2) has norm <=r d: its trace power equals the marked loop integral, by cyclicity and positivity of the actual path kernel. The P-th trace root tends to the norm, as for every positive compact Hilbert–Schmidt operator with nonzero top (zero operator trivial). Both limits are at fixed finite n,beta. The case of neutral flat-sign averaging uses precisely the neutral path law, including the flat twist, and no physical limit in P. Since D and G commute, norm of the compressed analogue is at most ||K||. Hence

    ||D^(1/2) R_* D^(1/2)|| <= C_* d.

Use R_* >= rho Pi_rho in positive-operator order, and the equality of norms of B*B and BB* for B=D^(1/2) Pi_rho. This gives

    ||Pi_rho D Pi_rho|| <= C_* d/rho,
    ||Pi_rho D Pi_sigma|| <= C_* d/sqrt(rho sigma).             (AB24.2)

The second follows by bounding the two factors D^(1/2)Pi_rho and D^(1/2)Pi_sigma separately. More generally an arbitrary measurable complex multiplier b with |b|<=D obeys the latter inequality by factorization through D^(1/2), including D=0 sets with b=0. Thus the same bound applies to arbitrary off-diagonal matrix elements between normalized vectors in different positive low bands, not just diagonal squared eigenvectors or the vacuum, regardless of their supremum norms or the rank of either band. There is no factor of Tr R^u in (AB24.2), unlike C18.5. In particular for an event B with every-slice simultaneous occurrence <= c_P p^P the multiplication 1_B has band compression <=C_* p/rho. A rare stationary event alone does not imply this.

### Actual local action moments, arbitrary face sets

Fix a deterministic set S of distinct purely spatial faces on one slice and let D=exp(t beta sum_(f in S) h_f), 0<t<1. The repeated copies of S are all distinct on P slices. S19.3 (last two paragraphs of section S19.1), with weakening beta -> (1-t)beta, and ordinary Wilson H17.1 lower/upper ratio give

    d=K_t^|S|,   K_t<infinity absolute for each fixed t.

Explicitly in the four-axis fold the terminal has all faces in an orientation weakened. The normalized terminal partition ratio is at most Z_W((1-t)beta)/Z_W(beta), whose V-th root is <=K_t by H17.1 (when (1-t)beta<2 use bounded action/finite beta and enlarge K_t). The unmarked terminal has ratio exactly one and the probability of any terminal mark in the geometric mean is <=P|S|/V. For neutral projection copy the norm-one flat seam only in the first time-axis fold as S19.3 states; prefactor 8 is outside the powers and disappears in the root. Alternatively t=(beta-1)/beta uses MS21.3 or ordinary S19.3 at attenuation 1, with K=C beta^(9/2). A sharper rate at **full beta** follows from D19.1: removing each repeated spatial face coupling entirely is the insertion exp(beta sum h_f). The ordinary full period partition ratio is bounded by [C beta^(3/4+9/(2 min(n,P)))]^(P|S|). In the neutral case each flat seam twist is a particular binary frustration word b in D19.1, supported on temporal faces; spatial marks do not cross this seam. The actual neutral denominator is at least the untwisted Z_W/8 by its positive eight-sector average. Sum all eight numerator sectors with their own 1/8 weights, each bounded by D19.1 relative to Z_W. The factor 8 is therefore outside the repeated product and annihilated in the trace-root limit. With n,beta fixed and P->infinity the sharper bound is d=K_full^|S|, K_full=C beta^(3/4+9/(2n)). If compressed, apply precisely the same numerator transfer bound and C_* normalization once. No new moment dependence on P. This gives actual local Gibbs-type moment control in EVERY unit low-band vector:

    E_{|v|² dx} exp(t beta sum_S h_f) <= C_* K_t^|S|/rho.
    E_{|v|² dx} exp((beta-1) sum_S h_f) <= C_* (C beta^(9/2))^|S|/rho,
    E_{|v|² dx} exp(beta sum_S h_f) <= C_* K_full^|S|/rho.   (AB24.3)

The same bounds apply to the absolute off-diagonal form with denominator sqrt(rho sigma) in place of rho. For example every individual scaled Wilson plaquette chord sqrt(beta)|1-U_f| has q-th moment at most (C sqr(q))^q C_*/rho for q>=2 by the elementary exponential moment inequality and h_f=|1-U_f|²/2. This is an actual unbounded-polynomial-in-beta observable estimate on normalized L² states, not merely the vacuum moment or a bounded test. It covers the ordinary full gauge-projected Wilson transfer (not only magnetic/flat neutral) using ordinary S19.3. On the original temporal kernel without gauge averaging use BC23.8 to restrict the band rho>exp[-c/(1+6 beta)] (decrease c if needed): all noninvariant gauge isotypics then have top strictly below rho. For such rho the band equals the gauge-invariant band already treated; no assumption of reflection positivity of a temporal-gauge-fixed periodic density is required.

## AB24.2. Removal of the bad-staple caveat for arbitrary slow states

Here use the *uncompressed* ordinary temporal transfer stationary law pi and P of BC23 (not a comparison between different ground states). For unit f in its gauge-invariant band rho, v=psi f where psi is its normalized Perron vector in Haar L² is the unit v of AB24.3. Hence the actual state law pi_f=|f|² pi is precisely |v|² Haar. No boundedness of f, and no lower bound on the stationary pi density uniform in volume. Fix a link e with a=a(x_-e) its four spatial staple sum in BC23.1; A=|a|<=4. For 0<s<4, B_e={A<4-s} is measurable from the exterior. Because a dot u=4-sum_(f contains e)h_f for actual link value u, B_e implies sum h_f>s for every completion of the link. Applying AB24.3 to the four incident faces yields

    pi_f(B_e) <= p_s/rho,
    p_s = min{1, K_t^4 exp(-t beta s), K_full^4 exp(-beta s),
              (C beta^(9/2))^4 exp(-(beta-1)s)}.   (AB24.4)

Here t is arbitrary fixed 0<t<1; the minimum can be taken over any of the proved bounds. This estimate also holds with C_*/rho in a compressed band for the state's exterior mass, but BC23.4 itself only proved for the uncompressed P. In particular in the uncompressed law, the *bad* contribution to conditional variance is <=p_s/rho: on B_e, Var(f|x_-e) <= E(|f|²|x_-e). On the good exterior use BC23.4 with the decreasing Delta(A) of BC23.1,

    E_pi Var_pi(f|x_-e)
      <= C (1+beta)^5 exp[beta Delta(4-s)] E_P(f) + p_s/rho.   (AB24.5)

For eigenfunction of lambda>=rho, E_P(f)=1-lambda; for a unit vector in the band E_P(f)<=1-rho. In particular for any fixed c>1/2 and rho>=1-exp(-c beta), select fixed 0<s<4-sqrt(2) small enough that 2/(4-s)<c. Then the right side tends to zero exponentially in beta, uniformly over every unit vector in that band, irrespective of volume. This improves the activation threshold 2 (unweighted BC23.4) to arbitrarily above 1/2 without assuming normalized slow-state uniform integrability. The separate issue is collective: summing this bound over all 3N links still pays 3N. BC23's weighted inequality alone does not give a gap.

Additionally the actual total bad-staple occupancy is controlled without multiplying the failure probability by the number of slow states. Color the 3N spatial links by adjacency of sharing at least one common spatial plaquette. Degree <=4*3=12, hence at most 13 colors by greedy coloring (pad empty classes). In a deterministic subset L within one color the four incident faces for each link are mutually disjoint between links. Joint bad B_e on L therefore costs sum of distinct face actions >s|L| and |S|=4|L|. AB24.3 gives spectral state probability <=C_* p_s^|L|/rho, including the trivial capped p_s=1 case. If X_j counts bad links in color j, of size M_j, expand the generating function as a positive sum over subsets L. For h>=0,

    E_{pi_f} exp(h X_j) <= (C_*/rho)[1+p_s(e^h-1)]^M_j.

In the compressed case pi_f means simply the corresponding normalized Haar state density, not the uncompressed stationary wave function. By common-law 13-factor Hölder, if X=sum_j X_j,

    E exp(h X/13) <= (C_*/rho)[1+p_s(e^h-1)]^(3N/13),
    Pr(X/(3N)>=q) <= (C_*/rho) exp[-(3N/13) KL(q||p_s)],   p_s<q<=1.      (AB24.6)

Here KL(q||p)=q log(q/p)+(1-q) log((1-q)/(1-p)), with the continuous boundary convention. The 13-Hölder price is paid even though fields in separate classes may be completely dependent. This controls typical staple abundance in all spectral states at once (diagonal; indicator of the aggregate event also has the band form bound with this tail by the same positive quadratic form argument). For the sum of bad-exterior weighted conditional variances in uncompressed pi, the direct bound is <=3N p_s/rho. No claim of sample independence over space or volume-uniform sum in unnormalized units.

## AB24.3. Exact neutral tube low-band forms and failure of a direct connected comparison

In compressed true zero neutral A_0, set R=A_0/r and F=exp(-2 beta Re U_f), J=R^(1/2) F R^(1/2). VT23.1–4 gives ||J||<=v_adj,n/(1-2delta)=:q_beta, with the actual normalized top. For fixed ell>=1 define the bounded kernel insertion

    K_ell= F R F ... R F   (ell factors F).

Then J^ell=R^(1/2) K_ell R^(1/2) exactly, all operators bounded at a fixed cutoff. Inversion of R^(1/2) is used **only on** bands [rho,1], [sigma,1]. Thus

    ||Pi_rho K_ell Pi_sigma|| <= q_beta^ell / sqrt(rho sigma).    (AB24.7)

For a diagonal eigenvector of eigenvalue lambda this is the actual ell-slice insertion with the ell-1 temporal crossing factors, and the bound is q_beta^ell/lambda. Its off-diagonal matrix elements also obey (AB24.7). The natural period trace with ell marked consecutive slices is Tr(J^ell R^(u-ell))/Tr(R^u), not Tr(K_ell R^u)/Tr(R^u); the exact exponent matters. Dividing each spectral diagonal of J^ell by lambda^ell instead writes a thermal mixture with weights lambda^u on nonzero eigenvalues, and the band-normalized forms are controlled by q_beta^ell/rho^ell. Positivity and the true top do not force these diagonal values to be *equal to the vacuum's*. Consequently AB24.7 alone does not make the difference o((Nu)^(-1)) for the short ell in VT23.7. Do not replace every energy eigenstate by the Perron state on a local observable.

### A finite strictly positive PSD massless countercontrol with bounded heat

This is a new scoped test of that last inference, not a four-dimensional Wilson model. Use colors c in {+,-} with stationary weights w=(3/4,1/4) and K(c,c')=lambda 1_(c=c')+(1-lambda)w(c'), 0<lambda<1. Attach a bit b in {0,1} independently **conditional on the full color path**, with q_+(1)=p/4, q_-(1)=p, 0<p<1. The actual slice probability is pi(c,b)=w(c) q_c(b). The transfer on Euclidean counting space is the conjugated reversible kernel of (c,b)->(c',b') sampled with K(c,c') q_c'(b'), namely

    T((c,b),(c',b')) = sqrt(q_c(b)) S(c,c') sqrt(q_c'(b')),
    S = lambda I +(1-lambda)|sqrt(w)><sqrt(w)|.

This is strictly entry-positive, PSD with eigenvalues 1,lambda,0,0 because the embedding L(c)_{c',b}=1_(c=c')sqrt(q_c(b)) is isometric. Its unique actual Perron vector is L sqrt(w). Its nonzero spectrum and heat at any u>=1 are exactly 1+lambda^u. For the mark B={b=1}, conditional on the actual color loop every bit has probability <=p independently at different times, so every-slice event costs <=p^u with its true normalization, and all-band operator bounds AB24.2 hold. Yet the excited state is L(sqrt(w_-),-sqrt(w_+)) and the diagonal mark values are

    b_0 = (3/4)(p/4)+(1/4)p=7p/16,
    b_1 = (1/4)(p/4)+(3/4)p=13p/16.

The exact one-slice thermal-minus-Perron difference is

    E_u B - E_infty B = (3p/8) lambda^u/(1+lambda^u).            (AB24.8)

At spacing a=1/n, u=n, lambda=1-n^-2 and p=exp(-gamma beta), n=exp(c beta+o(beta)), fixed c,gamma>0, the physical edge n[-log lambda]->0 and the actual heat tends to 2 (uniformly <=2 even before cutoff). The difference divided by p tends to 3/16, not zero, and multiplying by a putative Wilson factor Nu=n^4 diverges for gamma<4c. This shows why even uniform rare mark control over the *entire* slow spectral band together with an absolute finite-heat budget does not itself give connected cancellation. The bit and slow color are coupled by the different q_c. No spatial-locality or actual Wilson sign-flip claim is made for this countercontrol.

If the complete actual toy-period mark law is tilted by eta^sum b with 0<eta<=1, the exact raw partition ratio is Z(eta)/Z(1), where Z(eta)=Tr[(D_eta^(1/2) T D_eta^(1/2))^u] and D_eta(c,b)=eta^b. The normalized likelihood is eta^sum b times Z(1)/Z(eta). Its chi-square-plus-one is Z(eta²) Z(1)/Z(eta)²; it lies between 1 and [1-p(1-eta)]^(-u), since conditional mark probabilities <=p, eta^sum b<=1, and deleting a bit never changes the color-loop reference. The reverse chi-square-plus-one uses Z(eta^-1) Z(eta)/Z(1)^2. There is no free independent replication: k independent complete periods raise each chi-square-plus-one to the k-th power; repeated readings of the same color path do not. This scope records an actual normalized toy cost rather than claiming a polynomial Wilson sampling bound.

## Reading record and next hard use

Prior branch searches: compress18 C18.5 needed Tr(R^u), SV22.2 used every-slice compression for wrong magnetic labels, MS21.3 supplied actual fixed-sector simultaneous marks, BC23.4 left rare bad exteriors of arbitrary normalized slow states open. S19.3 explicitly covers ordinary and neutral Wilson. RC23 made decoder surgery robust for the stationary law; AB24.2 extends to every slow state without a finite-heat premise. Fresh literature or PR novelty is not claimed. Reuse the separate OpenAI Euclidean/arithmetic/adelic/simultaneous/Dedekind source locations and November Alpöge original vs December release in R23-REPLAY and ALP23; this lane has imported no arithmetic claims and did not reread those primary texts. The adaptation is the common actual normalized trace-root restriction, not an independent replica or an arithmetic rank transfer. [Finite diagnostic](audit24.py) checks the positive-operator bound (including off-diagonal cutoffs), actual mark transition model, and exact normalized moment formulas. Same-lineage only.

The new uniform low-band bad-staple exclusion closes the local uniform-integrability gap of VS22.7 **conditional on the prior estimates**; it does not control coherent collective modes. Use AB24.6/7 in a genuinely joint boundary conditional comparison or derive actual near-equality of the local virtual-tube spectral diagonals, including their compact tails. The compressed stationary measure's local action estimates do not establish the BC23 conditional dynamics on it. Nontrivial matched construction, physical vacuum uniqueness and a positive lower spectral edge remain open even for SU(2); the general compact simple group problem remains separate.
