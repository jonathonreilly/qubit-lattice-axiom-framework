# Multiscale soft gauges lower the actual reverse-endpoint sewing cost

R26, 16 December 2026 UTC, OpenAI GPT-6.2 same-lineage working deduction. This is a new actual estimate for LP25.1, not a mass-gap proof: the crude upper price O(beta N) in the true normalized reverse information is improved to O(N exp(C sqrt(log beta))) for both ordinary and flat-neutral Wilson circles, by a smooth randomized **multiscale gauge** and exact gauge-integrated path comparison. The estimate is still extensive in the spatial volume N=n^3. In particular no physical uniform LP25 bound results, and a separate free-field calculation rules out merely spreading deterministic replica rotations across a physical time interval as an adequate remedy.

## RQ26.1. Rectangle moment, including neutral one-slice marginals

Work with probability Haar on all links, SU(2) unit quaternions, h(q)=1-Re q=|1-q|^2/2. Use n>=4 and temporal period u=2s>=4 as in L25; T is the actual positive gauge-averaged transfer, W=T or T Pi as in L25, and the actual thermal one-slice marginal is mu_W(dx)=W^u(x,x) dx/Tr W^u. No stationary substitute. Our moment input is the ordinary rectangular bound (W10.6, ward10, with H17.3, heat17) for all nonwinding spatial coordinate rectangles R of side lengths a,b<=n/2:
    
    E_muT |1-U_R|² <= C0 ab/beta.                            (RQ26.1)

Where the right side exceeds 4 the trivial bound suffices. This is conditional on the existing ordinary reflection/positive charged-transfer proof of W10.6 and its uniform single-plaquette premise H17.3, not a new independent audit. Only rectangles of lengths at most n/2 on a single slice are used (symmetry between rectangular axes in that proof is a Hilbert-space exchange, not a change of torus lengths for our estimate).

The same bound with eight times C0 holds for **neutral one-slice** mu_W. Indeed Pi commutes with T and 0<=Pi T^u<=T^u as positive operators. For every nonnegative bounded slice multiplication F, Tr(F Pi T^u)<=Tr(F T^u), by positivity after conjugation with F^(1/2). The genuine neutral partition Tr Pi T^u>=Tr T^u/8 because Pi is the eight-element average and every twisted partition is positive (real Wilson weight with central-sign seam). Divide by true denominators. This gives mu_(T Pi)<=8 mu_T as measures on **one slice**. It does not give a domination of entire neutral path density or each normalized fixed-twist sector by the ordinary law, nor does it assert reflection positivity of a projected loop after turning its rectangle axes. An arbitrary local nonnegative single-rectangle action is allowed in this domination.

## RQ26.2. Soft gauge extension between geometric scales

We first give a lemma for any probability law of SU(2) spatial edge configurations satisfying (RQ26.1) with parameter B in place of beta (B need not be a coupling). Let the cubic torus have side n divisible by integer L>=2, n>=8L. Form a coarse graph of anchors spacing L in each coordinate. Give its coarse link the straight, ordered product of the L fine links it crosses. Its rectangle bound is exactly (RQ26.1) with B'=B/L², since a coarse a by b rectangle traverses the actual fine aL by bL rectangle, for all a,b<=n/(2L). There is no independence of coarse links. Suppose a family of SU(2)-valued coarse gauge elements q_a, possibly depending on the field and previous randomness, satisfies a uniform bound F_c on E h(q_a U_ab^coarse q_b^-1) for each coarse link. Here and below expectation includes the actual field law and auxiliary seed law, not another Wilson ensemble.

At every fine vertex v take a smooth product partition of unity w_a(v) over the neighboring anchors: on each coordinate interval between consecutive anchors with relative position t in [0,1], the two weights are cos²(pi t/2), sin²(pi t/2), multiplied across three coordinates. They are nonnegative, sum one, at most eight nonzero at each v. Along an adjacent edge e=(v,w), the union of active anchors has at most twelve members; both w and sqrt(w) change by at most C/L for each anchor. Define P_av as the coordinate-ordered signed axial path from anchor a to v, and Q_av=q_a P_av. All paths for an anchor in this finite union can be defined at both v,w, even if its weight is zero. Choose the local coordinate lifts by the nearby anchor intervals. Each coordinate displacement is at most L+1. Since n>=8L, adjacent lifts are consistent even across a periodic coordinate seam. The maps are measurable (choose deterministic conventions at knot vertices). Q is a unit quaternion; right multiplication by U_e transports both candidate endpoint readings into the same head frame.

Set
    
    J_v = sum_a w_a(v) Q_av,
    d_v = [sum_(a,b) w_a(v)w_b(v)|Q_av-Q_bv|²]^(1/2)
        = sqrt(2-2|J_v|²),
    K_v = sum_a w_a(v) omega_a Q_av,
    Z_v = J_v + d_v K_v,          g_v = Z_v/|Z_v|.           (RQ26.2)

The omega_a are fresh independent Haar quaternions, one per anchor, **shared** across all vertices whose paths use it. They are independent of the entire field and earlier q's. Dispersion d_v switches off the noise in a perfectly aligned patch. All norms in this proof are Euclidean quaternion norms. Set g_v=1 on the null event Z_v=0.

There is a uniform conditional inverse-square bound E_omega |Z_v|^-2<=1024 given the field and coarse q. If d_v<=1/4, then |J_v|>=sqrt(1-1/32) and |K_v|<=1, so |Z_v|>=sqrt(31/32)-1/4>1/2. Otherwise choose an active weight w>=1/8 and condition all other seeds: Z_v=b+a omega with a=d_v w>=1/32 and omega Haar on S³ (right multiplication by fixed Q preserves Haar). The elementary four-dimensional inverse-square spherical mean is

    int_S³ |b+a omega|^-2 d omega = 1/max(|b|,a)^2.       (RQ26.3)

Indeed the kernel |x|^-2 is harmonic in R^4 off zero, so the mean-value property gives |b|^-2 for |b|>a; for |b|<a the integral is a radial harmonic function of b finite at zero and hence constant a^-2. At equality continuity follows either by the direct polar integral or domination of the near-pole singularity (the polar density is proportional to sin² theta). This establishes the asserted conditional bound and zero-event convention. No inverse norm of a Wilson-field density is used.

For adjacent e=(v,w) define D_e as the maximum pairwise disparity among the candidate Q's at either v or w in their respective frames (within the union of active anchors), and delta_a=|P_av U_e-P_aw|. The following pointwise bounds use no independence:
    
    |J_v U_e-J_w| <= C(D_e/L + sum_a delta_a),
    |d_v-d_w| <= C(D_e/L + sum_a delta_a),
    |K_v U_e-K_w| <= C(1/L + sum_a delta_a).

For J, subtract one common candidate in the term involving the weight differences (their sum is zero), then use |Q_av U_e-Q_aw|=delta_a. For d, compare its two weighted difference arrays in Euclidean direct-sum norm after common right transport U_e; each coefficient sqrt(w_a w_b) changes by at most C/L, and each transported pair difference changes by at most delta_a+delta_b. There are at most twelve anchors. For K, triangle inequality and unit norm of omega_a suffice, without cancellation or independence. Since d_w<=D_e and D_e<=2, these give a pointwise seed-independent bound

    |Z_v U_e-Z_w| <= C(D_e/L + sum_a delta_a).

For nonzero X,Y the inequality |X/|X|-Y/|Y||<=2|X-Y|/|X| follows by adding and subtracting Y/|X| and applying ||X|-|Y||<=|X-Y|. Use X=Z_v U_e, Y=Z_w and the conditional inverse-square bound above. Thus
     
    E_omega h(g_v U_e g_w^-1)
             <= C (D_e²/L² + sum_a delta_a²).               (RQ26.4)

It remains to charge the two terms in the **original** field law; this is the main geometric check. The path P_av followed by e differs from P_aw by moving the single last unit step past at most two later-coordinate segments and a collinear continuation/cancellation. Each perpendicular move is a conjugated coordinate rectangle with one side 1, the other <=L+1. All are nonwinding. The chord norm obeys |1-UV|<=|1-U|+|1-V|; with (RQ26.1) and Cauchy for a fixed finite sum, E delta_a²<=C C0 L/B. For D_e compare any anchors a,b in the union of active anchors. Their offsets differ by at most two coarse steps in one coordinate, one in each other coordinate. Take a coordinate-ordered coarse path P_ab (at most four coarse links). Then
     
    |Q_av-Q_bv| <= |q_a P_ab q_b^-1-1|
                    + |P_ab P_bv P_av^-1-1|.

The first term has squared expectation <=C F_c by chord triangle and the uniform per-coarse-link bound. For the second term, sort the concatenated axial segments P_ab P_bv into coordinate order and concatenate/cancel collinear pieces, obtaining P_av. There are at most nine perpendicular swaps; each is a conjugated rectangle with side lengths <=2L+1<=n/2, so its mean squared error <=C C0 L²/B. The same argument applies at w. Maxima in D_e range over a fixed finite number of candidates; hence E D_e²<=C(F_c+C0 L²/B). Substitution into (RQ26.4) proves the uniform extension bound (all constants absolute, independent of L and B):
    
    sup_e E h(g_v U_e g_w^-1)
                  <= A F_c/L² + A C0 L/B.                   (RQ26.5)

No product of averages in unrelated frames is used, and the construction does not presuppose a smooth gauge or simultaneous diagonalization. Conditional auxiliary randomization refines one common field and does not create independent Wilson samples. The result also holds for a rectangular partition into intervals of length 1 or 2, with base extension inequality C(F_c+C0/B), by exactly the same candidate/dispersion calculation with block size parameter 1 and all finite geometric lengths bounded by a constant. For that base extension use n>=16 to avoid winding in these short rectangle swaps.

## RQ26.3. Multiscale interpolation and actual quantitative small-gauge estimate

For simplicity first let n be a multiple of L^k, with n/L^k>=8. Build the hierarchy of actual coarse path links at spacings L^j. The rectangle input holds at level j with parameter B_j=beta/L^(2j). At level k choose q=1: every transformed link defect <=2. Apply (RQ26.5) from coarse to fine, taking fresh independent anchor seeds at each level. If F_j denotes the uniform per-link bound at level j, then F_j<=A F_(j+1)/L²+A C0 L/B_j. Iterating (take A>=2) yields

    beta F_0 <= 2 beta (A/L²)^k
                   + A C0 L sum_(j=0..k-1) A^j.            (RQ26.6)

For beta sufficiently large choose k=floor(log beta/(2 log L)). Then L^(2k)<=beta<L^(2k+2) and beta F_0<=C(1+C0)L² A^k. For arbitrary n>=8 sqrt(beta), remove the divisibility restriction as follows. Set M=L^k floor(n/L^k), n>=M>=8L^k. The base grid with coordinate positions floor(i n/M) on each cyclic axis has adjacent interval lengths in {1,2}. Its straight path links obey the required rectangle moments with at most four times C0 on every rectangle used by the hierarchy: a rectangle of sides a,b in base indices is a coordinate rectangle of actual lengths <=2a,2b. To check the half-period restriction exactly, each rectangle swap at level j<k has side lengths at most (2L+1)L^j base steps, and M>=8L^k gives the ratio <=5/16. Its actual side length is therefore <=ceil(5n/16)<n/2 for n>=16. No moments for larger base rectangles are used: apply RQ26.5 directly with these required rectangles at each level and the constant 4C0. Finally extend from this base grid to the original unit graph by the bounded 1–2 interval version of (RQ26.5); this costs only a fixed multiplier in F_0 and C0/beta. No comparison of different actual actions on different torus sizes is made: all coarse links are actual path products in the same configuration. All necessary geometric loops are contractible in the original torus.

Take L=ceil(exp(sqrt(log beta))) (for small beta adjust constants using h<=2). Then k<=sqrt(log beta)/2 and L²<=C exp(2 sqrt(log beta)). Constants A,C independent of L. For every beta>=2 and n>=max(16,8 sqrt(beta)), the constructed gauge satisfies on the true one-slice law in RQ26.1

    sup_e E_(mu,omega) h(g_v U_e g_w^-1)
                  <= beta^-1 C exp(C sqrt(log beta)).       (RQ26.7)

Fixed arbitrarily large L alternatively gives C_epsilon beta^(-1+epsilon) for each epsilon>0, on the same range. These bounds measure the one-slice gauge representative's mean local chord defect; they do not say that the full slice lies with high probability in a logarithmic chart, that the random gauge is Haar-volume preserving as a coordinate map of the slice, or that residual global flat holonomies vanish. It handles torus winding by terminating with arbitrary coarse gauge. In particular compact quenched rare configurations are not discarded. The inverse-square argument uses SU(2)'s quaternion sphere and is not automatically a general-group proof.

## RQ26.4. Actual reverse information estimate by integrated path seam comparison

Define the genuine single-step ordinary gauge-integrated crossing weight

    K(x,y)= int_(SU(2)^N) prod_(e=v→w)
               exp[-beta h(x_e^-1 a_v y_e a_w^-1)] da.

The actual transfer T(x,y)=m(x)K(x,y)m(y), m(x)=exp(-beta H_sp(x)/2), with common scalar convention irrelevant. K is separately gauge invariant in x and y. For W=T Pi let K_W be the positive average over eight central flat-translated y's. Thus K_W>=K/8 and K_W<=c_beta^(N-1), as does ordinary K itself, where c_beta=int exp[-beta h(q)]dq <= C beta^-3/2. The upper bound follows by dropping all non-tree factors (<=1) on any spanning tree of the connected spatial graph and integrating leaves successively. The retained edge integrals are exactly c_beta by Haar invariance, even for flat-translated endpoints.

For any gauges transforming x,y to x',y', put H_cross=sum_e h(x'_e^-1 y'_e). Integrate K in these representatives on the event all a_v lie in geodesic balls of radius beta^-1/2 about identity. Each link's chord deviation from a perturbation of y'_e is <=2 beta^-1/2, so its h cost is <=2h(x'_e^-1 y'_e)+4/beta. Each Haar ball has probability >=c beta^-3/2. Hence for all actual endpoints

    log K_W(x,y) >= -log 8 -(3/2) N log beta - C N
                              -2 beta H_cross.             (RQ26.8)

(omit log 8 in ordinary case). This estimate holds pointwise for every choice of endpoint gauges, including the random RQ26.7 gauges. Their use does **not** require that the field-dependent map x↦x' preserve Haar or Gibbs law because K and K_W are separately gauge invariant. Independently generate auxiliary seeds for x and y given the two fields; this is not a claim of independent underlying field draws. Since h(x'_e^-1 y'_e)<=2 h(x'_e)+2h(y'_e), for any joint law with both marginals mu_W, (RQ26.7) gives an averaged upper H_cross <= C N beta^-1 exp(C sqrt(log beta)). The upper/lower K comparison cancels the N log beta pure gauge entropy. In particular for any native/crossed pair of endpoint laws with the same one-slice marginals,
    
    E log K_W(native) - E log K_W(crossed)
        <= (3/2) log beta + C N exp(C sqrt(log beta)).      (RQ26.9)

All averages of log K are with normalized true endpoint laws, not weighted by guessed pressure.

To connect this actual comparison to LP25, take two independent complete u=2s spatial-slice circles of W, with hidden temporal links (and in neutral the step twist) already integrated exactly. The full law P has density the product of actual step weights divided by (Tr W^u)^2, probability spatial Haar. Swap only the spatial slice at t=s between the two circles; call this involution tau, P^tau its pushed-forward probability. It preserves reference Haar and the spatial half-weights exactly. Since u>=4, the four adjacent crossing factors changed by tau are distinct, and every native endpoint has marginal mu_W; every crossed pair has each marginal mu_W (in fact independent across the two source circles). On the opposite-endpoint projection P_end has law J tensor J of LP25.1 and P_end^tau its Y-interchanged law. Their density ratio equals W_swap² of L25.1 because both half-arcs have length s and their normalized M=Tr W^u matches. By KL data processing and LP25.1 for m=2,

    2 (I_+ + I_-) = D(P_end||P_end^tau)
          <= D(P||P^tau)
          = sum_four_seams [E log K_W(native)
                              - E log K_W(crossed)]
          <= C N exp(C sqrt(log beta)) + C log beta.        (RQ26.10)

This is a finite-cutoff estimate for the original ordinary and true projected neutral Wilson measures, conditional only on RQ26.1's previous ordinary rectangle estimate. It improves the beta dependence of LP25's actual reverse-information bound, without an assumed heat budget or hidden bridge sampler. It does not close LP25 because N grows exponentially in beta on candidate physical scalings; even a constant positive entropy per site would not suffice. The original L25 fully marginalized normalized swap estimator still requires independent whole actual periods and independent exact normalized hidden bridge draws for its stated oracle calls. RQ26.10 is a mathematical expectation bound, not an oracle generation algorithm. For m independent pairs the full product KL adds m times the one-pair bound; auxiliary anchors at one time or reuse of one field do not multiply independent samples.

## RQ26.5. Massless control: deterministic spreading of replica rotations is insufficient even mode by mode

Take three independent real scalar Gaussian periodic circles on a spatial n^3 lattice, remove the spatial zero mode, unit kinetic stiffness, and Fourier-diagonalize the spatial Laplacian in a real orthogonal basis. For each mode k the quadratic action is (1/2) sum_t [(x_(t+1)-x_t)^2+q_k x_t²], where q_k=4 sum_j sin²(pi k_j/n)>0, at temporal period 2s. E_k=arcosh(1+q_k/2), and its actual one-step covariance g_1(k) is
     
     g_1(k) = (e^(-E_k)+e^(-(2s-1)E_k))/
                              [2 sinh E_k (1-e^(-2s E_k))].
     
These formulas follow by periodic geometric summation of the inverse one-dimensional difference operator (or direct Fourier inversion). For each k choose any deterministic matrices O_(t,k) in SO(3), applied to the vector of its three replica coordinates, such that O_0=O_(2s)=I and O_s=C is the cyclic three-cycle. Allow different schedules for all Fourier modes. The exact orthogonal map preserves reference Lebesgue and at each time preserves the scalar spatial quadratic potential. Thus the relative entropy of original and transformed **whole path** probabilities is precisely
     
    D(P||P_transformed)= (1/2) sum_k g_1(k)
                             sum_t ||O_(t+1,k)-O_(t,k)||_F²
                   >= (||C-I||_F²/s) sum_k g_1(k).          (RQ26.11)

For equality of the first formula, use independence across replica circles and the same actual normalized one-step covariance in each circle; transforming by inverse instead of forward O does not change the trace difference. For the lower bound apply vector Cauchy separately on each half-time interval, both with endpoints separated by ||C-I||_F. A positive fraction of k has q_k in [1,12], so g_1(k)>=c>0 uniformly s>=2 and the KL cost is >=c n³/s. This remains true even if each Fourier mode has its own deterministic optimized temporal rotation. At s comparable to n it diverges like n².

Nevertheless for the **fully marginalized true antipodal mode pair**, the correlation coefficient is r_k=sech(s E_k). Direct two-Gaussian relative entropy gives I_++I_-=r_k²/(1-r_k²)=1/sinh²(s E_k). Sum over all nonzero real modes. At s/n bounded below, E_k>=c |k|_torus/n, so the sum is uniformly bounded by the convergent sum of exp(-c|m|) over nonzero integer m in Z³. Thus in this exactly massless Gaussian control the genuine endpoint entropy comparison at fixed aspect is finite although all these deterministic time-smeared replica transports pay a diverging UV cost. When the physical spatial box grows, the physical gap goes to zero and that aspect's physical period grows as well; at fixed physical time the heat requirement of LP25 is not satisfied. This does not refute LP25; it falsifies a proposed surgery method for obtaining its uniform reverse entropy premise. It also shows why RQ26.10's improved area estimate cannot simply be made uniform by spreading the deterministic seam in time. Genuine conditional hidden-arc integration/transport or another collective estimate is required.

## Scope, reproducibility and next obligation

The two separate source records (R25-REPLAY, reading-openai and reading-alpoge) were reused: the Euclidean compatible common-label/cut costs, arithmetic/adelic/simultaneous comparison and Dedekind activation data are distinct from the original November Alpöge theta-lift multiplicities/period costs and December collaborative project-zeros source/selected unofficial mirror. No fresh theorem retrieval or Lean replay by this worker; those limitations and exact prior pins remain. Our new gauge is a simultaneous common-coordinate normalization with explicit independent Haar auxiliary seeds and exact cost in one common Wilson circle, not arithmetic product comparison, theta lift, or a general theorem transfer. The finite diagnostic reverse26.py checks the soft-gauge local bounds, inverse-square identity numerically, rectangle geometry, scaling and genuine Gaussian normalization and deterministic-rotation obstruction. Same-lineage only.

Next: use true fully marginalized bridge comparisons to remove the remaining spatial-volume charge (rather than deterministic local seam rotations), or derive genuine interacting uniform heat/reverse KL by separate IR analysis. The nontrivial matched isotropic continuum existence, unique limiting vacuum and positive physical edge remain unproved even for SU(2); general compact simple groups separate.
