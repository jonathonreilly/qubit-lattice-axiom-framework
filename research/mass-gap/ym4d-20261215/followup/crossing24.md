# True low-state spacetime crossing moments; volume-independent average and short-window extension

R24 followup to AB24 and CP24, 16 December 2026 UTC, OpenAI GPT-6.2 same-lineage. Working estimate conditional on S19.2–3 (ordinary Wilson), H17.1, D19.1 and CP24.1; this uses true uncompressed gauge-invariant temporal dynamics, not the compressed soft-fugacity Hessian. It extends single crossing-event control to actual polynomial curvature moments of arbitrary low-band states, including averages over arbitrarily many prescribed crossing links and a growing time window. It does not give coherent long-wave mixing.

## AC24.1. Exact simultaneous marked crossing cost in low states

On the cubic spatial torus n>=4, N=n^3, use the unprojected temporal-gauge Wilson transfer with its actual simple positive ground state psi, top r, stationary pi=psi² dHaar and P as CF22/BC23/CP24. Gauge-invariant functions form a reducing space with unchanged top, and neutral flat-sign functions form a further reducing space. Let E be any deterministic nonempty collection of m distinct spatial links at one temporal crossing, 1<=m<=3N. On its temporal-gauge pair x,y write

    H_E(x,y) = sum_(e in E) [1-Re(x_e y_e^-1)],   0<=H_E<=2m.

Each crossing action is the raw Wilson mixed plaquette after integrating the temporal gauge alignment; symmetry under x<->y and simultaneous gauge action holds. Set C_s={H_E>=s}. The symmetric marked kernel T_C=T 1_C in temporal gauge, restricted to gauge invariants, has nonnegative entries but is not asserted PSD. For its gauge-projected even trace powers, average a temporal gauge variable in each marked crossing as in CP24.1. This is exactly the ordinary Wilson cyclic path with the simultaneous event H_E>=s at every step. Fix 0<t<1. On this event at P consecutive steps the sum of the mP distinct marked face actions is >=sP. S19.3 ordinary Wilson weakening to (1-t)beta (also its proof directly from H17.1) gives the actual normalized bound

    Tr(T_C^P|inv)/Tr(T^P|inv) <= [K_t^m exp(-t beta s)]^P.

K_t is independent of n,P,beta, for fixed t; it comes from the partition ratio at fixed fractional weakening, not a free replica constant. Take the even P-th trace root at fixed n,beta. Symmetry and compact Hilbert–Schmidt kernel suffice, no PSD of T_C needed: the even root of the sum of eigenvalue powers tends to the largest absolute eigenvalue. The unitary Perron Doob change gives the marked P_C kernel in the true pi law. Also ||P_C||<=1 by pointwise nonnegative domination by P, since |g| is invariant for any invariant g. Thus

    ||P_C||_inv <= p(s) := min(1,K_t^m exp(-t beta s)).       (AC24.1)

D19.1 instead gives the full attenuation t=1 and K=C beta^(3/4+9/(2n)) by the same root (at fixed n), as in AB24.3. The fractional attenuation is more convenient here for uniform scaled moments; use t=1/2 henceforth, K=K_(1/2)>=1.

For any unit f in actual invariant L²(pi), possibly complex and with no bound on its pointwise magnitude, write e=<f,(I-P)f>. The actual stationary J(dx,dy)=pi(dx)P_x(dy) is symmetric. Exactly as CP24.1, symmetrization gives

    E_J |f(X)|² 1_C
       = Re <f,P_C f> + (1/2) E_J[1_C |f(X)-f(Y)|²]
       <= p(s)+e.                                      (AC24.2)

Use both tests in the invariant space even though individual temporal-gauge rows have been left unprojected. The gauge averaging was used for the trace estimate only; it is not applied separately to X and Y when evaluating this action. The weighted law |f(X)|² dJ is normalized because f has unit stationary norm. For the opposite endpoint the same bound holds by reversibility. There is no claim of independent X,Y or of independent crossing links.

## AC24.2. Actual volume-independent averaged curvature moments

Let Z=beta H_E/m and q>=1 real. It obeys 0<=Z<=2beta pointwise. In the probability |f(X)|² dJ, (AC24.2) gives the tail bound

    Pr_f(Z>=z) <= min(1,exp[m(log K-z/2)])+e.

Let z0=2 log K. The first term is bounded by the tail of z0+W where W is an exponential variable of rate 1/2 (because m>=1); this variable is used only to compute a moment, not to model Wilson fields. Integrating the tail up to 2beta, the exact bound is

    E_J |f(X)|² (beta H_E/m)^q
       <= [2 log K + 2 Gamma(q+1)^(1/q)]^q + (2beta)^q e.    (AC24.3)

Minkowski bounds the shifted-exponential moment; for integer q the Gamma expression is (q!)^(1/q). No factor m,N or dimension of the slow band occurs, even for E the entire spatial slice of links. At every fixed q, d>0, the right hand side is uniformly bounded on the whole physical candidate band [1-exp(-d beta),1] of the actual ordinary transfer, because e<=exp(-d beta). This yields actual normalized slow-state moment bounds of every individual scaled mixed curvature chord sqrt(beta)|1-U_(0i)| (its q-th moment is obtained by taking power q/2 in this estimate, for q>=2) and of the average crossing action across any chosen region without an independent-site approximation. It also gives exponential-in-m tail away from z0, **plus** e; multiplying the latter by exponentially many placements or integrating an exponential in beta is not justified.

At integer offset j>=0 on the same actual stationary path, let Z_j be the corresponding beta H_E(X_j,X_(j+1))/m (E may depend deterministically on j). For implicit path expectation reweighted by |f(X_0)|², Minkowski in ordinary path L², boundedness Z_j<=2beta, and stationarity give

    [E |f(X_0)|² Z_j^q]^(1/2)
      <= [E |f(X_j)|² Z_j^q]^(1/2)
          +(2beta)^(q/2) ||f(X_0)-f(X_j)||_2
      <= C_q + (2beta)^(q/2) sqrt(e) (1+sqrt(2j)).           (AC24.4)

Here ||f(X_0)-f(X_j)||_2²=2<f,(I-P^j)f><=2j e by PSD and Markov contraction. C_q=[2 log K+2 Gamma(q+1)^(1/q)]^(q/2). For any fixed d>0, 0<eps<d and band e<=exp(-d beta), (AC24.4) is uniform in all j<=exp((d-eps)beta), arbitrary m, E and all unit f in the band. For any fixed finite list of such times, Hölder in the one probability |f(X_0)|² d(path) controls products of normalized region action powers by the corresponding fixed higher moments. This supplies actual curvature integrability across subphysical growing windows, not at all fixed physical times on a trajectory j~exp(d beta). The error in AC24.4 cannot be discarded at the matched scale without stronger information.

Off-diagonal absolute moments of these observables between two normalized low states f,g follow by Cauchy–Schwarz in the actual pair or path law: |f(X_0) g(X_0)| weights are bounded in this way by the two state moment controls. In particular these are uniform operator-form bounds, not restricted to a single Perron seed. No rank gain or matched OS overlap follows from moments that may be entirely UV/contact.

## AC24.3. Necessity of the energy price, massless control, normalization

The additive e in AC24.2 is needed absent more structure. In a two-state stationary independent-resampling chain with rare stationary state B of probability p, take C={X in B or Y in B} and unit f=1_B/sqrt(p). The symmetric marked kernel norm is O(sqrt(p)), but E_J |f(X)|² 1_C=1 and e=1-p. So a putative bound just by marked norm for the endpoint-square law fails. This is a high-energy probe, not a counterexample to the exponential slow-band result. Nor does small e imply physical mass gap.

A genuine massless benchmark for the new polynomial moment conclusion is the regulated local scalar Euclidean Gaussian on spatial n³ torus with temporal kinetic term of coefficient one, m_reg=n^-2. Spatial Fourier dispersion E_k obeys cosh E_k=1+[m_reg²+4 sum_i sin²(pi k_i/n)]/2. In the actual stationary Gaussian law and its Markov transition each real mode covariance is 1/(2 sinh E_k), temporal correlation e^-E_k. Take its first even normalized oscillator excitation f=((X_{k=0}/sqrt(Var X_0))²-1)/sqrt(2). It is unit L² with e=1-e^(-2 E_0), physical energy 2n E_0→0 for spacing 1/n (unique finite-cutoff vacuum). The individual field increment Y_x-X_x at any link site is centered Gaussian, with variance

    N^-1 sum_k (1-e^-E_k)/sinh E_k <= 1

because (1-e^-E)/sinh E=2/(1+e^E). It need not be independent of f or of other increments. Cauchy–Schwarz gives E f(X)^2 |Y_x-X_x|^(2q) <= [15 E |Y_x-X_x|^(4q)]^(1/2), uniformly n; this holds also at every temporal offset by stationarity of the unweighted Gaussian and ordinary Gaussian fourth moment of f(X_0). Jensen controls all region averages of increment squares to a fixed power q>=1, uniformly in their size. Thus even the actual counterpart of AC24.3–4 can hold for a gapless low-energy eigenfunction. The Gaussian here is a benchmark, not a substitution for Wilson mixed action.

The proof uses a single entire normalized periodic experiment per trace and a single normalized true stationary pair/path law per state estimate. No independence of the m sites or different crossings has been assumed. Independent complete periods would multiply positive tilted moments and their true partition ratios separately, hence add log costs m log K per period step in the bound; repeating reads of one period has no such replication rule. Spectral state densities |f|² are not independent Wilson experiments, so the moment bound is not an assertion about their sampling cost or an inexpensive tensor rank transfer. Primary source scope as in AB24/CP24: distinct OpenAI Euclidean/arithmetic/adelic/simultaneous and Dedekind records, original November Alpöge outline and separate December archive/mirror records in R23-REPLAY/ALP23; no imported number-theoretic theorem or fresh primary retrieval by this lane.

Reproducible [finite diagnostics](crossing24.py) check exact marked norm/endpoint energy identity, integrated tail algebra, necessity of the energy addend and massless stationary oscillator. Same-lineage only. Next: apply these volume-independent actual slow-state curvature moments when attempting a collective boundary conditional comparison or a physical positive-time witness with controlled support. A polynomial moment does not give uniform exponential sign-flip tilt control (TS24 exposes the tilted saddle), and the compressed/fugacity-interior stationary dynamics need separate normalization/mark bounds. Matched continuum construction, physical vacuum uniqueness and positive spectral edge remain open even for SU(2); general compact simple group problem separate.
