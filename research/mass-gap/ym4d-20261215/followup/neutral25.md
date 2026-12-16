# Common anchor-cap erasure of logarithmically many interacting links and rare physical-lag shells (NE25)

R25, 16 December 2026 UTC, OpenAI GPT-6.2 same-lineage worker. Conditional on the previous actual Wilson simultaneous face attenuation estimate S19.3/H17.1 and its trace-root uses AB24.1, AC24.1 (not an independent audit of those estimates). New relative to CP24: (i) anchorable subsets may contain links sharing other spatial plaquettes, (ii) use simultaneous sums instead of individual good-staple tests, (iii) erase order beta (or more generally order log lag) links with exponential-in-beta squared error uniformly in the entire low band, (iv) physical-lag almost-invariant rare sets from IH24 need not already satisfy an exponentially small *one-step* escape bound. The common projection is on the actual normalized Wilson row, not a product reference. Still does not control all spatial links together or exclude collective rare shells.

## NE25.1. Exterior anchor geometry and fractional simultaneous costs

Use the true temporal-gauge ordinary Wilson transfer, probability Haar, on cubic spatial n>=4, beta>=2, as CF22/CP24. T(x,y)=M(x)K(x,y)M(y), M the spatial half action, K(x,y)=prod_e exp(beta Re(x_e y_e^-1)); irrelevant constants suppressed. Its simple positive Perron function psi, eigenvalue r, stationary pi=psi^2 dx with unit normalization, true PSD Markov P and symmetric stationary pair J are exactly those of CP24. Restrict to invariant and flat-center neutral functions when using projected Wilson; all estimates actually allow all gauge-invariant functions on this uncompressed ordinary law.

Fix ANY deterministic subset I of k>=1 distinct spatial links such that for each e in I one can select a spatial anchor plaquette p_e containing e and no other member of I. These plaquettes are automatically distinct. No restriction on whether members of I share their *other* plaquettes. For example choose x-oriented links at even y rows with their anchor between that row and the next odd y row, omitting the final even row on odd periodic sides. Such links can share xz plaquettes, unlike CP24's compatible sets. Fix the exterior z=x_{-I}. From the other three link factors of p_e, obtain its unique unit quaternion completion u_e(z) such that

    h_{p_e}(x)=1-Re U_{p_e}(x)=1-x_e dot u_e(z)
             = |x_e-u_e(z)|^2/2.

Cyclic invariance of real quaternion trace (and real part unchanged by inversion) handles either link orientation. The completion is gauge covariant, as well as covariant under common flat-center signs. Define H_s(x)=sum_{e in I} h_{p_e}(x) and H_c(x,y)=sum_{e in I} h(x_e y_e^-1). In concatenated Euclidean chord norm of I, these are exactly half the squared distance from u(z) and from each other on one crossing.

Let K>=e (Euler's number) be any upper bound on the absolute K_{1/2} of AB24.3/AC24.1, independent of n,beta,k. For positive real s,t set

    p_s=min(1,K^k exp(-beta s/2)), p_c=min(1,K^k exp(-beta t/2)).

Indeed repeated anchor set on each time slice consists of distinct faces and AB24 fractional weakening implies each-slice event H_s>=s on a complete even period P0 has true normalized probability <= (K^k exp(-beta s/2))^P0. Trace roots at *fixed cutoff* give ||1_{H_s>=s} P^{1/2}||^2<=p_s on invariants, by AB24.1 and equality of the norms of AA* and A*A. Similarly AC24.1 gives ||P_{H_c>=t}||<=p_c for the symmetric marked kernel. Neither event requires independence of the k plaquettes. In particular for any invariant f (real or complex), not necessarily an eigenvector, write E=<f,(I-P)f> and N2=||f||^2. Since (1-sqrt(lambda))^2<=1-lambda on [0,1],

    ||1_{H_s>=s} f|| <= sqrt(p_s N2) + sqrt(E),
    E_J [|f(X)|^2 1_{H_c>=t}] <= p_c N2 + E.                 (NE25.1)

The first inequality uses f=P^{1/2}f+(I-P^{1/2})f, then triangle and actual normalized spectral calculus. The second is the exact symmetric marked kernel and energy identity CP24.1/AC24.2. Thus no band cutoff or 1/rho appears in this form-bound improvement, including if f has rare large amplitudes.

## NE25.2. Common-row anchor projection with sharper likelihood-ratio oscillation

Let b=sqrt(2s), c=sqrt(2t). For each exterior define the common region O_z of intermediate y such that ||y_I-u(z)||<=b+c. Define a good set G independent of f by H_s(x)<=s and P_x(O_z)>=1/2, with x's own exterior z. If H_s<=s and Y outside O_z then H_c>t, by triangle inequality. Applying NE25.1 and the elementary conditional probability bound to failures of the second condition gives

    integral_{G^c} |f|^2 dpi <= (sqrt(p_s N2)+sqrt(E))^2
                               + 2p_c N2 + 2E.             (NE25.2)

Good is gauge and flat-sign invariant since the anchors and normalized rows are equivariant. Define Q_I projection in L2(pi) onto functions equal to zero off G and constant as function of I on each exterior z within G:

    Q_I f(x)=1_G(x) E_pi[f(X)| X_-I=z, X in G],

zero where conditional G mass is zero. Its range is not assumed finite-dimensional in z.

For x,x' in G with the same z, consider their actual probability rows restricted and renormalized on the common O_z. The row density before this second normalization is K(x,y) M(y)psi(y)/int K(x,w)M(w)psi(w) dw; the conditional O normalization swaps the denominator to that integral restricted to O_z. Hence the log likelihood ratio of the O-normalized rows differs by a constant from beta sum_{e in I}(x'_e-x_e) dot (y_e-u_e). Since ||x'_I-x_I||<=2b, this log ratio has total oscillation width at most

    V = 4 beta b(b+c).

A precise elementary overlap lemma: if probability densities q,q' have ratio r=q'/q in [a,b'] with log(b'/a)<=V, 0<a<=1<=b', then their common mass is at least 2/(1+exp(V/2)). To see this, E_q r=1 and convexity bounds (r-1)_+ by the chord through a,b', so TV<=((b'-1)(1-a))/(b'-a). For fixed ratio R=b'/a, the maximum is at a=1/sqrt(R) (differentiate in a, or use aR+1/a>=2 sqrt(R)), giving TV<=(sqrt(R)-1)/(sqrt(R)+1). Limits include equal rows. This charges HALF the log-likelihood oscillation in the exponential, not an unnormalized pointwise density price. Since both full rows place at least 1/2 on O_z, their full common mass is at least

    alpha=(1/2) exp(-V/2)=(1/2) exp[-4 beta(s+sqrt(st))].

The same actual intermediate y, not two independent fields, is compared. For min-row measure m of these two full rows, pointwise triangle/Cauchy gives |f(x)-f(x')|^2 <= (2/alpha) int (|f(x)-f(y)|^2+|f(x')-f(y)|^2) dm. Integrate using the symmetric pair measure pi(dx)1_G(x) pi(dx'|z,G), w.r.t. same z. Both marginals are pi 1_G. Half the resulting integral is int pi(dz) pi(G|z) Var_pi(f|z,G), bounded by 4E/alpha: each m-term lies under its own actual stationary pair measure, whose total square defect is 2E. Add NE25.2. For all invariant f, with no boundedness, no rank, no assumed global variance edge, we have the common projection quadratic-form inequality

    ||(I-Q_I) f||^2 <= (sqrt(p_s N2)+sqrt(E))^2
                        + 2p_c N2 + [2+8 exp(4 beta(s+sqrt(st)))] E
                    <= (2p_s+2p_c) N2
                        + [4+8 exp(4 beta(s+sqrt(st)))] E.    (NE25.3)

This is not a full stationary conditional heatbath erasure on every fiber; retaining G is essential. For exterior with pi(G|z) tiny, pi_f(G^c) small does not imply pi(G^c|z) small in the |f|^2-weighted exterior law.

## NE25.3. Logarithmic-size coherent erasure; actual physical-lag shell prediction

Fix any real d>0, beta sufficiently large, and k<=d beta/(64 log K). Set s=t=d/16. Both tails p_s,p_c<=exp(-d beta/64), and exp(4 beta(s+sqrt(st)))=exp(d beta/2). Hence on the entire invariant band [1-exp(-d beta),1],

    ||(I-Q_I) Pi_band||^2 <= 4 exp(-d beta/64)
                              +4 exp(-d beta)+8 exp(-d beta/2).   (NE25.4)

This improves the CP24 O(beta/log beta) size with polynomial error to O(beta) anchored size with exponential error. No band-rank factor or spatial-volume factor occurs, though the projection still acts only on a microscopic selected set. In particular any bounded multiplication operator F conditionally centered in this same G (E_pi[F|z,G]=0) has Q_I F Q_I=0 and ||Pi_band F Pi_band|| bounded by 2||F|| times the square root of NE25.4.

There is a direct lag-u version of NE25.3, useful for IH24's rare almost-invariant sets. Fix integer u>=2, k<=log u/(64 log K), set s=t=(log u)/(16 beta), with the same G/Q_I construction. Put m=ceil((u-1)/2). For arbitrary invariant f of unit norm, d_u=<f,(I-P^u)f>, take g=P^m f. PSD [0,1] spectrum gives

    ||f-g||^2 <= d_u,   ||g||<=1,
    <g,(I-P)g> <= d_u/u.

For the last inequality use (1-lambda)lambda^(2m) <= (1-lambda^u)/u because 2m>=u-1 and sum_{j=0}^{u-1}lambda^j>=u lambda^(u-1). For the first, m<=u and (1-lambda^m)^2<=1-lambda^u. Now NE25.3, followed by triangle for the projection, gives

    ||(I-Q_I) f|| <= sqrt(d_u)
       + sqrt(4 u^(-1/64)+(4/u+8/sqrt(u)) d_u).                (NE25.5)

Here u may vary with n,beta arbitrarily, provided the stated size condition; no matching, heat budget or u-uniform Perron convergence is assumed. The trace-root inputs were at fixed cutoff first. In particular at any hypothesized physical scale u>=exp(d beta), this applies to every anchorable set of size at most d beta/(64 log K), even for an almost-invariant rare shell that only has d_u=o(1), not a known exponentially small one-step energy. For such shells NE25.5 captures an actual geometric restriction beyond IH24: the same Q_I works for all of them.

Concretely for any measurable invariant A with pi(A)>0 let f=1_A/sqrt(pi(A)), so d_u=Pr_{J_u}(X in A,Y outside A)/pi(A) exactly. Let a(z)=pi(A|z,G), and predict A by Ahat=G intersect {a(z)>=1/2}. On the good fiber, the conditional misclassification probability min(a,1-a)<=2a(1-a). Outside G the predictor is zero. Therefore

    pi(A triangle Ahat)/pi(A) <= 2||(I-Q_I)f||^2.             (NE25.6)

This relative-error bound remains valid if the stationary probability of the shell tends to zero. If IH24's finite heat premise held and produced a slow set with d_u->0, then outside one common G and up to vanishing relative error, membership in A is already predicted from the exterior of any given large anchored subset. The set Ahat depends on G as well as z; do not claim pure exterior prediction or multiply estimates from many I without new control of simultaneous errors.

## Controls, sources, and next duty

The anchor condition is stronger than just knowing that every selected link has a face incident to it. A whole spatial slice has no such exterior anchor; an interior connected cluster may have unanchored loops (gauge orbit redundancy does not furnish general curvature completions). Even for anchorable sets of extensive size, the price K^k in the rare bound is exponential; this estimate does not control macroscopic color erasure in physical volume. It is a common-law bound, not a sampling estimator. For r independent full Wilson periods the weakening ratio/Markov costs multiply per period, hence add r*k*log K per marked layer; the almost-invariance and conditional fibers in NE25.3/5 instead use one path law, not independent replications. The normalized O denominator is indispensable.

A massless control satisfying much stronger *conditional* microscopic erasure: let a local periodic scalar Gaussian on n^3 sites have m_reg=n^-2, cosh E_p=1+(m_reg^2+laplacian(p))/2, stationary precision Q_p=2 sinh E_p, normalized transfer eigenfunction f=sqrt(Q_0/N) sum_x X_x, N=n^3. Then unit normalized f has eigenvalue exp(-E_0) and at spacing a=1/n, physical energy n E_0->0. For ANY k selected sites (even sharing ordinary interaction terms), conditional variance equals (Q_0/N) 1_I^T Q_II^-1 1_I <= k/N, because Q_II>=Q_0 I. Thus full untruncated conditional projection erases k sites with squared error <=k/N, much smaller than NE25.4 when n exponential in beta and k=O(beta); also true physical lag u=n has d_u=1-exp(-n E_0)->0. No exclusion of this mode from actual microscopic erasure alone. This control is not Wilson; it tests the inference from microscopic prediction to all-volume gap, not the anchor identity. Positive finite-cutoff kernels can also have rare metastable sets exactly predicted by a collective redundant coordinate outside every small I; IH24's two-sector controls remain relevant.

Source locations: reused saved pinned [OpenAI record](reading-openai.md) (Euclidean common-index geometry, arithmetic rank/minor and shared-label comparisons, compatible adelic and simultaneous comparison, Dedekind normalization/activation), separately [Alpöge record](reading-alpoge.md) (original November remark.pdf common periods and theta multiplicity and distinct December modules, mirror limits). No new primary retrieval or Lean verification by this worker; those are separate R25 lanes. The common object here is O_z and the true normalized likelihood-ratio oscillation; shared label is the exterior z; spectral lag smoothing charges actual normalized transfer. No imported number theory assertion. [Finite diagnostic](neutral25.py) checks anchor orientation, sharp overlap, conditional projection comparison with correlated finite kernels, physical-lag smoothing and relative shell classification, and the massless control. Same-lineage mathematical working derivation only, no independent/formal proof.

Next: combine these relative rare-shell predictions over an actual physical block *without* paying its spatial volume or assuming the projections commute; or obtain a genuinely collective boundary inequality that excludes slow sets encoded in many exterior variables. NE25 remains local in the number of links, despite exponential error. Establish the actual fixed-box heat budget and nontrivial matched continuum construction in parallel. Neither unique physical vacuum nor strictly positive physical spectral edge is established even for SU(2); general compact simple groups remain a separate obligation.
