# Compactification pressure constraints and adversarial audit

OpenAI Codex audit worker, 15 December 2026. These are working consequences for the isotropic Wilson SU(2) action. We assume the short seed of [joint9](joint9.md), and for the lower estimate only, the full hypotheses and proof dependencies of [entropy16](entropy16.md). No seed is exhibited. The result illustrates which pressure defect the extensive information bound controls, and which control is missing at lower energy.

## Same-spectator limit

Fix `n,u,beta` passing (J9.1), and hold two spectator spatial lengths at the integer L. All comparisons are at the same coupling. Let E_L(y) be the logarithm of the ordinary raw time-transfer Perron eigenvalue at spatial side lengths (y,L,L), ell_L its asymptotic rate per y, and kappa_L(y)=E_L(y)-y ell_L. As in [plateau9](plateau9.md), kappa_L is nonnegative, convex and nonincreasing on integer lengths >=4. Put g_L(t,y)=log Tr R_(y,L,L)^t. Ordinary crossing (no projected or fractional multiplicities) gives the exact identity

    g_L(t,y)=y kappa_L(t)-t kappa_L(y)+g_L(y,t).             (U17.1)

For fixed t,L,beta, the last term tends to zero as y goes to infinity by compact positive transfer, simple Perron and dominated convergence at power four. The middle term is bounded since kappa_L is nonincreasing and nonnegative. Therefore

    kappa_L(t)=lim_{y->infty} g_L(t,y)/y.

The normalized neutral log trace gives the identical limit: it differs by at most log 8 at each y by joint9. This is a pressure **after removing the actual Perron top**, not a raw free energy. No area-independent convergence rate in y is used.

The ordinary enlargement g(t,h) <= h/(j-t) g(t,j) of entropy10 holds whenever h>=j>t, with the other two sides kept fixed throughout each use. Starting at (n,n,n), using it successively along all three axes and the ordinary bound at u, gives, for all L>=n and y>=n,

    g_L(u,y)<= (log 10)y L^2/(n-u)^3.

Hence

    0<= kappa_L(u)/L^2 <= log 10/(n-u)^3.                  (U17.2)

At any integer t>=n choose T=8^j n <= t < 8T. The cube of side 2t lies in [T,AT]^3 of the joint9 induction. At time T its neutral excess is <= exp(-T/n). Power to t, bound the ordinary log trace by log 8+exp(-t/n), and extend from side 2t to y,L,L with L,y>=2t as above. After the long-side limit this proves

    kappa_L(t)/L^2 <= (log 8+exp(-t/n))/t^3   (L>=2t).      (U17.3)

For t>=2n and L>=2t the same bound at floor(t/2), and convexity, yield

    0<= [kappa_L(t)-kappa_L(t+1)]/L^2
         <= (log 8+exp(-floor(t/2)/n))
                                  /[floor(t/2)^3 (t-floor(t/2))].

In particular the ordinary compactification pressure and its force have conditional t^-3 and t^-4 bounds. The logarithm of eight is not a mistake in this transfer through ordinary traces. The neutral pair comparison in joint9 differs from three ordinary inward enlargements and provides no bound here with log 8 deleted.

## A short compactification lower bound

At the entropy16 passing data fix small e>0, let m tend to infinity dyadically with sqrt(beta)>=m^(8/7+e), and let L be sufficiently large even after fixing the data. Use the same two spectator lengths L throughout. Entropy16 states

    g_L(2m,L) >= log Tr(Pi R_(L,L,L)^(2m)) >= c(L/m)^3.

By (U17.1) and nonnegativity of kappa, this gives

    kappa_L(2m) >= c L^2/m^3 - g_L(L,2m)/L.

We bound the last term **before** taking L large. With normalized Haar the raw sum of any rectangle is between exp(-12 beta V) and 1. Taking long roots gives a lower Perron eigenvalue bound exp(-12 beta (2m)L^2) for the crossed geometry. Since g_L(L,2m)<=g_L(4,2m), the desired estimate is

    kappa_L(2m)/L^2 >= c/m^3 - 96 beta m/L.                 (U17.4)

Using the stronger [heat17](heat17.md) estimate on the same rectangle improves the last error to

    C m/L + [1.5 log beta+log(1+log beta)]/L^3.

This version is contingent on heat17, which is not needed for the conclusion from (U17.4). There is no uniformity in L at fixed prescribed diagonal sequence claimed by this proof: fix the short data first and take L as large as needed, where entropy16 has its hypothesis. Along such an ordering the lower liminf of kappa_L(2m)/L^2 is at least c/m^3. By entropy16, m/n tends to zero and u>2m eventually. Thus (U17.2) and (U17.4) give, for sufficiently large m and then large L,

    [kappa_L(2m)-kappa_L(2m+1)]/L^2
             >= (c/2)/[m^3(u-2m)].

This is a lower bound on the short-length discrete compactification force of the vacuum-subtracted pressure. It uses convexity to majorize the later slope magnitudes by the initial one. It is not a statement about the mass gap.

## Why this route does not close the estimate

For independent replicas at the same period the log traces and all quantities kappa add, including the ordinary normalization. Taking independent samples for the two sides of the noisy arrays instead erases their information lower bound. The ordinary charge-count estimate is saturated in the following finite strictly positive transfer control outside the Wilson model. On the eight-dimensional regular representation of the center group, with uniform stationary law, use P=r I+(1-r) J/8, where J is all ones and 0<r<1. Its top is simple, its seven other eigenvalues equal r, and its neutral log trace is exactly zero at each positive time; its ordinary log trace is log(1+7 r^t), arbitrarily close to log 8 at fixed t for r close to one. Thus a dimensionless ordinary charged contribution cannot be discarded purely from low neutral trace. Independent tensor replication with the *diagonal* center projection is not the same normalized operation: products of pairs of equal nontrivial characters become neutral. Even two such factors have neutral trace 1+7 r^(2t), not one.

A separate massless spectral pressure test: the log Bose heat pressure per volume for one scalar polarization at inverse time t, spatial continuum momentum p and E(p)=|p| is

    (2 pi)^(-3) int_R^3 -log(1-exp(-t |p|)) dp
       = pi^(-2) sum_{j>=1} j^(-4) t^(-3).

Expand the nonnegative series under the radial integral, which gives 2/(jt)^3 for the radial part. Its coefficient is pi^2/90 < log 8, and its large-t force is O(t^-4). This passes the polynomial pressure bound (U17.3) and has no positive gap. The full massless model need not pass the finite seed; it is a falsification of the inference from the two new pressure powers alone, not of joint9. One needs further dynamical information at long scales, not an improved estimate of the ultraviolet pressure.

## Fresh audit observations

Read entropy16, exterior16, passing16, eight16, high16, plane16, gain16 and their main prerequisites signed11, third12, three15, mart13, perimeter14, gain14, smooth14, double13, joint9, stokes11 and chain12. Checks included moment interpolation against k and 2k, shell sums and recursive exponents, finite depth, dyadic rounding, using an arbitrary exterior bounded multiplier with no field derivatives, and multiplying the entropy16 recursion error by the touched label count just once. The last works because a differentiation of the bounded multi-affine label test is a stopping term and |partial_{p_j} A|<=2. No blocking issue was isolated in this pass. This does not certify the imported Ward expansions.

Read the new heat17, adjoint17 and scalar17 with physical16. Heat17 triangular Haar coordinate count agrees with the non-tree count (3V+1) minus the four winding seeds, and the four near-commuting integral has the claimed h^6 log(1/h) behavior; the singular radial region cannot be dropped. In fact heat17's moment estimate with coefficient beta/8 can use coefficient beta/2, by the exact single-face trace Hoelder replication of stokes11 with arbitrary periods and the now-uniform partition ratio from heat17. This gives the stronger elementary negative-trace probability exp(C-beta/2) in every rectangle. Adjoint17's common compression must pay the stated two boundary tests per cut. When renormalizing a retained nonzero tensor, squared error equals 2(1-sqrt(1-removed mass)) <= 2 removed mass; if no mass survives choose a **nonnegative unit product (delta) tensor**, not an arbitrary signed unit tensor, to ensure the same bound and rank. Its conditional expectation projection does not need to commute with time transfer. Scalar17's diagonal reflection filter pays (2/N)^k in l1 and the shell sum converges for k=4; the spectral density argument still has a diverging epsilon^-3 constant. These are same-lineage working audits, neither independent verification nor formalization.

The [finite checks](audit17.py) test the charge obstruction, polynomial pressure control, slope inequalities and renormalization warning. The full matched interacting construction, neutral passing parameters, scalar infrared estimate, unique physical vacuum and full physical spectral edge remain open, as does the extension beyond SU(2).

## Additional matching and phase audits

For match17, the conditioned link chart is legitimate: each of the non-tree link frame matrices depends only on original tree edges, which are held fixed. Haar multiplications preserve the chart density, one scaled imaginary-coordinate derivative inserts a Lie generator of norm O(1/lambda), and the expected score under the original normalized measure is bounded by the unconditional elementary plaquette moment. There is no uniform conditional partition ratio in the proof. The chart removal estimate uses either a negative real component or imaginary length at least lambda/4, both forcing a positive chord defect in the unscaled link. The union bound uses O(b^4) edges at squared expected deviation O(b^2/lambda^2), hence O(b^6/lambda^2). The Fourier smoothing estimate, dimensional cost and logarithmic b^4 threshold check.

The signed single-cell density estimate can actually be upgraded to full average conditional total variation at the same displayed cost, not just a covariance against a fixed exterior test. Denote the exterior record by O and the conditional truncated chart density by p_O, with unconditional density p_1=E_O p_O. The score integration gives E_O sum_j ||partial_j p_O||_1<=Cd, using the original normalization and then integrating the exterior. For each frequency take the exterior multiplier to be the sign of the real part of the conditional characteristic difference, then separately its imaginary part. The uniform characteristic estimate implies E_O |p_hat_O(xi)-p_hat_1(xi)|<=2 delta (1+|xi|)^2, including the averaged truncation error. Fourier inversion and Tonelli now bound E_O ||(p_O-p_1)*gamma_sigma||_infty by the same C^d delta (1+d) sigma^(-d-2). Gaussian smoothing in L1 and the tail bound follow from the averaged score and second moment as in match17. Restoring the discarded mass and using the exact chart map on the retained region yields E_O TV(Law(M-record|O),Law(M-record)) bounded by the right side of (T17.1), up to absolute constants, for the entire gauge-invariant internal record. One can first condition on finite exterior coordinates and pass by martingale convergence to the full exterior. This statement is about genuine dependence in the shared normalized field rather than a product of independent comparison experiments. It still tests only tiny cells and only upstream of the physical scale.

For phase17, rechecked the rational rounding before group closure, the transverse mean ergodic bound for fourth differences, the invariant sigma-algebra approximation and the conditional OS argument. The general-mark version of the raw covariance decay in (P17.1) should initially be restricted to definite transverse parity, or justify mixed parity contributions; the subsequent averaged-vector triangle inequality already proves what the invariant projection argument needs. Every bounded invariant c can be approximated in raw L2 by bounded local functions, shifted strictly forward in time without changing the error. Applied to c-Jc, reflection positivity forces the odd part to vanish. Positive-half approximants to sqrt(B) for bounded nonnegative invariant B then prove the weighted reflected positivity, giving reflection positivity of almost every conditional law on the chosen countable dense algebra. Conditional local polynomials are dense in each relevant L2 by compact coordinate ranges. The raw unit-time ergodicity argument uses the integrated squared error of mean ergodic averages and conditional dominated convergence, not an assertion of raw stationarity alone. Strong continuity is only for the reflected buffered norm: the rational semigroup contractions give monotone phasewise gaps a_z(0)-a_z(s), and their integrated limit is zero by the finite transfer buffer estimate with uniform bounded marks. Cesaro reflected pairings in a phase therefore give the vacuum projection line by raw unit-time ergodicity. The independent band14 witness is needed for the phase to be nontrivial. Neither uniqueness of the raw unconditioned law, physical Euclidean covariance, the matched interacting continuum, nor a positive lower edge above the simple phase vacuum follows.

## Later polynomial Stein and phase-clustering audit

The new (T17.8) replaces Fourier volume by a polynomial Stein estimate. The possibly singular covariance JPJ^T causes no difficulty: the OU generator differentiates along its Gaussian range and contracts the other coordinates deterministically. The centered semigroup integral defining u has the displayed generator identity and bounded derivatives by integrating e^(-t), e^(-2t), respectively. The exterior coordinate remains fixed under each varied Haar edge, including for an arbitrary jointly measurable test smooth in the internal coordinates. The independent Gaussian in the comparison equation uses the *true* exterior marginal. Applying the same equation to the true marginal internal law and integrating a separate exterior argument costs just the stated factor two. Chart truncation and conditional smoothing integrate their score budgets in the true law. No blocking flaw isolated.

The Euclidean derivative and random-residual refinement is stronger than the originally written componentwise Stein bounds. Specifically:

* Conditional on the fixed links in (T17.7), each component of the chart score has mean square under the original normalized law bounded by C, by the elementary face second moments and the bounded chart Jacobian derivative. Triangle through the fixed-coordinate integration and Cauchy--Schwarz in the variable link law therefore give E_O integral |gradient p_O(x)|_2 dx <= C sqrt(d). The product cutoff gradient has Euclidean length at most C sqrt(d)/lambda since each factor is bounded by one. In the translation bound for Gaussian convolution integrate x before the Gaussian vector g. Then E_g |g dot v| = sqrt(2/pi)|v|_2. Thus the smoothing loss is C sqrt(d) sigma, not C d sigma, with no second factor sqrt(d) from the random shift length.
* For bounded g the Gaussian convolution obeys ||gradient g_sigma||_2<=1/sigma and ||Hess g_sigma||_F<=sqrt(2)/sigma^2 by duality. Indeed the first derivative in a unit direction is the Gaussian linear functional, of variance one. Pair the Hessian against any unit-Frobenius real symmetric A: its integrand is g(x+sigma Z)[Z^T A Z-tr(A)]/sigma^2, and the centered Gaussian quadratic has variance 2 tr(A^2). The OU integral preserves these bounds (and gives a factor 1/2 for the Hessian).
* Preserve the singleton Ward identity exactly as E[F_i Y]=E[r_i Y]+E[lambda^-1 D_{h_i}Y] for r_i=F_i-lambda D_{h_i}H_W. The q remainder is controlled in L2 by (S11.1). For each action or cube transport term, interpolate the edge defect between its L2 bound Cs/lambda and L-infinity bound 2, with order p=2+1/log(2lambda). Its Lp norm is at most Cs/lambda times an absolute constant, since s>=1 and lambda^(1-2/p)<=e. Pair with the elementary scaled face moment of order q=2p/(p-2)=O(log lambda) to estimate the product in L2. This only introduces a power of the logarithm. Cube terms with two elementary face deviations use their fourth moments directly. The same deterministic seam bound then gives ||r_i||_2<=C delta_0. No extra integration or high-order transport is needed. Consequently E|Jr|_2<=C sqrt(d) b^2 delta_0.
* Preserve the random derivative matrix E_{ij}=lambda^-1 D_{h_i}F_j-P_ij in the chain rule. Its entrywise L2 norm is <=Cb/lambda: the direct face insertion error is bounded by the sum of its four internal edge defects times bounded h_i, plus the final face deviation, and the root-frame commutator is controlled by that face deviation and the uniformly bounded deterministic path sum of h_i. All these have second moments at the indicated order. Squaring is not done on averaged transport bounds. Every row of J has l1 norm O(b^2), so Minkowski yields ||(J E J^T)_{kl}||_2<=Cb^5/lambda. Summing squares before taking expectation gives E||J E J^T||_F<=C d b^5/lambda. Frobenius Cauchy--Schwarz against the Hessian of u is the legitimate matrix estimate; replacing it by an entrywise maximum without summing all d^2 entries would not be legitimate.

Thus the strengthened right-hand side of T17.8, retaining the original X-to-JF error bound conservatively, can be taken as

    C[b^6/lambda^2 + sqrt(d) sigma
      + sqrt(d) b^2 lambda^(-1/2) log^C(2lambda)/sigma
      + d b^5/(lambda sigma^2) + d b^4/(lambda sigma)].

With d=O(b^4), b<=lambda^alpha, sigma=lambda^-eta the five powers are bounded by
6alpha-2, 2alpha-eta, 4alpha+eta-1/2, 9alpha+2eta-1, 8alpha+eta-1.
All are negative for every alpha<1/13 with suitable eta>2alpha. This is a polynomial microscopic cell improvement, not a physical-scale lower mass bound.

The new spectral overlap in match17 follows from actual stationary reflection pairing of centered M with its reflection translated backward by 128R: neither mark lies in the other's Ward region (outer side 64R, spatial periods >=1024R). The correlation equals <f,R_tr^(128R)f>, so the low lattice energy interval has mass at most e times the variation error. Growing sparse replicas can be peeled at their real marginals using data processing on the same field, then compared to independent marginals only in the auxiliary comparison law; the sum of errors is not zero or free. Root frames must be included in the separation test if observing frame-dependent non-tree tuples. These bounds do not cover renormalizing arbitrarily small vector norms or densely covering a fixed physical volume.

Finally phase17 now conditions every coordinate and diagonal RP pairing. Invariant approximants can be moved along the corresponding rational inward normal; each reflection acts identically on the full invariant algebra by the same odd-variable argument. The new off-diagonal reflected pairing with buffer d+eta has the parity sign sigma_G; the rational positive contraction T_i and tangential shift unitaries yield Cauchy--Schwarz in its positive form and the two known axial autocorrelations. The dense range of (I-U_j(1))^4 on centered raw phase space follows from unit-step ergodicity, and the raw approximation errors are uniform over all translated displacements by unitarity. Taking the maximum coordinate axis and one of four fixed transverse difference choices proves raw clustering along arbitrary diverging rational displacements. This argument is qualitative: approximation supports and sup norms may diverge as the target error decreases, preventing a uniform rate or positive spectral edge.

## Refined geometry budget

The further row-dependent improvement to the same Stein route is valid. For a non-tree edge and one of its three color coordinates k let s_k be the smallest aligned dyadic common cell of its endpoints. Cancel their common tree prefix; both forward paths, including the last edge of the first path, from the common lower corner to the upper endpoint are monotone and lie in that cell. Stable sorting the unit steps by axis swaps each pair (axis a, ordinal q within axis a; axis b, ordinal r within axis b) at most once. The corresponding plaquette's base in coordinates a,b determines that pair. Thus a given plaquette occurs at most once per path, hence at most twice in J's signed row list. The total row support and its l1 norm are O(s_k^2). The local linearization error has L2 norm O(s_k^4/lambda): use elementary fourth moments on each swapped face, on the relative holonomy via its O(s_k^2) swaps, and on each telescoped product remainder. No rectangular fourth-moment assertion is required here.

For a four-dimensional kernel K(x)=(1+|x|)^(-3), its largest sum over N distinct sites is O(N^(1/4)), by splitting at radius N^(1/4): the inside shell sum is O(N^(1/4)) and the outside each kernel at most O(N^(-3/4)). Therefore sum_j |J_lj| K(i-j)<=C s_l^(1/2). The face insertion derivative error in E_ij has direct L2 bound C s_l K(i-j)/lambda for each j in that row, since the corresponding four edges are each internal to the common cell. The root frame derivative term retains C/lambda by the uniformly bounded path sum of K. Summing row l first costs C(s_l^(3/2)+s_l^2)/lambda <= C s_l^2/lambda. Summing row k next gives ||(J E J^T)_kl||_2<=C s_k^2 s_l^2/lambda.

At dyadic side s the edge count crossing its child seams is O(b^4/s), by counting perpendicular lines in B, with factor three for color coordinates. Consequently sum_k s_k^4<=Cb^7 and sum_k s_k^8<=Cb^11. The improved vector, matrix, and conversion bounds are respectively

    E |Jr|_2 <= C b^(7/2) delta_0,
    E ||J E J^T||_F <= C b^7/lambda,
    E |X-JF|_2 <= C b^(11/2)/lambda.

Combined with the Euclidean score and Hermite derivative budget, this replaces the first three dimension-dependent error terms of the previous Stein display with b^2 sigma, b^(7/2) delta_0/sigma and b^7/(lambda sigma^2), and the conversion term can use b^(11/2)/(lambda sigma). For b<=lambda^alpha and sigma=lambda^-eta, the new five powers are 6alpha-2, 2alpha-eta, (7/2)alpha+eta-1/2, 7alpha+2eta-1 and (11/2)alpha+eta-1. All are negative for every fixed alpha<1/11 by choosing eta strictly between 2alpha and min(1/2-7alpha/2, (1-7alpha)/2, 1-11alpha/2). This remains far short of the Ward radius lambda^(1/2) or the unknown matched physical scale.

A further consequence is comparison to the independent Gaussian itself, not only the true internal marginal. Every row of J is a face filling of its fundamental cycle; therefore d^* J^T xi is the corresponding edge cycle combination. The non-tree edge coefficients are exactly xi because each cycle contains its own non-tree edge once and all its other edges are tree edges. Thus ||d^* J^T xi||_2>=||xi||_2. Since the positive lattice Laplace Fourier symbol is bounded above by 16, the covariance Sigma=JPJ^T satisfies xi^T Sigma xi>=||xi||_2^2/16. The Gaussian score has expected Euclidean norm at most sqrt(tr Sigma^(-1))<=4 sqrt(d); conditional variation against exterior times Gaussian thus unsmooths by the same C sqrt(d) sigma cost. For the scaled imaginary-coordinate tuple X one can keep the single OU comparison to exterior times Gaussian and restore only the chart truncation error of the true field. This is a quantitative local Gaussian law in full joint variation. For the original group coordinates use the positive hemisphere inverse chart on admissible Gaussian coordinates, clip the remainder arbitrarily and note that tr Sigma <= sum_k ||J_k||_2^2 <= C sum_k s_k^2 <= C b^5, so the added Gaussian tail at chart radius of order lambda is O(b^5/lambda^2). This positive covariance bound is an edge-incidence fact, not a claim that the curvature covariance on all faces is invertible. It does not identify a Gaussian physical continuum or supply a mass gap.

For info17, the Haar coordinate score and mixture inequality retain the true conditional law of all fixed other links. Each link meets six faces, conjugated generator has unchanged norm, and the squared elementary scaled plaquette moment yields the integrated Fisher cost O(lambda^2 d). The SU(2) heat kernel cap is Ct^(-3/2) under the unit sphere metric; product logarithm is O(d log(1/t)). With Laplace--Beltrami (not half) generator the entropy derivative is minus the Fisher information. Convexity through Haar isometries implies Fisher contraction. The scalar entropy modulus, Jensen on Haar times exterior probability, and monotonicity for delta<=1/2 give the stated estimate. At the finite torus all conditional densities in the free links are bounded positive smooth with fixed finite lambda and finite configuration space, so integration by parts is legitimate. Relative entropy is lower semicontinuous in the weak numerator and denominator simultaneously at fixed spatial mesh; this proves the bound for finite outside records on the Perron cylinder, then monotone finite-coordinate supremum proves it for the full exterior. No pointwise convergence of scores is needed. With the refined b-dependent Stein powers, total information tends to zero for alpha<1/27 by choosing eta=1/4-3alpha/4, since multiplication by d yields exponents 9alpha-2, (27/4)alpha-1/4 twice, (19/2)alpha-1/2, (35/4)alpha-3/4. The per-coordinate information tends to zero throughout alpha<1/11.

For the exact-form massless Gaussian field with covariance P, an entire exterior comparison also follows by Gaussian projection, not just a fixed set of distant probes. Write P e_i=d h_i+P q_i for singleton faces; P d* l_i=0 and ||q_i||_2=O(R^-2). The supported exact form d h_i is orthogonal in the Gaussian coefficient Hilbert space to the span of exterior faces, by the support separation and P d h_i=d h_i. Thus the squared norm of the exterior Gaussian projection of a row J_k is at most C s_k^4/R^4. The sum bounds the trace of the conditional covariance loss, C_ext, by C b^7/R^4. Since Sigma>=I/16, the normalized loss Sigma^(-1/2) C_ext Sigma^(-1/2) has trace at most C b^7/R^4. When less than 1/2, the Gaussian mutual information is bounded by C b^7/R^4 using minus one-half the log determinant of identity minus the normalized loss. Exterior finite-coordinate spans increase to the full closed span, giving the same estimate for the countable entire exterior. This is a massless control of the full microscopic conditional information, not a Wilson dynamical input.
