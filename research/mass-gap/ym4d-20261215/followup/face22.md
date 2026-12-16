# Spatial face-noise interpolation: exact sector comparison, and loss of label fidelity

R22 lead, 16 December 2026 UTC. Same OpenAI GPT-6.2 lineage, effort not separately exposed. A new positive interpolation between the spatial-closed temporal-fully-soft sector of MS21 and the unrestricted adjoint transfer. The uniform result controls individual synthetic-sector eigenvalues even on a common decoder compression, but exhibits why synthetic-sector normalization alone cannot move the physical magnetic label. No claim of continuum matching or isotropic spectral edge.

## FN22.1. Exact endpoints, with the continuous fields retained

Fix spatial torus side n>=5, N=n^3 and beta>=2. Let A be the spatial SO(3) link record, and choose measurable SU(2) lifts. Put r_f=Re U_f for the corresponding spatial plaquette f, t_f=tanh(beta r_f), and let sigma be a closed spatial 2-cochain representing any of the eight magnetic classes. Use probability Haar, and fair independent spatial link bits a in the *reference* sum. For 0<=theta<=1 define

    W_{theta,sigma}(A)
      = product_f [e^{-beta}cosh(beta r_f)] F_sigma(theta,A),
    F_sigma(theta,A)
      = E_a product_f (1+theta (-1)^{sigma_f+(d a)_f} t_f).

This is a strictly positive bounded multiplier at each finite beta (including theta=1), invariant under lift and gauge choices by changes of the a variables. Equivalently each factor before averaging a is the SU(2) face weight

    K_theta(r) = (1-p)e^{-beta(1-r)} + p e^{-beta(1+r)},
    p=(1-theta)/2.

It is the actual raw Wilson theory with independently *referenced* spatial face noises e of Bernoulli(p), then coupled via the continuous action. Put C equal to the positive cosh SO(3) temporal link convolution, with the commuting vertex gauge projection; all raw spacetime path traces below use this projection. Scalar convention fixed across sigma and theta. T_{theta,sigma}=W^{1/2} C W^{1/2}. It is positive compact, real kernel nonnegative, and has finite trace powers as in CT21/PT20. At theta=0 it is exactly unrestricted adjoint, every sigma giving the same operator. At theta=1 it is the MS21 constant sigma sector with temporal cube fugacities ALL 1: integrate its independent mixed signs, then average remaining spatial lifts, or use the nonzero spectra of M^{1/2} C M^{1/2} and C^{1/2} M C^{1/2}, since C has range in the even-link subspace. The spatial code mass and temporal link-normalization scalars cancel from its own normalized heat. This interpolates along independent *face* errors, not the PT20 cube-fugacity law.

For every theta this maintains actual constant-class **raw twisted model** trace dominance over every other class. In raw SU(2) coordinates with full periodic spacetime Haar, the temporal face weight is K_0, the spatial weight K_theta with fixed signs sigma. Before gauge integration each crossing K_theta is PSD by its nonnegative even/odd power-series coefficients in quaternion inner product; K_0 likewise. A fixed negative sign is a commuting central sign unitary on a crossing link. Apply the signed Schatten fold D19.1/S19.2, first in each spatial direction, stripping all fixed spatial crossing signs, copying tangential weights from one slice at each step, without changing theta. After three folds every fixed spatial sign is removed, so each terminal replicated partition is the same untwisted Z_0. This uses no period change or independence of actual plaquettes. Thus Tr T_{theta,sigma}^P<=Tr T_{theta,0}^P for P>=4 and similarly for tops at fixed cutoff by P->infinity. This does not compare the own-normalized heats just by raw trace dominance.

## FN22.2. All synthetic twists have nearly identical entire spectra near adjoint

Expanding the finite exact link average,
    
    F_sigma(z,A) = sum_{q: d^T q=0} z^{|q|} product_{f in q} t_f (-1)^{sigma dot q}.

All coefficients with |q|<n^2 are independent of sigma: by MG21.1, a primal spatial 2-cycle pairing oddly with a closed flux sigma has at least n^2 faces (one from each of n^2 disjoint parallel winding dual lines). This is a statement about support, not sign cancellations of the Wilson weights. In particular it holds pointwise for every continuous record, including arbitrarily bad curvature.

Here is uniform analytic control needed to convert this equality to log and normalized spectra. The graph of spatial faces joined when sharing an edge has degree+1<=D=16. Every connected component of a 2-cycle is itself a cycle (all faces incident on a given edge in its support lie in the same component). Thus for any subset S of the 3N faces the restricted polynomial is an exact hard-core polymer sum over connected cycle supports, with activity z^{|B|} product t_f (-1)^{sigma dot B} and incompatibility by touching face graph. Include the empty support. Take theta_* =1/(100D^2), delta=1/(2D). For |z|<=2theta_* the CT21.4 deletion recurrence at a nominated face f gives

    F_S = F_{S-f} + sum_{B containing f, connected cycle in S} w_B F_{S-N[B]}.

Inductively all smaller subsets have |F_J/F_{J-g}-1|<=delta. Hence |F_{S-N[B]}/F_{S-f}|<=(1-delta)^(-D|B|)<=e^{|B|}. Count at most D^{2(k-1)} rooted sets of size k. The entire deletion sum in absolute value is bounded by 2 e theta_* /(1-2 e theta_* D^2)<delta; induction closes, giving zero-free and |log F_sigma|<= 2delta(3N) throughout disk, using the branch zero at z=0. This is uniform in A,beta,sigma. Logs have equal Taylor coefficients for degree <n^2 because the polynomials do. Cauchy on radius 2theta_* and tail sum at any real 0<=theta<=theta_* yield

    |log(W_{theta,sigma}/W_{theta,0})(A)|
       <= 24 delta N (theta/(2theta_*))^{n^2} =: epsilon(n,theta).

No inverse-volume selector probability appears. Let D_g be ANY common measurable slice projection by multiplication, in particular a preferred-sign decoded-class selector from F20.6 (or no selector). Nonzero spectra of D_g T_sigma D_g coincide with C^{1/2} D_g W_sigma C^{1/2}, by the two orders of B B^*, since D_g commutes with W. These positive operators are Loewner sandwiched between e^{+-epsilon} times the analogous one for sigma=0. Min-max compares every nonzero ordered eigenvalue, including the actual top r_sigma of this compression, within those factors; their ranks agree. Assume D_g nonzero in the range relevant to C so the top is positive. For integer u>=4 (or any trace-class power) the own-normalized heat comparison is therefore

    |log Tr[(D_g T_sigma D_g/r_sigma)^u]
         - log Tr[(D_g T_0 D_g/r_0)^u]| <= 2u epsilon(n,theta).

This is a **true individual compressed heat** estimate within this alternative model. Uniform all beta and even at arbitrary exponentially growing n,u as beta->infinity. It is not the assertion that a given reference sigma matches the physical decoded sector. For the same reason all ordered differences of dimensionless excitation energies satisfy |E_j(sigma)-E_j(0)|<=2epsilon, with positive eigenvalues only.

## FN22.3. The reference label has a fidelity obstruction

At the high-theta end sigma=0, work in raw SU(2) lifts (a=0 after change of variables). Each spatial face has reference e=1 with probability p. Its effective signed action h_f=1-(-1)^e r_f; actual errors are correlated, not independent. For arbitrary deterministic spatial marks S across any periods P,n>=4, one has

    Pr_0(e_f=1 all f in S) <= [p/(1-p)]^{|S|}.

Proof: factor p^{|S|} from the numerator, leaving fixed negative Wilson weights on marked faces and K_theta on others, temporal cosh unchanged. Under the all-axis signed Schatten folds strip the sign of each marked face when it crosses the folding axis (fixed sign unitary commutes with its positive convolution); until then a tangential marked weight is simply copied. In each terminal orientation class of marked faces, the unsigned Wilson weight is bounded pointwise by K_theta/(1-p), so the ratio to the common unmarked denominator is <=(1-p)^(-V |O|). Average |O|=|S|/V from S19.2. The reference p^|S| is not replicated by mistake. All folds maintain the same periods and probability-Haar factors.

Likewise for effective preferred errors h_f>=1 on any deterministic spatial mark set, weakening beta to 1 at just those faces gives the exact tilt; summed e weights still have nonnegative Gram coefficients since theta>=0. S19.2 yields normalized tilt <=(C beta^{9/2})^{|S|}, uniformly p<=1/2: terminal models with marks have weights <=1; the true unmarked reference denominator has lower pressure >=(1/2)^{6V} Z_W by retaining all zero signs (spatial p0>=1/2, temporal fair). Use H17.1. Thus Pr_0(h_f>=1 all f in S)<=(C beta^{9/2}e^{-(beta-1)})^{|S|}.

The preferred spatial word differs from zero (equivalently the exact lift word) only on e errors or h>=1 errors. For any marked set S, split it into the two types, apply Cauchy-Schwarz to joint event and sum subsets; get simultaneous error bound b^{|S|}, b=sqrt(p/(1-p))+sqrt(C beta^{9/2}e^{-(beta-1)}). F20.6 nearest closed decoding and winding component count now give

    Pr_0(g(A_i)!=0) <= 3N d^n/(1-d),  d=2*12^2 sqrt(b), if d<1,

including a tie. Fix p sufficiently small independently of n,beta (no claim optimal); beta sufficiently large gives d<=1/2. Consequently zero reference at high theta has faithful one-slice decoder with exponentially small error, and its decoded-zero compression compares to its actual normalized full heat (union bound finite period and stationary pair Rayleigh, as MS21.5). Specifically if δ_n=3N d^n/(1-d), trace fraction at period u>=4 is >=1-uδ_n, own top fraction >=1-2δ_n, hence (1-uδ_n)<=M_compression/M_full<=(1-2δ_n)^(-u) when positive bounds apply. Fixed-cutoff stationary passage justified by compact positive transfer top with finite multiplicity, as in MS21.5.

At low theta, however, for any closed sigma ensemble, pointwise multiplier comparison applies to the entire finite-cycle law of A. At common period P, its probability density ratio to that for sigma=0 is between exp(+-2P epsilon), because both path weight and its true denominator are compared. For uniform prior on the eight reference labels, any decoder from the whole A record has mean success <=e^{2P epsilon}/8 (sum its disjoint class-event probabilities under reference zero). Even a randomized decoder cannot do better, by the same sum-to-one. For k INDEPENDENT full-cycle experiments sharing a reference label (including their respective true normalizers), the bound becomes exp(2kP epsilon)/8; observing k cuts of a single experiment does not yield k independent samples. At physical exponential n,P, bounded theta<=theta_* and kP N (theta/(2theta_*))^{n^2}->0 (e.g. log k=o(n^2)) total repetitions, success tends to chance, while the same-label heat comparison above is exceptionally accurate. No claim that the zero label alone fails, since it could dominate the actual distributions of all reference labels. This invalidates the inference that the artificial sigma label remains identifiable merely because normalized traces can be compared throughout a positive interpolation. At theta=0 the distinction is exact: all synthetic sigma ensembles literally have the same law. The actual physical decoded projection in unrestricted adjoint still has an independent denominator and continuous dynamics.

## Controls, source scope, next obligation

A tensor factor with trivial sign and independent massless oscillator commutes with all projections above. Its normalized heat multiplies every trace ratio by the same factor (thus cancels in all comparisons) and has nonzero excess at fixed u/n. Hence individual synthetic sector comparison is not a physical lower edge. No general compact-simple-group proof.

Searched main at 8b11ae2bb95e641494fe75ed83d108ee712fa3a9 for "plaquette admixture magnetic twist polymer" and open PRs for "magnetic twist polymer Yang Mills", no hits; relevant prior branch distinct D20.4 small cycle polynomial (on dual *defect* loops), MG21.1 code distance, MS21.1-3 raw sector folds, F20.6 and CT21.4. Literature query on twisted partition/reflection positivity located Tomboulis--Yaffe vortex-free-energy discussions and de Forcrand--Jahn; no priority assertion, no imported literature theorem. The novel use here is a positive spatial face-admixture reference with exact endpoints and pointwise topological cancellation on its actual spatial weight.

Read at OpenAI/math pin d8a83e95f2784780115951f4e26343f0de305676: Euclidean intro.tex 12–118 (width and restriction/direct sum distinction); Arithmetic main.tex 432–520 (minor/divisibility comparison), 6991–7084 (affine code Gaussian cut); Adelic main.tex 368–459 (compatible norms/global height); Simultaneous main.tex 781–864 (one support, joint motion); Dedekind main.tex 5813–5876 (mask activation, per-copy normalized costs/order of limits). Here the exact common-label character average keeps weighted continuous law; the degree cancellation is finite binary homology, not arithmetic divisibility, and the log comparison needs its own zero-free proof. No number-theoretic theorem is used.

Separately revisited Levent Alpöge's November alpo.ge/remark.pdf p.1 iterative theta lift at square-root chain length and saved p.4 items 8–10,12,14–16 (seesaw/common period, amplification and averaging); original December collaborative Alpöge–Anonymous–Claude MIT source index lines 0–19 and project-zeros verification index 0–23. At unofficial mirror Deicyde/alpoge-dec14 pin e4d4ff2f8631c051f6ddfc27bb8e47996bd4ff92, read M40988:12–28, M29208:27–71, M71675:18–75, M56340:18–43, M62381:21–46, M98999:12–37, M13249:24–37, M58923:12–20, M87040:11–17, M80051:11–22. These state conditional arithmetic norm/approximation inputs and show their square-scale comparison and truncation, with delta<1/2 in passage via ceil sqrt(x), culminating in half-plane nonvanishing. Not an archive byte match or independent Lean replay; the original MIT report is separate from November outline. The concrete replication test above rules out uncharged multiplicity across common **actual** periods; there is no transfer of theta-lift or arithmetic height hypotheses to Wilson.

Next: seek a genuine conditional comparison of the same physical decoded sector across the middle of this face-admixture interpolation, or bypass it via actual MS21 spatial-cube release and continuous heat. The present sector normalized comparison does not give M_theta relative to M_1 at changing theta. Its purpose is to delimit one positive interpolation and isolate the label issue. Physical nontrivial matching and unique continuum vacuum remain unresolved.
