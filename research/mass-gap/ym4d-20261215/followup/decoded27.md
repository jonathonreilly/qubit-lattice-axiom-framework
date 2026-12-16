# Own-decoded kinetic fractional moments and temporal-rich weak-cluster removal (KT27)

16 December 2026 UTC, R27 OpenAI GPT-6.2 same-lineage working derivation on the supplied PT20.1 isotropic SU(2) interpolation. New: an all-representation operator-order kinetic attenuation proves simultaneous *actual within-block* mixed-plaquette moments, with explicit constants, even for arbitrary spatial coordinate projections and the block's own Perron law. This bypasses H17/S19 four-axis folding and the extensive denominator in DR25/CL24 for these **temporal** marks. Combining with DR25.4 and DC26.5 removes the temporal-rich weak-record part of the relative decoded-channel and long-component comparison at every positive interior fugacity satisfying the strong-face threshold. The spatial-weak remainder and continuous-record transport are still real obstacles.

## KT27.1. A single exact SU(2) operator-order calculation

Let K_t be unnormalized convolution by exp[-t(1-Re q)] on probability Haar SU(2)=S^3, t>0. Peter--Weyl in degree l>=0 gives eigenvalue

    k_l(t) = (2/t) exp(-t) I_(l+1)(t),

where I_m(t)=sum_(j>=0) (t/2)^(2j+m)/(j!(j+m)!) and dimension is l+1. This is CT20.1's normalized coefficient multiplied by k_0(t); no extra dimension factor. For example from class Haar (2/pi) sin²(theta) dtheta and character sin((l+1)theta)/sin(theta), the integral of exp(t cos theta) chi_l divided by l+1 is 2 I_(l+1)(t)/t, by integration by parts and the Fourier integral or series. Thus every eigenvalue is strictly positive at t>0.

We need monotonicity in **t** of each normalized coefficient k_l(t)/k_0(t), not the order-in-l bound of CT21.2. For integer m>=1 define r_m(t)=I_(m+1)(t)/I_m(t)>0. Termwise differentiation of the convergent series gives

    I_m' = I_(m+1) + (m/t) I_m,
    I_(m+1)' = I_m - ((m+1)/t) I_(m+1),
    r_m' = 1 - ((2m+1)/t) r_m - r_m².

At t near zero r'_m(t)=1/(2m+2)+O(t²)>0. If there were a first positive t at which r'_m reached zero after a positive interval, differentiating its equation gives r_m''=(2m+1)r_m/t²>0 there, contradicting the nonpositive left derivative of r'_m at that first zero. Hence r_m is strictly increasing for all t>0. Multiplying r_1,...,r_l gives I_(l+1)/I_1, including empty product for l=0. Therefore for 0<s<=t,

    k_l(s) <= [k_0(s)/k_0(t)] k_l(t)     all l>=0.          (KT27.1)

The probability-Haar h=1-Re q density is (2/pi) sqrt[h(2-h)] for 0<=h<=2. Set s=q t with 0<q<=1 (q here a real scalar). Change variable y=q h in k_0(qt):

    k_0(qt) = q^(-3/2) (2/pi) int_0^(2q) e^(-t y) sqrt[y(2-y/q)] dy
            <= q^(-3/2) k_0(t).

Consequently the following operator-order bound holds on the full Haar Hilbert space, not just on any fixed list of low representations:

    0 <= K_(q t) <= q^(-3/2) K_t.                           (KT27.2)

At s=0 the same statement with exact scalar k_0(0)/k_0(t) follows by continuity, but the q^(-3/2) form is only for q>0. The same comparison holds for the even/odd convolution restrictions K_t^+ and K_t^- (kernels exp(-t)cosh(t Re q), exp(-t)sinh(t Re q)). Indeed these are exactly K_t followed by the orthogonal center parity projections, which commute with it. The odd kernel need not be pointwise positive; the operator is PSD. The normalized operator-order form K_(q t)/k_0(qt)<=K_t/k_0(t) is sharper than (KT27.2).

## KT27.2. Exact joint actual within-decoded thermal and Perron moments

Use spatial side n>=4, N=n³, integer period P>=4, isotropic beta>0, z,eta in [0,1] (possibly inhomogeneous but time-homogeneous eta_e per mixed cube slot); PT20.1 probability-Haar and probability-bit references. Write T=M^(1/2) C M^(1/2), C the true gauge-averaged crossing; M the bounded nonnegative multiplication of spatial signed Wilson action and spatial fugacity penalties. Allow ANY fixed spatial-slice coordinate multiplication projection G, e.g. the actual F20 decoded zero indicator, independent of temporal variables. B=G T G is PSD, nonnegative kernel. Assume r_B=||B||>0 (automatic for the actual decoded zero sector, since purely near-identity closed bits have positive weight). Let Q_G,P denote the true normalized G-restricted trace path, with fixed-cutoff Perron stationary limit Q_G,infty if top simple; otherwise the trace limit of the normalized top projection. All estimates below use Tr B^P and r_B, not the full unrestricted top. They also apply to bounded nonnegative M other than the Wilson multiplier, provided the unmarked B is fixed and has positive top.

At crossing j let S_j be any deterministic subset of mixed plaquette slots, and weaken precisely these beta couplings to q_{j,e} beta with 0<q_{j,e}<=1, leaving the spatial M and G unchanged. Denote C_j this exact crossing. In PT20.1's orthonormal spatial-bit Fourier basis v, the crossing factor is the nonnegative scalar product_p (1+(-1)^{v_p} eta_p)/2 times tensor product of K_t^{parity (d_s^* v)_e}. These factors simultaneously diagonalize by independent link representations. Temporal gauge integration is multiplication by the common commuting orthogonal vertex gauge projection; it preserves the order comparison. Applying KT27.2 within every parity pattern and multiplying the simultaneous nonnegative eigenvalue inequalities proves, even when some parity factors vanish at eta=1,

    0 <= C_j <= A_j C,    A_j=prod_(e in S_j) q_(j,e)^(-3/2).

Compress by the fixed G M^(1/2) to obtain 0<=B_j<=A_j B in operator order. No commutation of G, M or the B_j with B is used. If all temporal fugacities zero the same PSD statements hold; an incompatible forbidden marked event is zero. The ordinary Wilson crossing (no auxiliary bits) and its commuting flat-neutral projection obey the same argument.

The trace integral Tr product_(j=0)^(P-1) B_j is precisely the actual old path integral times the insertion exp[beta sum_(j,e in S_j) (1-q_(j,e)) h_(j,e)^b]. Every mixed-plaquette weight is inserted once, the spatial and cube weights and every Haar and bit reference unchanged. Each B_j is PSD, so min--max for compact PSD operators gives ||B_j||_P<=A_j ||B||_P; true common-period Schatten Holder then yields

    E_(Q_G,P) exp[ beta sum_(j,e in S_j)(1-q_(j,e)) h_(j,e)^b ]
        = Tr prod_j B_j / Tr B^P
        <= prod_j A_j.                                   (KT27.3)

The trace of a product of more than two PSD matrices need not in general be nonnegative; here it has the actual nonnegative path integral, so the absolute Holder bound suffices. All marks may be arbitrarily adjacent, simultaneous or temporally overlapping in their neighboring link variables. In particular for any M0 different actual mixed faces S, and 0<=theta<1,

    E exp[theta beta sum_(f in S) h_f^b] <= (1-theta)^(-3M0/2).

This holds uniformly in beta,n,P,z,eta and G, with no heat or denominator premise. At fixed cutoff, for an embedded fixed finite mark set pass P->infinity in the true normalized periodic path law: for a bounded local insertion kernel, extend using B^(P-l) whose normalized powers converge in Hilbert--Schmidt norm to the top projection; traces converge by HS Cauchy--Schwarz. This proves the identical moment under Q_G,infty without uniform growing-cutoff mixing. Taking one mark and theta down to zero gives beta E h_f<=3/2. A normalized Chernoff consequence (s>3/2, M0>=1) is

    Q_G(beta sum_S h / M0 >= s)
       <= exp[-M0(s-3/2 - (3/2)log(2s/3))],

by theta=1-3/(2s). The gamma-looking expression is just a bound on the actual law; no independence of face actions is implied.

## KT27.3. Joint temporal fugacity and curvature marks; low-state form

In a single crossing let D_j be a deterministic set of temporal cube slots required to be bad. For the same weakened crossing couplings, fix all corresponding syndrome bits to zero and call that kernel C_j^0. Its bit-Fourier formula is the same as before, replacing product factors for those slots by 1/2 (since the Fourier transform of the zero-only word weight is 1/2 in probability convention). Thus C_j^0 is PSD and 0<=C_j^0<=A_j C^0, where C^0 denotes the zero-only kernel at original beta in exactly the same designated slots. It is not asserted that C^0<=C in operator order: the difference can be indefinite.

The all-bad marked crossing kernel is (prod_(p in D_j) eta_p) C_j^0 U_D, with U_D the unitary translating endpoint spatial bits by the all-one word on D_j. Check by replacing b' with b'+D_j in the true crossing sum; no additional word normalization or uniform probability. U_D is self-adjoint, commutes with C_j^0. If X=(C_j^0)^(1/2) M^(1/2)G, the marked step H_j=(prod eta) X* U_D X has nonnegative kernel (not asserted PSD). Holder for X*,U_D,X gives

    ||H_j||_P <= (prod_(p in D_j) eta_p) ||X||_(2P)^2
      = (prod eta) [Tr (X* X)^P]^(1/P)
      <= (prod eta) A_j [Tr B^P]^(1/P).

In the last step compress C_j^0<=A_j C^0, apply PSD min--max, then use that the original-beta B^0=G M^(1/2) C^0 M^(1/2) G has nonnegative kernel bounded pointwise by B, so Tr(B^0)^P<=Tr B^P by integration. At a zero eta marked bad slot the actual kernel is zero. Consequently for all collections D_j and S_j, possibly intersecting in incident faces/cubes,

    E_QG [1_(all D_j bad) exp(theta beta sum_S h_f^b)]
       <= (prod_(all designated cubes) eta_p) (1-theta)^(-3|S|/2).     (KT27.4)

This extends DR25.4's fugacity-only bound with a true within-decoded action price. In particular a deterministic set of m mixed faces weak in magnitude |Re U_f|<=t<1 obeys h_f^b>=1-t on either bit and therefore

    Q_G(all m weak, all D bad) <= (prod_D eta_p) [2^(3/2) exp(-beta(1-t)/2)]^m. (KT27.5)

There is also an exact insertion norm statement: at a crossing, impose an arbitrary event contained in the all-bad event of D_j and H_S=sum_(S_j) h_f^b>=s_j. Its nonnegative marked kernel L_j is pointwise <=exp(-theta beta s_j) H_j, with H_j for the theta-weakened crossing. The norm comparison for H_j above also holds for P=infty (operator norm) using ||X*X||<=A_j||B^0||<=A_j r_B; the last inequality follows from nonnegative kernel domination tested against absolute values. For any such (possibly nonsymmetric) L_j,

    ||L_j||/r_B <= (prod eta) (1-theta)^(-3|S_j|/2) exp(-theta beta s_j).

One may also bound by 1 by pointwise domination by B. Products of these marked operators across multiple slabs, including unmarked factors, multiply the costs before the fixed-cutoff norm or common-period trace-root limit. For a general nonnegative event insertion spanning l slabs and contained in such separate crossing constraints the same norm bound follows by pointwise domination of its path integral by that product. For actual positive simple ground psi of B, R=B/r_B after Doob transform into stationary probability pi=psi² dHaar d(bits), a unit band vector f with e=<f,(I-R)f>, a real reversing-symmetric crossing event E of the stated type and marked kernel norm/r_B<=p then gives

    E_J [|f(X)|² 1_E] <= p+e,

where J is the true stationary pair law (including the hidden temporal Haar/bit variables). Indeed symmetrize endpoints and write (|f(X)|²+|f(Y)|²)/2=Re[conj f(X)f(Y)]+|f(X)-f(Y)|²/2. This is the direct AC24.2 argument with no pressure folding or unrestricted top ratio. For a sum of actions over many crossing plaquettes the resulting scaled moments have a uniform fixed-order bound plus (2 beta)^k e, by integrating the tail just as AC24.3. No claim that the one e error can be multiplied by all spatial placements.

## KT27.4. Remove temporal-rich exceptional records in the decoded lower-activation comparison

Retain DC26.5 conditions b>0, z,eta>=exp(-b beta), and t with max{2b,sqrt(3)/2}<t<1. In particular b<1/2. For the two actual experiments (thermal vs Perron or differing periods) and ANY coupling Gamma of their physical record marginals, call a face weak if either record has magnitude <t. The weak-rich event of DC26.5 is that some connected set of r+1 faces meeting fixed target face set S contains more than half weak faces. Face adjacency means sharing a cube and its max degree is <=20; use the loose bound |S| 24^(2r) for rooted connected sets. For m=floor((r+1)/4), define the residual W_space as existence of such a connected set with >=m weak **spatial** faces. If weak-rich occurs without W_space, some connected set has >=m weak mixed faces. For a particular m-subset of temporal faces in the set, all being weak in the union of records implies an assignment of each to at least one experiment where it is weak; sum over at most 2^m assignments. A coupling of the two records can correlate them arbitrarily, so do NOT multiply marginal bounds. For every assignment one record has >=ceil(m/2) specified weak faces. Its own within-block mark (KT27.5), with no cubes mandated, gives at most p_beta^ceil(m/2), where p_beta=2^(3/2) exp(-beta(1-t)/2), assume beta large enough p_beta<=1. Counting subsets by 2^(r+1), we prove

    Gamma(weak-rich minus W_space)
     <= |S| 24^(2r) 2^(r+1+m) p_beta^ceil(m/2).              (KT27.6)

This holds also when one experiment is unrestricted and the other decoded, since each has its real normalized mark bound separately. It is not an assertion of a common coupled Gibbs structure.

In DC26.5's conditional comparison |p_X-p'_X'|<=(p_X+p'_X') ell, split its weak-rich cost into the residual W_space and the preceding event. The latter contributes at most 2 times (KT27.6) after integrating Gamma (p_X+p'_X'<=2). For fixed t and any desired C0>0 choose r fixed sufficiently large after |S| to make this O(exp(-C0 beta)), with margin as beta grows. This eliminates the **temporal-rich** part of the within-decoded weak-record obstruction without division by the tiny sector fraction, for all positive interior fugacities in this range, not merely DC26.1's near-soft interval. The separate strong-error conditional-switch cost, matched target/internal-syndrome record prices and rarity-weighted continuous a comparison stay as in DC26.5; KT27.6 does not make the spatial residual disappear. For eta,z<exp(-b beta) the strong-field condition must be retuned or fails; the moment statements KT27.1--5 themselves do not require this lower-fugacity range.

There is a related improvement to the actual decoded length-K component tail of DC26.5. At fixed K>=16 and shortest period >=4K+10, if a connected bad cube component containing root f has size >=K, choose a connected set of K bad cubes containing f. There are at most 14^(2(K-1)) shapes, each using at most 6K faces. If >=K/2 cubes have all six magnitudes >=t, their preferred syndromes vanish (signed Bianchi with angles <pi/6). Each of these bad cubes supplies one strong error face, at least ceil(K/8) distinct ones (four incidences per face). Conditional on continuous fields and G-path (G independent of bits), their joint error probability is <=q_beta^ceil(K/8) with q_beta=exp[-2 beta(t-2b)], by the same single-site odds as DC26.5. Sum the assignments of one face per such cube, at most 6^K after the fields determine which cubes are all-strong. Otherwise >=K/2 cubes have a weak incident face. Choosing one per cube supplies >=ceil(K/8) distinct weak faces in the shape's boundary union. Either >=floor(K/16) of these distinct faces are temporal weak, or the shape contains >=floor(K/16) distinct **spatial** weak faces. The temporal part bounded by KT27.5 (single actual record), summing subsets <=2^(6K). Thus, putting m_K=floor(K/16) and W_K^sp the event that some rooted connected K-cube set (not required bad) has >=m_K spatial weak incident faces,

    Q_G(root component size >=K)
      <= 14^(2(K-1)) [6^K q_beta^ceil(K/8) + 2^(6K) p_beta^m_K]
          + Q_G(W_K^sp).                                  (KT27.7)

The first term is averaged only where many all-strong cubes occur; the continuous fields choose these cubes and face candidates, the conditional odds apply to each deterministic subset so chosen. This is a true thermal/own-stationary estimate. For every desired fixed exponential target, increasing K handles both explicitly estimated terms. The sole record-exception remainder is now **spatial** weak clusters. This improves DC26.5 without claiming the full within-decoded tail at the physical inverse-volume rate. No q>=2 fugacity factor has been retained in this particular bound, so it is not to be integrated to eta=0 as a uniform finite remainder without another bound (KT27.4 retains a designated horizontal root eta factor; the DC26.5 strong-bit term and residual need separate treatment near zero). For actual interior comparison z,eta above a positive exponential lower cutoff, the logarithmic integration length is at most b beta. At eta=0 use the earlier hard-axis estimates instead.

## KT27.5. Explicit obstructions, normalization, independent-replica costs

The spatial counterpart of (KT27.3) for arbitrary G is false: choose G supported where one fixed spatial face has |Re U_f|<=1/2 (a positive-Haar Borel set), independent of sampled bits. At each admitted slice h_f^b>=1/2 identically; the normalized moment E exp(theta beta h_f^b)>=exp(theta beta/2), contradicting a beta-independent bound for that G. This is an arbitrary-coordinate projection counterexample, not a statement about the actual global F20 zero decoder. The temporal proof did crucially leave M and G unchanged; spatial attenuation multiplies M by a function that need not be bounded uniformly in beta, and there is no pointwise eigenvalue multiplier argument.

Even inside the actual F20 zero label, spatial-weak-rich records are not geometrically forced to contain any weak temporal faces. On an even n periodic lattice choose static commuting raw SU(2) fields U_2(x)=exp(i (-1)^x1 alpha/2), all other links identity including temporal, with 0<alpha<pi/2 and 0<cos alpha<t. Every spatial (1,2) plaquette has angle alpha and positive real trace, all other spatial and all temporal plaquettes identity. The spatial preferred word is identically zero and the decoder is untied zero on every slice. Arbitrarily long connected runs of weak (1,2) spatial faces along axis 3 or time exist, with no weak mixed plaquettes. At any finite cutoff strict thresholds have positive-Haar open neighborhoods; setting b=0 is an admissible positive-weight bit word at all positive fugacities. This gives no lower bound on its actual normalized rarity, but falsifies deterministic conversion of every residual spatial-weak cluster into a temporal action mark.

The kinetic comparison alone cannot prove a physical gap: it holds for arbitrary multipliers with arbitrarily slow collective motion. For an explicit SU(2) one-link control use unnormalized K_beta and G=indicator of two antipodal caps of fixed angular radius delta<pi/4 centered at +/-identity. Let A be one cap, R=1_A K_beta 1_A, top r_A. For beta large, r_A>=c_delta beta^(-3/2): the constant normalized 1_A trial and for each point in the concentric cap delta/2 integrate an angular ball of radius beta^(-1/2) inside A, where the kernel >=exp(-1/2) and Haar volume >=c beta^(-3/2). The off-diagonal cap block has norm <=mu(A) exp[-beta(1+cos(2delta))] by Schur (any cross pair angle >=pi-2delta). The diagonal blocks are unitarily identical by central translation. By min--max the two leading eigenvalues of the full compressed PSD kernel lie within that off-diagonal norm of r_A (both positive at large beta), so its normalized gap in step units is O(beta^(3/2) exp[-beta(1+cos(2delta))]). For any a=exp(-d beta) with 0<d<1+cos(2delta), its physical lower edge tends to zero, and its normalized heat at u of order 1/a is at least 2-o(1). It obeys KT27.1--3 for ordinary SU(2) convolution, not a microscopic gauge Wilson counterexample. Independently a sign-trivial normalized massless Gaussian oscillator tensor factor of frequency n^-2 preserves all mixed-action and decode-mark comparisons, while its heat factor (1-exp(-u/n²))^-1 diverges at u/n bounded and its physical energy n*n^-2 tends to zero.

Every comparison costs the exact original and marked trace under a single probability reference and uses the true same-sector Perron normalization; common-period Schatten factors are a deterministic bound, not independently sampled copies. If k truly independent complete normalized paths are used, KT27.3 and KT27.4 multiply their respective probability or moment bounds and add log costs; they do not produce independent neighboring marks. A raw mixed rare indicator mean p has variance p(1-p)/k across k independent runs, so resolving a thermal-Perron difference at absolute precision epsilon/(Nu) still requires the corresponding sum of independent variances divided by k. The analytic comparison removes the inverse-sector-probability multiplier from these bounds, not the actual spatial-exponential sampler overhead of AL26/AL26P, nor the costs of genuine cross-period continuous-record coupling.

## Sources and next concrete duty

Prior-route digest: CT20.1 gives the SU(2) Bessel spectrum, CT21.2 compares order in irreducible degree, not in coupling; PT20.1 yields exact bit Fourier crossing with arbitrary temporal couplings; SR22/AC24 weaken faces by common-period folds relative to the full law; DR25.4 handles within-block mixed words by commuting bit shifts but no beta curvature price; CL24.1 loses (r_full/r_G)^l on compressed marks; DC26.5 reduces conditional switch/large-component failures to weak-rich continuous records. KT27 instead uses simultaneous scalar monotonicity in beta and does not need any full-pressure or volume/sector-fraction estimate. No priority claim.

Reuse separate exact primary reading records in R26-REPLAY, reading-openai, reading-alpoge and L25/AL26: OpenAI pin d8a83e95f2784780115951f4e26343f0de305676, Euclidean intro.tex 55--118, arithmetic main.tex 432--520, adelic 368--459, simultaneous 820--905 and Dedekind 5877--5960, and original Alpöge remark.pdf p.4 168--205 separately from the December project-zeros MIT check/source and unofficial module mirror pin e4d4ff2f8631c051f6ddfc27bb8e47996bd4ff92. No new primary/Lean replay or official mirror byte match by this worker; other lanes handle fresh exact retrieval. The concrete simultaneous comparison here multiplies positive eigenvalue inequalities in one common Fourier/gauge representation before retaining the same probability reference and compressed normalizer: no arithmetic rank, height, prime or theta/period theorem used in Wilson. The source restrictions are recorded in the previous read notes, not assumed to transfer.

[Finite diagnostic](decoded27.py) checks the Bessel/normalization inequalities over sample degrees and couplings, exact positive finite quaternion-node plus bit crossed toy matrices including mixed-word mark and noncommuting arbitrary spatial multipliers, threshold events, explicit periodic static spatial weak-field control, and gapless controls. These same-lineage finite checks do not verify the analytic argument.

Next: derive actual own-decoded *spatial* weak-cluster estimates (the temporal-rich term is now removed, the static positive-support control identifies why one cannot redirect it to kinetic marks); or attack the remaining rarity-weighted continuous magnitude/syndrome record mismatch of DC26.4/5 by joint bridge transport retaining the real kinetic moment budget. No uniform connected thermal-minus-Perron response, passing heat, nontrivial matched isotropic continuum, unique vacuum or positive physical spectral edge has been proved. This SU(2) kinetic calculation does not resolve the full compact simple-group problem.
