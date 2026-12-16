# Translation-character phase lifts and masked-action-free readings (TP24)

16 December 2026 UTC. OpenAI GPT-6.2, R24 tensor lane; same-lineage working argument. This supplies a restricted version of the **unproved fixed-box multiplicity premise** of [TC23](tensor23.md), and a normalized projected comparison escaping [TM23](tensor23-mixed.md)'s full action-likelihood cost. It applies to nontrivial high-order spatial translation characters. Neither a Wilson spectral gap in the translation-invariant sector nor a uniform physical heat budget follows. No continuum construction is assumed in the finite inequalities.

## TP24.1. Nonlinear isometric phase lifts on the actual physical transfer

Fix any finite isotropic Wilson spatial torus of integer side n>=4, beta>0, with the gauge and flat-center-neutral projection as in ALP23.2 and BC23. Let the positive compact transfer T have actual Perron top r and unit strictly positive Perron vector psi. Take probability Haar on spatial links. Its stationary probability and Markov transfer are

    pi(dx)=psi(x)^2 dx,
    R(x,dy)=T(x,y)psi(y)dy/(r psi(x)),
    J_u(dx,dy)=pi(dx)R^u(x,dy),       u>=1 integer.

The usual central temporal convolution, gauge average, neutral average and positive spatial half weights give a symmetric PSD kernel. Strict positive kernel gives a simple top. R is self-adjoint PSD in L2(pi), fixes constants, and is unitarily equivalent to T/r. Use the neutral gauge-invariant Hilbert space H. All the spatial translations preserve these invariance constraints, commute with T and fix psi (positive simplicity), hence preserve pi and commute with R. This is the actual Wilson transfer with its genuine top, not a conditional resampling chain. None of the local masks/decoder estimates is needed here.

Suppose f in the complex H has pi norm one and transforms by a **nontrivial** translation character chi:

    f(gx)=chi(g) f(x)     for all spatial translations g (pi-a.e.).

The order q of chi is in [2,n] (the image of chi is the group of qth roots, since every spatial translation has order dividing n). Define, for each nonzero integer k,

    L_k(z)=|z| exp(i k arg z),   L_k(0)=0,
    f_k=L_k(f).

Unlike z^k, this phase lift preserves the size, even for unbounded L2 f. For z=rho exp(i theta), w=sigma exp(i phi), its exact squared difference is

    |L_k(z)-L_k(w)|^2=(rho-sigma)^2+4 rho sigma sin^2(k(theta-phi)/2)
                      <= k^2 |z-w|^2,                    (TP24.1)

using |sin(k t)|<=|k| |sin t|; valid also at zero. Therefore f_k lies in H, has norm one, and transforms by chi^k. For any set of integers k distinct and nonzero modulo q these functions are orthonormal and centered: pi invariance makes each unwanted inner product equal to itself times a nontrivial character. There is no product-of-independent-fields assumption and no moment beyond L2. Lifting into distinct characters is essential.

Set d_u=1-<f,R^u f>_pi. In the actual common stationary lag-u probability J_u, its exact Dirichlet identity and (TP24.1) give

    1-<f_k,R^u f_k>_pi
       = (1/2) E_(J_u) |f_k(X)-f_k(Y)|^2 <= k^2 d_u.     (TP24.2)

In particular 0<=d_u<=1 by PSD. The same identity holds for every integer u at each fixed beta,n; no limit in u was exchanged. J_u is the Perron stationary two-endpoint law, not a finite circle with a replaced trace denominator. Each f_k can be approximated at fixed cutoff by bounded invariant slice functions (truncate modulus and average gauge/translation character if needed); the reflected estimate belongs to the true equal-slice state via R^(u/2). This does not prove those globally supported functions have matched local continuum representatives.

For k=1,...,K<q, the vectors R^(u/2)f_k are orthogonal and have squared norms >=1-k^2 d_u. Hence, writing M(u)=Tr_H R^u (finite u>=2 by the Hilbert-Schmidt kernel),

    M(u)-1 >= sum_(k=1)^K (1-k^2 d_u)_+.                (TP24.3)

Indeed trace of the positive operator is at least the sum of diagonal entries on any orthonormal family, including the vacuum 1. The same estimates give at least K positive eigenvalues of R at least 1-K^2 d_1 whenever K^2 d_1<1: each of the K distinct character sectors has top at least <f_k,R f_k>, attained by compactness. In physical units of lattice spacing a, each such energy is at most -a^(-1)log(1-K^2 d_1). One can use signed k in {-K,...,-1,1,...,K} if 2K<q, giving twice as many; use the least absolute representative for each nontrivial character power. No charge here is a gauge-orbit representation (those were bounded in BC23); these are actual **neutral** physical momentum characters.

## TP24.2. A conditional fixed-box exclusion, and why it is restricted

If M(u)-1<=B at any u>=2 and q>floor(2B)+1, choose K=floor(2B)+1. Since K/2>B, (TP24.3) implies

    d_u > 1/(2 K^2).                                    (TP24.4)

For a true transfer eigenvector f of eigenvalue lambda, d_u=1-lambda^u. In a family of matched *fixed physical boxes*, a->0, u=ceil(t/a) for fixed t>0, a cutoff-uniform heat bound B would then give a positive uniform physical edge on all character sectors of order >floor(2B)+1 (asymptotic edge at least -log(1-1/(2K^2))/t). More strongly, if a sequence has q->infty and -a^(-1) log lambda ->0, then for every fixed K the K-vector reflected Gram approaches I_K in trace norm, by TP24.2 and orthogonality; (TP24.3) forces M(ceil(t/a))-1 -> infinity. This verifies a **restricted instance** of the conjectured TC23 multiplicity transfer for high-order momentum, without unproved arithmetic-to-physics transfer and without any cutoff-uniform L4 of f. On prime spatial side n, every nonzero momentum has order n; no assumption allowing passage to a prime subsequence of a specified matched construction is made.

The critical qualification: the uniform trace budget B at that physical fixed box is not known. H17.2 only gives log M<=C n^3+O(log beta), unusable here with q<=n. Nor does a hypothesized zero gap in infinite physical volume imply existence of slow high-order character eigenvectors on one fixed physical box. The translation-trivial sector is untouched even if B were proved. Momentum characters of bounded order also do not generate unbounded multiplicity. In a relativistic massless model fixed-box nonzero momentum generally has positive energy of order 1/box-side, so TP24.2 need not trigger a contradiction. These limitations are load-bearing, not removable just by amplifying tensor powers.

## TP24.3. Exact projected comparison retaining a translation phase and erasing invariant action

Fix the *same* gauge-neutral f from one Wilson law at the common spatial mesh and a translation g with chi(g)=exp(2 pi i/q). Use a common version of f on the raw slice (symmetrize on the finite translation group). All finite Wilson stationary or finite complete-period measures here are absolutely continuous with positive relative densities, so null sets in the character identity cause no problem. Consider any family of actual normalized Wilson laws on that same mesh invariant under g, including homogeneous couplings and time-stationary masks invariant under g when they have positive transfers. For finite circles the complete path law uses its own Z; for stationary experiments each uses its own pi and r. Do **not** identify these two types at growing cutoffs.

For z=f(x) !=0 let b(x)=floor(q arg(z)/(2 pi)) mod q using half-open bins, so b(gx)=b(x)+1 mod q. Choose M>0, p in (0,1/2], write h(x)=min(1,|f(x)|/M). At each recording output the q-label Y=b(x) with probability p h(x), otherwise a uniform label. If f=0 then h=0, so b is immaterial. All auxiliary noise is fresh independent conditional on the fields. Since h is invariant and the activated label is equivariant, the one-label distribution is **exactly uniform** under every such law. More: it is uniform even conditional on every full-path translation-invariant variable, including the entire homogeneous masked-action statistic S_alpha of TC23/TM23. To prove it integrate P(Y=j|x) against any bounded invariant test; diagonal translation cycles all j with their integrals equal. Thus this single-time readout does not retain the masked-action sufficient statistic and its one-time normalized likelihood cost is literally zero, even when the full-field D2 is extensive.

For a genuine common lag pair (or a pair in one finite periodic path), use independent readout noise at the two slices but retain the actual joint field. Under each invariant law its joint label law has exact decomposition

    P=(1-w_P) U+w_P L_P,     0<=w_P= p^2 E[h(X)h(Y)]<=p^2,

where U is uniform on q^2 label pairs and L_P has uniform marginals (if w_P=0 it is irrelevant). Indeed the case of two activated deterministic labels has probability w_P and uniform marginals under simultaneous translation, whereas each of the three remaining cases has independent uniforms on both coordinates after field averaging: either both labels use fair noise, or the one activated label is individually uniform even after weighting by the two scalar activation probabilities, which are invariant. No independence of the two field slices enters.

Every coupling L of two uniform q-marginals obeys sum L^2/U<=q, since L(i,j)<=1/q. Therefore for any two such actual label-pair laws P,Q

    chi^2(P||Q)
       <= ||P-Q||^2_{L2(1/U)}/(1-w_Q)
       <= 4 p^4 (q-1)/(1-p^2),
    D2(P||Q) <= log[1+4 p^4 (q-1)/(1-p^2)].             (TP24.5)

Here ||v||^2_{L2(1/U)}=sum v(i,j)^2/U(i,j); subtract U before applying the triangle inequality. The symmetric direction has the same bound. This is an actual projected-law upper bound independent of beta, all spatial face couplings, four-volume and common period length except the alphabet q<=n. Fixed p has at most logarithmic D2 in n, exponentially better than the full projected-action lower cost of TM23 for a fixed homogeneous mask. The zero one-point cost does not imply two-point equality. For direct importance averaging with exact projected likelihood available, k **independent full field experiments** with their fresh readout noise have usual fractional variance <=4p^4(q-1)/[(1-p^2)k]; their D2 costs add for the product of k readouts. This is not a bound on the computation of the likelihood or cost of obtaining independent samples from Wilson. Taking many times of the same field is not independent replication.

Does the cheap pair readout retain physical norm? At the source stationary Wilson law let C be the conditional expectation map from L2(uniform labels) to L2(pi) and e_k(j)=exp(2 pi i k j/q). Then C e_k= p h exp(2 pi i k b/q) for nonzero k mod q, and the exact normalized pair prediction is C^* R^u C. Assume just for this bounded sampled readout that E_pi|f|^4<infty. Write B4=(E_pi|f|^4)^(1/2) and let epsilon_k=B4/M+2 pi |k|/q. By clipping and phase rounding,

    ||(M/p) C e_k-f_k||_2
       <= ||(|f|-M)_+||_2 +(2 pi |k|/q)||f||_2 <= epsilon_k.

Here the clipping term squared <= E|f|^4/M^2. Combining with TP24.2 and contraction of R^(u/2),

    <e_k,C^* R^u C e_k> >= (p/M)^2
         (sqrt((1-k^2 d_u)_+) - epsilon_k)_+^2.           (TP24.6)

Different k again have distinct characters, so the corresponding prediction Gram off-diagonal entries vanish. For K<q with q>=16 pi K, d_u<=1/(4K^2), M>=8 B4, all k=1,...,K have squared reflected norm >=p^2/(4M^2). At a fixed finite cutoff the actual eigenfunction is continuous by the bounded continuous positive transfer kernel and its eigen-equation with lambda>0, and thus has finite B4. A cutoff-uniform B4 is **not known**. If it were uniform for given slow modes then fixed p and M give a nontrivial normalized physical-overlap readout for any fixed K with high character order. This nontriviality statement refers to reflected L2 norm at that cutoff, not existence of a matched local observable. Direct deterministic TP24.2 needs no B4 condition; TP24.6 is an extra bounded-reading implementation.

TP24.5 does not establish target signal retention or closeness for fixed p, nor does it imply its spectral multiplicity is shared across parameters. Making p scale like q^(-1/4) bounds D2 uniformly, but the lower bound (TP24.6) for each fixed Fourier signal scales down like q^(-1/2). Even making both costs small by sending p to zero cannot be substituted for a nontrivial matched norm.

## TP24.4. Controls and next obligations

* Exact abstract slow zero-momentum counterexample: take a reversible Markov two-state factor Q=lambda I+(1-lambda)Pi_uniform on {+,-}, tensor the rank-one uniform refresh on the q spatial labels. Translation acts by shifts on the latter factor. The full kernel is strictly positive, PSD, vacuum simple; all centered slow spectrum consists of the one translation-invariant eigenvalue lambda. Take lambda=e^(-a^2); physical edge a->0 vanishes but M(ceil(t/a))-1<=1 uniformly, for arbitrary q->infty. This falsifies generalizing the TP24.2 implication to every slow vector using only positivity, stationarity and spatial symmetry. It is not the microscopic Wilson theory.
* Rare-state readout control: states (b,j), b in {0,1}, j in Z_q, stationary pi(1,j)=rho/q, pi(0,j)=(1-rho)/q. Q is identity on each rare state (1,j) and uniformly refreshes j within the b=0 sector. Take R=lambda Q+(1-lambda)Pi_pi, a strictly positive PSD reversible Markov kernel. The translation eigenfunction f(1,j)=rho^(-1/2) exp(2 pi i j/q), f(0,j)=0 is unit, lambda-eigen with order q. All phase lifts survive exactly lambda^u, while the readout with h(1,j)<=1 and h(0,j)=0 has every nonzero Fourier reflected norm <=p^2 rho lambda^u. As rho->0 this goes to zero while TP24.5 still holds and the character Gram for f_k remains nondegenerate. Thus uniform L4/control of rare amplitudes truly matters for this bounded projected readout. This is not an actual Wilson counterexample.
* Massless scalar test: on a box of n^3 spatial sites take a regulated free oscillator field, lattice frequency omega_k=arcosh(1+(m^2+4 sum sin^2(pi k_i/n))/2). At nonzero smallest momentum (1,0,0), the stationary normalized complex sine/cosine Gaussian coordinate is a translation eigenfunction with lambda=e^(-omega_k) and q=n, E|f|^4=2. Its ordinary kth holomorphic oscillator excitation has energy k omega_k, compatible with TP24.2. At fixed physical box s=n a and m=o(a), omega_k/a ->2 pi/s, not zero: the hypothesis needed for a fixed-box multiplicity contradiction is absent. In expanding physical boxes one can take n a->infty and m=o(a) so the physical frequency tends to zero, but actual normalized heat is then unbounded (already the occupations of this mode give geometric series >=1/(1-e^(-u omega_k))). Both deterministic and bounded projected comparisons are compatible with masslessness.
* Tensor replication does not repair the zero-momentum issue: if cyclically permuting q independent systems provides new translation-like labels, their true heat is M(u)^q, not a uniform budget at one original box. That is a different Hilbert space.

Next concrete attack: exploit actual isotropic spatial locality to control the **translation-invariant slow sector** (e.g. an energy-controlled localized/radial readout or comparison of actual long-wavelength transfer modes with zero momentum), and separately prove a cutoff-uniform heat budget for a matched physical box. Finding high-order nonzero momentum slow modes, uniform B4 or a deterministic phase lift alone does not solve either. For the probabilistic transfer track, establish genuine target overlap on a common f across couplings after erasing action, not just a low projected likelihood cost. This result is only a finite-cutoff/conditional restriction in SU(2); no proof of nontrivial matched continuum, physical unique vacuum, mass gap, or extension to the general compact simple group problem.

## Source scope and checks

At the OpenAI/math original pin d8a83e95f2784780115951f4e26343f0de305676 directly reread Euclidean intro.tex 12–100 (restriction, shared label mean-width price, common-label appending not independent wires), Arithmetic main.tex 432–520 (identity block/Frobenius norm survival, minor divisibility versus size), Adelic main.tex 368–459 (Theorem A.1 sum of expected losses controlled by height), Simultaneous main.tex 781–864 (closed common support, scaling same sample, midpoint simultaneous convexity), Dedekind application main.tex 5813–5876 (activation and dummy pressure removal, common ultrafilter before differentiation). Exact links are in [reading-openai](reading-openai.md), [tensor23](tensor23.md). The adaptation here is one common-index phase restriction preserving multiple character directions on the same actual normalized transfer, separating erased costs from the surviving common-period Gram. No arithmetic product formula, divisibility, zeta result or geometric functional is asserted for Wilson.

The original Alpöge November remark.pdf pp.1,3,4 (multiplicity by iterated lifts and a common period) and the distinct December Alpöge–Anonymous–Claude release module record are retained from [reading-alpoge](reading-alpoge.md) and [ALP23](alpoge23.md); see lead/lift lane for fresh primary reading. The December unofficial mirror at e4d4ff2f8631c051f6ddfc27bb8e47996bd4ff92 was not byte-verified or replayed. TP24 uses no arithmetic/theta-lift theorem from either release. The nonlinear deterministic phase operation is not the signed spectral-filter lift of ALP23. It pays k^2 in the true temporal Dirichlet form rather than sampling signed histories.

Targeted branch grep for phase powers, translation-character multiplicity and momentum heat found no corresponding lemma; [center8](center8.md) uses different flat-sign center labels, [ward21](ward21.md) conditional noisy labels and martingale rank, [tensor23](tensor23.md) the unproved fixed-box multiplicity premise, [alpoge23](alpoge23.md) spectral filtering. Default-branch GitHub code query "translation character phase powers Dirichlet eigenfunction" returned no files; broad open-PR query "momentum multiplicity phase" returned unrelated old recovery indexed notes, no matching proof identified. Standard Markov Dirichlet contraction identity can also be found in Aldous–Fill, Reversible Markov Chains and Random Walks on Graphs §3.6.1 (https://www.stat.berkeley.edu/~aldous/RWG/Book_Ralph/Ch3.S6.html); targeted literature search identified this conventional identity but no matching Wilson multiplicity application. The derivation above is self-contained; no priority claim. [Diagnostic](tensor24.py) tests phase-power geometry including zeros, exact reversible finite common lag and projected pair identities/costs, rare amplitude and zero-momentum controls, massless dispersion. Same-lineage finite diagnostics are not independent or formal verification.
