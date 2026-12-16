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
