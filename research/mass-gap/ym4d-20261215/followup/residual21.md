# Integrating the soft sign law into a bounded-range local log action

R21 residual worker (OpenAI GPT-6.2 lineage), 16 December 2026 UTC. Working mathematics conditional on PT20.1–2 (hence the prior signed folding and partition bounds); no independent/formal verification. This attacks the remaining coupled gas of PT20.4/FF20.1 by integrating out signs, rather than counting short syndrome components. It controls true normalized **full** traces through most of the soft window. It does NOT control the physical zero-block thermal-minus-Perron continuous residual. The exact block-conditioning loss and a local massless negative control are given below.

## LG21.1: deterministic boundary influence at the actual continuous record

Use the full augmented Wilson fugacity ensemble of PT20.1, n spatial, P temporal, V=n^3 P, sufficiently large periods, probability Haar and uniform face bits. Fix a parameter a with 0<a<1/2. In this note all four cube fugacities satisfy e^(-a beta) <= z_tau <= 1. For simplicity write the product cube penalty as z(db). Fix an entire adjoint record A (measurable SU(2) lifts), and put r_f=Re U_f, J_f=|r_f|, p_f^*=preferred sign bit (the sign making the effective trace positive, with arbitrary ties at null surfaces). The actual conditional sign law has weights

W_A(b)= exp[-beta sum_f (1-(-1)^(b_f) r_f)] z(db).

The reference factor 2^(-6V) cancels in conditional probabilities but will be kept in partition integrals. On the graph whose vertices are faces, adjacent when they share a cube, let D be an absolute maximum degree. Each face touches four cubes. Therefore, for ANY frozen face bits outside f, the conditional odds of nonpreferred to preferred at f are at most

v_f = exp(-2 beta J_f) (min_tau z_tau)^(-4).

In particular the nonpreferred probability is <= d_f:=min(1,v_f), and preferred probability is >= 1/(1+v_f) >= (1/2)e^(-4a beta). These bounds also hold given arbitrary partial assignments, since these conditional probabilities are mixtures of the complete conditional ones. They hold if an entire decoded zero path is conditioned on A, because that selector depends on A alone, not these bits.

Let B_R(f) be the graph ball of radius R about f. Compare any two conditional sign laws on this same ball with identical frozen bits inside it but arbitrary differing exterior boundary bits, and f not frozen. Their marginal probability of preferred at f differs by at most

LG21.1: Delta_f(A)=min(1, sum_{gamma} product_{g in gamma} d_g),

where gamma runs through self-avoiding face paths of R edges (R+1 vertices) beginning at f. This bound does not assume independent sign samples or small v_f on every face.

Proof (finite graph): start with the two boundary assignments. Reveal unfrozen faces adjoining a currently disagreeing frozen boundary face, using a maximal coupling of their two Bernoulli marginal laws conditional on each copy's own revealed bits. Since both nonpreferred probabilities are in [0,d_g], discrepancy at that reveal has conditional probability <= d_g. Reveal a site at most once. When no unrevealed sites neighbor a disagreement, the two remaining conditional Gibbs laws are equal by locality (any remaining boundary bits on sharing cubes agree), so complete identically. Each marginal is correct despite adaptive reveal: for any test of a fully assigned first configuration, its conditional expectation given first-copy revealed bits is a martingale in the joint reveal filtration, since the next revealed site is chosen by the joint past and its sampled marginal uses the correct first-copy conditional law. Every discrepancy in the ball now has a connected causal ancestry to the differing exterior. If f differs, an initial segment of a simple ancestry path has R edges, all inside B_R(f). For each deterministic candidate path S, the probability all its sites differ is <= product_{g in S} d_g: along the adaptive reveals the product over its revealed sites of mismatch-indicator divided by d_g is a nonnegative supermartingale (the site choice is predictable). On the event all mismatch it equals the inverse product. If d_g=0 the same assertion follows directly. Union bound proves LG21.1, including arbitrary frozen interior bits (candidate paths through such agreeing bits only overcount). Mixtures over the original exterior conditional law obey the same bound even when the comparison fixes all exterior bits to preferred values.

## LG21.2: a local approximation of the full *log* sign partition (not a retained interacting gas)

At finite volume choose a complete ordering o of the faces. For each f let q_f be its preferred conditional probability with all earlier bits fixed to preferred under W_A. Let q_{f,R} be the corresponding probability on B_R(f) with all exterior fixed to preferred and earlier sites in the ball fixed preferred. Markov locality makes q_{f,R} a function of the link record and preferred signs in B_{R+1}(f), not of any distant fields (cube weights touching the ball use exterior faces at distance at most R+1). LG21.1 bounds |q_f-q_{f,R}| <= Delta_f. The positivity lower bound gives

|log q_f-log q_{f,R}| <= 2 e^(4a beta) Delta_f.

Exactly, log S_A=log W_A(p^*) - sum_f log q_f, where S_A=sum_b W_A(b) is the unnormalized sign sum. Thus the pointwise local log weight

ell_{R,o}=log W_A(p^*) - sum_f [log q_{f,R}+2 e^(4a beta) Delta_f]

satisfies

LG21.2: 0 <= log S_A - ell_{R,o} <= 4 e^(4a beta) sum_f Delta_f.

The deliberate subtraction gives a one-sided model comparison, not an expectation-only error subsequently exponentiated. Gauge changes of a lift translate all relevant assignments by the same coboundary and preserve each conditional probability and cube syndrome; all local functions are invariant a.e. in the adjoint record. To make a *homogeneous* local action with the same local functions at different periods, average ell_{R,o} over a uniform random complete ordering (equivalently independent continuous priority labels on all faces). This is a deterministic averaging over an auxiliary order, not independent actual configurations, and the distribution of the restricted earlier order on each ball is the same for all larger periods. Take ell_R=E_o ell_{R,o}; LG21.2 survives pointwise. For periods > 2R+O(1) balls have the same geometry, using any conservative bound such as periods >= 8R+20. Hence exp(ell_R) is a positive finite-range weight with orientation-translation invariant local potentials depending only on beta,z,R, the actual adjoint fields, and their neighboring preferred signs; no unintegrated bit variables. No assertion of reflection positivity or a positive transfer for these log-local approximants is made. The original transfer is still the PSD operator of PT20.1.

## LG21.3: actual annealed normalization at exponential box scales

Set r0=(1+4a)/3 in (2a,1). If J_f>=r0 then d_f<=b_beta:=exp[-(2r0-4a)beta]. For any deterministic distinct set H of faces with J_f<r0, h_f^b >=1-r0 for EVERY sign. By PT20.2 of the actual augmented law Q_z,

Q_z(J_f<r0 for all f in H) <= (C beta^(9/2) exp[-(beta-1)(1-r0)])^|H| = d_beta^|H|.

For any distinct set S (not independent fields), expand product d_f <= product(b_beta+1_{J_f<r0}) and use the simultaneous mark bound above. This gives

E_{Q_z} product_{f in S} d_f <= (b_beta+d_beta)^|S|.

Define c_a=(2-4a)/3>0 and kappa_beta=C_D beta^(9/2)e^(-c_a beta). Counting at most D^R paths per face in LG21.1 gives E Delta_f <= kappa_beta^(R+1), enlarging C_D. All constants uniform in periods and in the specified positive soft window, for fixed a and sufficiently large beta. Define

Ztilde_R(P)=2^(-6V) integral exp(ell_R(A)) dU.

Here the true marginal of A has weight S_A(A); no free replication of the adjoint fields. From LG21.2 and 1-exp(-x)<=x,

LG21.3: 0 <= 1-Ztilde_R(P)/Z_z(P) <= delta_P := 24 V e^(4a beta) kappa_beta^(R+1).

Thus the bit partition is replaced by a local LOG action, integrating the short sign clusters, rather than a local gas whose logarithm could still involve arbitrarily long interactions. Rare bad geometry is paid under the actual annealed normalized law; this does not assert a uniform pointwise sign cluster expansion on atypical continuous backgrounds. One-sided correction to the log action is essential here. An averaged small log error with the opposite sign would not give the relative partition bound.

For true normalized heats M_z(u)=Z_z(u)/lambda_z^u, use the exact PT20.3 upper log M_z(P)<=B_beta. As in PT20.4, at common spatial volume and 8R+20<=u<=P,

LG21.4: |log M_z(u) - [log Ztilde_R(u) - (u/P) log Ztilde_R(P)]|
 <= u B_beta/P + 48 N u e^(4a beta) kappa_beta^(R+1) + 48 N u e^(4a beta) kappa_beta^(R+1),

when delta_P<=1/2 (and therefore delta_u<=1/2). The two error terms are respectively paid at u and the common long top probe P. This uses ONLY the true Perron norm and true positive transfer; it does not normalize by a fictional positive operator for ell_R. For n<=exp(c beta+o(beta)), u<=exp(d beta+o(beta)), c,d finite positive, u,n->infinity, take P=ceil(beta u (N+log beta+1)), then choose a fixed integer R with c_a (R+1)>6c+d+4a. Both errors vanish uniformly in the soft window. This covers the very large hypothetical exponential box sizes without assuming matching. In particular z=1 is included (then actual independent conditional bits would already yield a single-face log correction); z=0 is NOT included, and the lower window cutoff e^(-a beta) does not succeed in approximating the all-closed endpoint by the previous extensive bound on those scales.

## LG21.4b: the individual magnetic-zero block conditioning cost

Each decoded path event E={g(A_t)=0 for all t} depends only on A. Insert its indicator in both integrals defining Z_z(P), Ztilde_R(P). Pointwise LG21.2 is unchanged, and the absolute error relative to the full trace remains <=delta_P. But the error relative to the block trace is only delta_P/p_{0,P}, p_{0,P}=Q_z(E), exactly

LG21.5: 0<=1-Ztilde_R^0(P)/Z_z^0(P)<=min(1,delta_P/p_{0,P}).

If one can prove p_{0,u},p_{0,P}>=exp(-b beta+o(beta)) with b bounded on the common probe sequence, enlarging R by b/c_a suffices. For the block's own normalization an upper bound on its log heat is additionally needed (PT20.3's full heat bound is not automatically a bound on a tiny-top block). Neither of these block hypotheses is claimed. In particular FF20.1 controls mismatch of adjacent labels, not p_{0,P}. There may be a block whose relative Perron top is far below the largest one. The elementary lower bound from retaining the entire closed-neutral class C0 (not a single raw b=0 reference word) uses D19.4 and FW20.2, and incurs exp(-log64-C V t^4) times the Wilson decoded retention 1-O(P d_P) at the common exponential periods. Monotonicity in fugacities and Z_z<=Z_1 give the same lower bound in the interpolation. This cannot be paid by the fixed R tail. This precisely identifies the remaining normalization obstacle. The local approximation makes no inference from a vanishing conditional sign influence to vanishing continuous temporal correlation. It leaves a local gauge-invariant continuous action with nonlinear field-dependent coefficients.

## LG21.5b: genuinely local coefficient control on small-curvature patches

For f and a fixed order, let v_{f,R}(A)=-log q_{f,R}. It lies in [0,log(1+z_min^(-4)e^(-2 beta J_f))]. On a patch B_{R+1}(f) on which J_g>=r_*>sqrt(3)/2, all preferred cube syndromes touching B_R(f) vanish: the six-face energy at a bad cube is at least alpha=6-3sqrt(3), whereas all six preferred face costs sum to <=6(1-r_*)<alpha. Write b=p^*+s in the local conditional laws. Their cube penalties then depend on ds and exterior zero bits, independently of the preferred pattern. Thus in this patch v_{f,R} is a well-defined function of the magnitudes J_g only (orientation fugacities and earlier subset fixed). For any unfrozen magnitude, differentiating the finite positive local partition ratios gives
|partial_{J_g} v_{f,R}| <= 2 beta z_min^(-4)e^(-2 beta r_*).
Indeed the difference of two probabilities of a nonpreferred bit (conditioned versus unconditioned central preferred bit) lies in [-z_min^(-4)e^(-2 beta r_*),+z_min^(-4)e^(-2 beta r_*)]; if g is fixed in both, derivative cancels. The interpolation of the magnitudes to 1 here is an interpolation in these **local scalar weights**, not necessarily a realizable link field. Consequently

LG21.6: |v_{f,R}(A)-v_{f,R}(flat)| <= 2 beta exp[-(2r_*-4a)beta] sum_{g in B_{R+1}(f)} (1-J_g),

for a<r_*/2. Order averaging preserves the estimate. The envelope term in LG21.2 is also bounded on good paths; (LG21.6) describes the actual local conditional log correction, not every rare-geometry remainder. This gives an exponentially small curvature-dependent local perturbation after subtracting its flat constant on good patches; in contrast to a constant scalar pressure subtraction it identifies a field-dependent coefficient. It does not establish uniform asymptotic marginality in physical units: the summed action is extensive, bad-curvature patches remain, and engineering-normalized correlations or RG stability are not controlled. An illicit substitution of flat magnitudes everywhere would miss those costs.

## LG21.7: exact local massless control and open step

Even an integrated log action that is exactly local and has an exponentially small coefficient need not have a small true-top-normalized heat difference. Take a real Gaussian spatial field on a periodic n^3 box, Euclidean action S=(1/2) sum_{x,t} [(phi_{x,t+1}-phi_{x,t})^2 + sum_i(phi_{x+e_i,t}-phi_{x,t})^2 + m^2 phi_{x,t}^2]. This is a nearest-neighbor action with a genuine symmetric positive compact transfer at m>0 (Fourier Gaussian crossing and confining quadratic half weights). Using crossing normalization (2 pi)^(-N/2), spatial Fourier orthogonal coordinates have a_k=m^2+4 sum_i sin^2(pi k_i/n). The single-mode P-period determinant is e^(P E_k)(1-e^(-P E_k))^2 where cosh E_k=1+a_k/2, by factoring a_k+2-2 cos theta=e^E(1-e^-E e^i theta)(1-e^-E e^-i theta) over Pth roots. Hence true normalized heat is product_k (1-e^(-u E_k))^(-1) (with actual top product_k exp(-E_k/2)). Start m=1/n, n growing and u/n->eta>0; the zero-momentum mode alone gives liminf M>=1/(1-e^-eta)>1. Add strictly local on-site perturbation (q/2) phi^2, q=e^(-gamma beta), gamma>0, and n=exp(c beta+o(beta)), c>gamma/2. Then u E_min grows exponentially in beta: log M_perturbed<=2N e^(-u E_min)->0. The tiny local coefficient changes the true normalized heat by order one. This is NOT the Wilson gauge model (in particular the Gaussian mass term is not a gauge-invariant local Yang–Mills mass); it falsifies an abstract inference from log locality and small coefficients to normalized stability, and specifies the needed gauge-dynamical/engineering control. A trivial sign sector can be tensored with this field without altering the conditional sign estimates.

Sources: reused the pinned separate primary-reading records [reading-openai](reading-openai.md), [reading-alpoge](reading-alpoge.md), and flux20.md source section (Euclidean common-index/cut; arithmetic local-to-global losses and exact code comparison; adelic simultaneous and December Dedekind masking/replication; separately Alpoge November remark items 8–10,12,14–16, and December mirror modules M40988,M29208,M71675,M56340,M62381,M98999,M13249,M87040,M80051). No new primary retrieval by this worker; prior mirror/archive and unverified arithmetic hypotheses unchanged. The concrete local comparison here is a compatible same-field conditional chain with paid errors, and true common-period cost at u,P; independent full-field replicates add log partition and failure costs. Nothing in the number-theoretic work proves the needed gauge dynamics. Diagnostic tests the actual finite sign Gibbs boundary probabilities, chain-rule log envelope and small Gaussian normalized heat control; not proof verification.

Next: obtain a relative estimate under the individual decoded-zero block (or an alternate method avoiding its denominator), and exploit gauge-invariant curvature-dependent perturbations to bound the thermal-minus-Perron residual of the **integrated continuous local action**. The hard all-closed z=0 endpoint remains outside the new soft window. No matched continuum, unique physical vacuum, positive physical gap or general compact-group solution.
