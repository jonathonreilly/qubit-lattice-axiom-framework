# Four-corner simultaneous variation and a genuine collective transfer bound

16 December 2026 UTC, R24 OpenAI Codex worker, same-lineage working argument. This advances the homogeneous-boundary route of CB23/BC23 in two directions: (i) an arbitrary signed coupling and arbitrary exterior normalized mixed-pair variance estimate with the sharp beta power, requiring neither H17.3 nor D19.1; (ii) a volume-free conditional-gradient transfer bound for sums of Wilson polynomials of bounded interaction order (with explicit polynomial dependence on local degree), and a genuine temporal spectral-Dirichlet floor on **all** spatial face-action linear combinations. These are finite-cutoff estimates, not a uniform spectral gap or continuum construction. In particular the transfer floor may be entirely UV/contact.

## B24.1. Four compatible normalized translates of an actual mixed-pair law

Let B>=0, u,v in unit S^3 (SU(2)), and let the true probability density against product probability Haar be

    p(u,v)= exp(Q(u,v))/Z, Q=A dot u+C dot v+k u dot Mv,
    |A|,|C|<=5 B, |k|<=B, M orthogonal on R^4.

For arbitrary real alpha, unary vectors a,b and scalar c, put F=c+a dot u+b dot v+alpha u dot Mv. There is an absolute c_*>0 such that, for every such exterior and parameters,

    Var_p(F) >= c_* alpha^2/(1+B)^2.                          (B24.1)

No restriction on signs, resultant lengths, curvature, positions of maximizers, or probabilities of good exteriors. Compare TM23.3a and MC23.1: this is stronger than the latter's one inverse-beta loss, and removes the former's good-exterior input.

Proof. Set delta=1/2000 and t=delta/sqrt(1+B). Let g=exp(t X), h=exp(t Y), where X,Y independently uniform on the six signed unit imaginary quaternion basis elements. For a fixed choice of the two shifts (or one shift and identity), the translates p_s(u,v)=p(exp(stX)u,exp(stY)v) have exactly total mass one, including when s is any real number. The action Q_s at each u,v has second derivative of absolute value at most (|A|+|C|+4|k|)t^2<=14Bt^2: individual rotations are orthogonal unit-speed actions, and the product term has at most two first derivatives and two second derivatives. If one shift is identity the same upper bound applies. Differentiating normalization at s=0 gives E_p Q'_0=0. Taylor plus Pinsker therefore gives

    D(p||p_1)=E_p(Q_0-Q_1)<=7 B t^2,
    TV(p,p_1)<=sqrt(7/2) sqrt(B) t<=2 delta.

Define w_{g,h}(u,v) to be the pointwise minimum of the four densities
p(u,v), p(gu,v), p(u,hv), p(gu,hv). These are all translates of the same *normalized* probability. The pointwise deficit from p is at most the sum of the three positive parts of pair deficits, so

    int (p-w_{g,h}) <=6 delta.                               (B24.2)

This is a common subprobability, not four independently sampled Wilson fields; its lost mass is averaged over the true local conditional law and the bound holds for every g,h. No pointwise overlap proportional to p was used.

The mixed four-corner difference of F is

    L=F(gu,hv)-F(gu,v)-F(u,hv)+F(u,v)
      =alpha (gu-u) dot M(hv-v).

Its square is at most alpha^2 t^4 since |gu-u|=2 sin(t/2)<=t and similarly for v. Under the six signed shifts, for every fixed u,

    E_g[(gu-u)(gu-u)^T]
      = (1-cos t)^2 uu^T +(sin^2 t/3)(I-uu^T).

Indeed Xu ranges over the six signed tangent unit basis vectors at u. Independence of the two shifts and tr(P_{u-perp} M P_{v-perp} M^T)>=2 (two rank-three subspaces of R^4 share at least two directions) imply

    E_{g,h} L^2 >= (2/9) alpha^2 sin^4(t)
                  >= alpha^2 t^4/72,

where sin(t)>=t/2 for 0<=t<=1. Average first against the true p, then subtract the common-mass deficit with the uniform square bound: int E_{g,h} w L^2 >= (1/72-6 delta)alpha^2 t^4 >= alpha^2 t^4/144. On the other hand writing m=E_p F, the inequality L^2<=4 times the sum of the four corner values of |F-m|^2 and w<=each translated p give int w L^2<=16 Var_p F by four Haar changes of variables. Thus c_* may be taken delta^4/2304 in (B24.1). A zero coupling, antipodal resultants or a degenerate maximizer require no separate limit. Two independent shifts are essential only as *auxiliary choices at one common pair*. A single chosen tangent direction need not produce a nonzero mixed difference after M.

## B24.2. Uniform all-sign boundary-mask cost at finite cutoff

On a periodic 4D Wilson rectangle of periods >=4, let h_f=1-Re U_f and let P_kappa have density proportional to exp(-sum_f kappa_f h_f), with arbitrary deterministic real |kappa_f|<=B. Fix any signed real coefficient array alpha_f, unrestricted amplitude. Pack disjoint pairs of opposite links of candidate faces as in TM23.2: they share exactly their target face and no face meets two distinct packed pairs. The conflict graph has degree at most 228: each pair's two links have at most 19 links (including themselves) incident to a common face, each neighboring link belongs to at most six candidate pairs. A greedy 229-coloring and selection by square weights retains >=(1/229)sum alpha_f^2. Fix the actual complement. The paired variables factor under their true *conditional* law. Each block is B24.1 with unary coefficient vectors comprising the other five staples per link and signed shared coefficient kappa_f, and the restricted F=sum alpha_p h_p has block mixed coefficient -alpha_f; omitted constants are exterior-dependent and immaterial to conditional variance. Conditional variance adds exactly across the packed blocks, not across unconditionally sampled Wilson links. The law of total variance gives

    Var_{P_kappa}(sum alpha_f h_f)
       >= (c_*/229) sum_f alpha_f^2/(1+B)^2.                 (B24.3)

This removes D19.1 from the small-mask lower bound TM23.1, improves MC23.1 for all signed real bounded intermediate couplings, and applies even on inhomogeneous CB23 block references before any homogenization. Reflection positivity is not claimed for arbitrary signed temporal couplings.

For two coupling arrays kappa^0,kappa^1 in [-B,B], interpolate affinely, d=kappa^1-kappa^0, F_Z(s)=log Z(kappa^0+s d). Differentiate the actual finite normalized Gibbs densities twice to get F_Z''(s)=Var_{P_s}(sum d_f h_f)>=c_*/229 sum d_f^2/(1+B)^2. Their affinity A=exp(F_Z(1/2)-(F_Z(0)+F_Z(1))/2) therefore satisfies

    -2 log A >= (c_*/916) sum_f d_f^2/(1+B)^2,
    min(D2(P0||P1),D2(P1||P0)) >= -2 log A.

The last inequalities follow by log-convexity of likelihood moments (or Holder as in MC23). This is a *whole-period* variance obstruction to adding strong interactions without changing the reference, including a sparse separating family of otherwise redundant missing plaquettes. At beta>=1 and relative perturbations |alpha_f|<=D, alpha_f>=-1, taking B=beta(1+D) gives absolute c sum alpha_f^2/(1+D)^2. On a rectangle of volume V with a fraction q of faces changed from zero to full isotropic beta, the lower log second moment is at least c q V, regardless of local overlap of retained plaquettes. For k independent complete samples the likelihood weight's relative variance is (exp(D2)-1)/k for the ordinary normalized importance estimator; independence of the four local translations or repeated cuts in one period would not imply this identity between full sampled fields. This does not prohibit a boundary transport, local conditional comparison, or connected normalized calculation that avoids a raw likelihood weight.

## B24.3. Actual stationary triple, dynamical variance floor with no gauge-volume charge

Return to CF22's full-link actual isotropic Wilson transfer T=M_s C_beta M_s (M_s the spatial half action, scalar conventions immaterial), simple positive top r and normalized Perron vector phi. P is the unitarily equivalent true Markov contraction in pi=phi^2 dx, PSD and reversible. At each fixed finite cutoff, the probability of a stationary triple (Z,X,Y) is exactly

    r^(-2) phi(Z) T(Z,X) T(X,Y) phi(Y) dZ dX dY.

No limiting time-aspect comparison is needed for this identity. Fix Z,Y and the complement of a compatible family of pairs of opposite spatial face links in X, using the same deterministic conflict packing (229 colors is conservative in 3D). The density of the paired X variables factors by the elementary action. For each block the shared face contributes beta u dot Mv, each other spatial staple contributes to its respective unary (three per link), and the two temporal crossing factors add unary terms beta Z_e and beta Y_e, with quaternion orientation chosen as in CF22. Thus B24.1 holds with B=beta for every actual exterior including all rare staples and all endpoints. No additional law of large numbers or uniform good-exterior probability is invoked.

For F_alpha(X)=sum_spatial f alpha_f h_f(X), put f_alpha=F_alpha-E_pi F_alpha. Apply B24.1 to the chosen compatible family in X. Law of total conditional variance (conditioning on Y alone versus conditioning further on Z and the fixed X complement) gives

    E_pi Var(f_alpha(X)|Y)
       >= E Var(f_alpha(X)|Y,Z,X_complement)
       >= (c_*/229)(1+beta)^(-2) sum_spatial f alpha_f^2.

The first expression uses the actual stationary pair marginal. By reversibility it equals ||f_alpha||_pi^2-||P f_alpha||_pi^2=<f_alpha,(I-P^2) f_alpha>. PSD transfer yields I-P^2<=(2)(I-P). In particular for centered normalized marks v_f=beta(h_f-E_pi h_f), matrices G_j[f,g]=<v_f,P^j v_g>_pi, every n>=4 and beta>=1,

    G_0-G_2 >= c I, G_0-G_1 >= (c/2) I                       (B24.4)

as real symmetric matrix Loewner order with c=c_*/916. The test vectors are ALL deterministic real face arrays, any number of sites, even signed zero-sum masks. Gauge and flat-center neutrality hold for elementary spatial faces, so these correlations are in the actual projected neutral restriction without changing the top. The proof differs from the ordinary covariance floor of DC23/TM23: B24.4 controls an actual spectral moment lost across one or two lattice-time steps and has no spatial-volume charge. It is not a lower bound on every Rayleigh quotient without an upper covariance bound.

More explicitly let v_alpha=sum alpha_f v_f and let Pi_epsilon project onto [1-epsilon,1] of the centered P, 0<epsilon<1. Spectral calculus gives

    ||(I-Pi_epsilon)v_alpha||^2
       >= c sum alpha_f^2 - 2 epsilon ||v_alpha||^2.        (B24.5)

In particular a uniform covariance upper on that subspace would preclude these marks from being supported entirely in a tiny top-energy band, but does not exclude a small or even substantial low-energy *component*, and is not proved here. The floor alone is compatible with a massless IR sector. The normalizer and conditional stationary triple are true exactly; no claim is made that finite thermal and Perron expectations of an arbitrary collar differ by o((Nu)^(-1)).

## B24.4. A dimension-free reverse gradient inequality for low interaction-order polynomials

A separate collective estimate attacks BC23.4's volume-loss problem for a specified class of probes instead of arbitrary eigenvectors. On the true slice, let f be any finite linear combination of product monomials in link quaternion variables with the following uniform restrictions: the polynomial dependence on any one link has degree <=d and each monomial has nonconstant factors on at most q distinct links (d,q positive integers; coefficients arbitrary deterministic and number of terms unrestricted). No assumption that f is itself an eigenvector. Spatial sums of bounded-support polynomial readouts, including polynomial collars of fixed spatial support and possibly growing degree, satisfy this condition if they are single-slice functions. The argument gives an explicit polynomial-degree bound

    E_pi sum_e |grad_e f|^2
      <= 13 q K_d(beta) <f,(I-P^2) f>_pi
      <= 26 q K_d(beta) <f,(I-P) f>_pi,                    (B24.6)
    K_d(beta) = 3[d+6 beta sqrt(N_d/2)]^2,
    N_d=binom(d+4,4).

This is an L^2 gradient bound, not CF22.3's prescribed fixed-direction L^1 bound. No volume, rarity/staple activation or independent-mode ansatz. In particular K_d grows at most polynomially with d,beta, even if d grows as beta^2. It is **not** an all-L2 Poincare inequality: the restrictions on probes and inequality direction are essential.

One-link estimate. Let V_d be the complex space of restrictions of polynomials of degree <=d in four real coordinates on S^3 (dim m<=N_d). Work with its actual vMF probability mu proportional to exp(R dot u) with arbitrary R in R^4. For each of the three unit imaginary left generators D, the operator D preserves V_d and its eigenvalues are i j, |j|<=d. Indeed the rotation u->exp(tX)u acts on V_d by a circle group of trigonometric polynomials of order <=d; the Haar inner product makes this representation unitary, and averaging against exp(-i j t) gives the eigenspaces. The eigenvalues do not change when the inner product is replaced by L2(mu). On V_d the Hermitian operator D+D^* is minus the compression of multiplication by D(log density): integration by parts uses the Haar-invariant left generator, and no boundary. Its norm is <=|R|. In a mu-orthonormal complex Schur basis, D is upper triangular with imaginary diagonal; every strictly upper entry of D+D^* is exactly the corresponding entry of D. Hence the strictly upper triangular part has squared Hilbert-Schmidt norm <=(m/2)|R|^2 (each such entry appears twice in the Hermitian Frobenius norm, and that latter norm is <=sqrt(m)|R|). The diagonal norm is <=d. The operator norm of D is therefore at most d+sqrt(m/2)|R|. Apply to p-E_mu p (constant derivative zero) and sum the three squared derivatives, which form the round metric's orthonormal left frame. This proves

    E_mu |grad p|^2 <= 3(d+sqrt(N_d/2)|R|)^2 Var_mu(p)

with exact normalization and no assumption |R|>0. This crude bound is enough for polynomial degrees varying with beta.

Coloring and product degree. Color raw spatial links by conflict if in a common spatial plaquette. Each link touches at most 12 other links in spatial plaquettes (4 incident faces each with 3 other links), so <=13 colors suffice. In the stationary triple, condition on both endpoints and the complement of one color C. The conditional probability of X_C is a product of independent vMF laws with resultants of length <=6 beta, by the Wilson action as above, now no shared face. For this **fixed** exterior, write E_e for integrating one link against its conditional vMF probability. Commuting orthogonal conditional projections give the product Hoeffding decomposition f=sum_{S subset C} f_S, where f_S=prod_{e in S}(I-E_e) prod_{e notin S} E_e f. Every component with |S|>q is zero by testing on each input monomial. Consequently

    sum_{e in C} E_mu Var_mu(f|other active links)
       = sum_{S nonempty} |S| ||f_S||_mu^2
       <= q Var_mu(f).

Each conditional section in e is still a polynomial of degree <=d. The one-variable generator estimate and this product decomposition give E_mu sum_{e in C}|grad_e f|^2<=q K_d(beta) Var_mu(f). Integrate over the actual triple exterior, use E Var(f|Y,Z,X_{C^c})<=E Var(f|Y)=<f,(I-P^2)f>, then sum over <=13 colors. This proves B24.6. In particular the orthogonality/interaction order, not a false assumption of unconditional link independence, prevents a volume factor.

A quantitative constraint on a candidate slow witness: if g is centered, ||g||_pi=1, <g,(I-P)g><=epsilon, and an f as above approximates g with ||f-g||_pi<=eta, then

    E_pi sum_e |grad_e f|^2 <= 26 q K_d(beta)(sqrt(epsilon)+eta)^2.

Indeed the square root of I-P is a bounded contraction, and the triangle inequality for this Dirichlet seminorm applies. Thus on exponential physical scales any proposed nearly-pure slow vector that is approximated with exponentially small L2 error by polynomially bounded-degree and interaction-order probes must have vanishing aggregate gradient with a specified budget, rather than merely small variation in each prescribed direction. The missing step is to show a uniform lower gradient edge on such slow physical witnesses (after all gauge-neutral/low-momentum considerations), or to prove that arbitrary slow eigenvectors admit such a controlled approximation. Neither low interaction order for a spectral-filtered local mark nor a universal stationary Poincare bound follows from the algebra. B24.6 is not asserted for a polynomial of multiple time slices treated as though it were a single-slice field with the same state norm.

## Controls and decision

The mixed variation isolates an action's noncancelling bilinear coefficient even if all unary linear variations cancel at a flat configuration. Keeping only one fixed tangent shift in each link can destroy the mixed response (choose M with the directions orthogonal); testing all signed three-dimensional tangent directions is what guarantees the rank-two intersection. Normalization and comparison of the four translates cannot be replaced by independent full fields. The diagnostic below checks the exact tangent and finite-shift algebra, common-minimum change-of-variables comparison in a finite quaternion subgroup, the nonnormal Schur estimate on a weighted circle-polynomial space (whose weighted adjoint identity can be computed separately), product Hoeffding degree bound, and massless controls.

For a concrete massless transfer control tensor an OU Markov operator with rho=exp(-2*pi/n) (stationary scalar Gaussian, even excitation (x^2-1)/sqrt(2) with eigenvalue rho^2) with independent resampling of any number of centered unit-variance contact marks. On the latter marks G0-G2=G0-G1=I exactly; their high-frequency innovations can supply every B24.4 floor. The even oscillator's heat excess is at least exp(-4*pi*u/n), bounded away from zero at fixed u/n. Taking a_n=n^(-1/2) gives physical side n a_n->infinity and its energy 4*pi/(n a_n)->0. Thus a floor on a particular action readout, even uniform in all coefficients, cannot by itself exclude a massless neutral sector. B24.6 also cannot do so: additive linear Fourier modes of a long-wave Gaussian can have gradients per L2 norm tending to zero. The current approach strengthens the actual boundary conditional comparison for arbitrary signed exteriors and exposes a collective polynomial-order dynamical restriction, but does not supply the missing homogeneous inter-block neutral contraction or physical-time matching.

Source scope: reused the pinned primary readings and exact locations from R23-REPLAY/reading-openai/reading-alpoge. In particular the OpenAI/math Euclidean common-index prices and modular shared-label rank/minor comparison do not see Gibbs weights for an invertible rescaling; the adelic/simultaneous theorems charge compatible all-place losses, and the Dedekind activation explicitly charges normalization. Here the common object is the same Wilson conditional density, four compatible translates with min mass paid once, and the mixed difference lower survives all unary cancellations. This is not an arithmetic product formula or minor/divisibility bound. Distinct Alpöge November outline concerns iterated theta lift multiplicity/common periods; the December collaborative release has separate metric and displacement hypotheses and source/mirror scope logged in ALP23. Our product Hoeffding decomposition is ordinary orthogonal conditional projections on one true stationary triple, not automorphic multiplicity or independent copies of the microscopic field. No fresh primary retrieval or archive/Lean check by this worker, and no new arithmetic theorem imported. Scoped search of existing branch notes for conditional Poincare, maximal correlation, simultaneous heatbath, and temporal-Dirichlet face-action floor found CF22, BC23, TM23, MC23, and DC23; the latter ordinary covariance estimates were not temporal difference estimates. No priority claimed. Same-lineage working derivations, [finite diagnostic](boundary24.py), no independent/formal verification.

Next: exploit B24.6 on an actual physical OS witness rather than presume bounded interaction order for vacuum-orthogonal eigenvectors; derive a gradient/overlap lower bound after true physical smoothing or find a falsifier. For RC23/VT23, B24.4 handles only the UV spectral moment, not the finite-aspect thermal-minus-Perron collar expectation; the latter and the homogeneous boundary neutral mixing remain live. Nontrivial matched isotropic continuum, unique physical vacuum and strictly positive physical edge are unresolved even in SU(2), separately from the compact simple group problem.
