# R22: conditional Fisher and overlapping-row Dirichlet comparison on the actual Wilson slice

OpenAI Codex, R22 alternative worker, 16 December 2026 UTC. Working derivation: true isotropic Wilson SU(2), not a proof of the continuum gap. This is a new conditional comparison at the natural collective angular scale, rather than the whole-slice exterior resampling of [F18](flow18.md), the analytic degree cutoff of [H19](heat19.md), or the anisotropic independent-bridge expansion of [CT21](continuous21.md). It uses no susceptibility assumption, sign model, weak-field approximation or spatially independent reference. The remaining equilibrium slow-sector estimate is explicitly open.

## CF22.1: stationary joint law, conditioning, and quadratic entropy

Let the finite periodic spatial lattice have side n>=4 and E=3n^3 links; fix beta>0. Probability Haar on G=SU(2)^E is denoted dx. Use unit-radius quaternion metric, h(g)=1-Re(g). On spatial configurations define H_s(x)=sum spatial plaquette h, M(x)=exp(-beta H_s(x)/2) and
```
T(x,y)=M(x) k(x,y) M(y),  k(x,y)=prod_e exp[-beta h(x_e y_e^{-1})].
```
One-link normalization scalars have no effect. This is the actual temporal-gauge unprojected Wilson transfer at the isotropic coupling. T is continuous, strictly positive-kernel, symmetric, compact and PSD (nonnegative coefficients of the central Wilson character kernel, or quaternion tensor powers). Its simple Perron eigenvalue r has positive smooth real eigenvector phi, normalized integral phi^2=1. T commutes with simultaneous spatial vertex gauge action and flat central signs; uniqueness implies the top is invariant under both. The gauge average in the Wilson transfer acts as the identity on invariant functions, and the neutral restriction is the flat-invariant subspace there. Thus the following Markov ground-state transform is the same true Perron-normalized transfer on these functions, not a guessed pressure:
```
pi(x)=phi(x)^2,
q(x,y)=phi(x) T(x,y) phi(y)/r,
p(x,y)=q(x,y)/pi(x), P f(x)=int p(x,y) f(y) dy.
```
q is a probability density; P is self-adjoint and PSD on L2(pi). The restriction has genuine vacuum 1. Nothing below requires an estimate on r.

Choose any set S of spatial links in slice zero, fix all other links of that **slice** to z=x_{S^c}, and let q_z(x_S,y), pi_z(x_S) be the conditional laws. All densities are smooth and strictly positive at fixed n,beta. For each e in S choose a deterministic imaginary quaternion X_e, with no restriction on its direction or magnitude. Put A_t x=(exp(t X_e) x_e)_e on S, identity elsewhere, and L_X^2=sum_S |X_e|^2. For densities, the shifted density is q_z(A_t x_S,y); it has total mass one by Haar invariance. Then, for every real t and every fixed z,
```
D(q_z(x_S,y) || q_z(A_t x_S,y)) <= 9 beta t^2 L_X^2.      (CF22.1)
```
Here D is relative entropy in natural logs. The constant is independent of the spatial volume, S, z and beta. The same estimate holds for pi_z by marginalization; both share the actual conditional denominator.

Proof at finite time circumference J>=4 first. The unconstrained temporal-gauge periodic link law has density proportional to exp(-beta H_J), where H_J sums every spatial plaquette at every time and every crossing h(x_{i,e}x_{i+1,e}^{-1}); this is exactly the trace of T^J with no time-dependent gauge projection. H_J'' along A_t acting on **one** time slice is pointwise bounded in absolute value by 18 L_X^2. In detail, a product of four quaternion factors has differentiated face trace bounded by (sum of the |X_e| around its varying links)^2: each first derivative contributes one unitary factor times X_e and each second derivative contributes its square, also for inverse links (factor placement reverses). This bounds a spatial face by 4 times the sum of squares on that face, and each link belongs to four spatial faces. Each link appears in two crossing factors, each with only one varying entry, hence the bound 16+2=18. This calculation holds at all t. Fixing the complement z preserves product Haar on the other variables; shifting only S leaves the conditional normalizer unchanged. In that conditional full-path law E(D_X H_J)=0 by differentiating its identically normalized translate at t=0. Taylor with bounded second derivative therefore bounds relative entropy to the translated density by beta*(18/2)t^2 L_X^2. Projection to (x_S,y=x_1) commutes with the same shift. Marginalization lowers relative entropy (conditional entropy chain rule).

At each fixed n,beta,J tends to infinity first. Its two-slice density is T(x,y)T^{J-1}(y,x)/Tr(T^J). Compact positivity gives T^{J-1}/r^{J-1} converging to phi(phi,.) in operator norm; uniform kernel convergence follows by smoothing each end by T and the bounded L2 row norms of the continuous kernel. Tr(T^J)/r^J tends to one since T is Hilbert--Schmidt and all other normalized eigenvalues are bounded below one. Thus q_J converges uniformly to q, with strictly positive continuous limiting density on compact G^2. Dividing by the slice exterior's positive marginal yields uniform conditional convergence (constants here may depend on the fixed n,beta). Relative entropies converge since these limiting densities have positive minima, proving (CF22.1) for each z. Only the **Perron limit at fixed cutoff** is used; no uniform rate in the joint n,beta limit is claimed. This argument uses the unprojected local path law to bound an operator whose restriction on neutral gauge-invariant functions is the physical one; it does not claim equality of all non-invariant finite-period cylinder laws with the projected Wilson path law.

## CF22.2: actual conditional Fisher matrix and eigenfunction derivatives

Write D_X for the left directional derivative on S. Divide (CF22.1) by t^2/2 and take t to zero at fixed cutoff. The density is smooth positive, so its second entropy derivative at zero equals the score second moment (differentiate under the compact integral, with zero first derivative). Entropy chain rule or direct orthogonality of the two logarithmic scores gives
```
E_pi_z (D_X log pi_z)^2
 + E_pi_z E_{p(x,.)} (D_X log p(x,.))^2 <= 18 beta L_X^2. (CF22.2)
```
The conditional p has derivative w.r.t. x on S holding the same exterior fixed. Its mean logarithmic score under its own probability row is zero. In particular this is a conditional matrix operator bound in every deterministic direction, uniformly in z; it is not merely a trace bound. Relative entropy chain rule and Pinsker also give
```
E_{pi_z} TV(P_x,P_{A_t x})^2 <= (9/2) beta t^2 L_X^2,
```
where TV is half the L1 distance of the probability rows. No estimate of the **pointwise** covariance of the row score at individual x is inferred.

For f in L2(pi), the finite-cutoff smooth positive kernel makes P f differentiable. Differentiating its normalized row exactly gives D_X P f(x)=E[(f(y)-P f(x)) D_X log p(x,y) | x]. Conditional Cauchy--Schwarz at x and then at z, using (CF22.2), prove
```
E_pi_z |D_X P f| <= sqrt(18 beta) L_X sqrt(E_pi_z Var(f(Y)|X)).
```
One may choose all the X_e measurably depending on z, since they are constant in the active coordinates while differentiating. Applying Cauchy--Schwarz in z gives dimension-free
```
E_pi |D_{X(z)} P f| <= sqrt(18 beta E L_{X(z)}^2) sqrt(||f||_2^2-||P f||_2^2).
```
For any eigenfunction f of P with eigenvalue 0<lambda<=1 and L2(pi) norm one (including neutral gauge-invariant eigenfunctions), this yields
```
E_pi |D_{X(z)}f| <= lambda^{-1} sqrt(18 beta (1-lambda^2) E L_{X(z)}^2).
                                                               (CF22.3)
```
Thus **every** near-vacuum eigenfunction has small mean directional gradient simultaneously in every normalized coherent *prescribed* direction, at price sqrt(beta(1-lambda^2)), rather than a per-link beta times an extensive norm. Directions may respond to the exterior of any active set, but not to the remaining active coordinates. For beta=O(log n), lambda>=exp(-C/n), this price tends to zero. Taking a direction depending adversarially on the active configuration (e.g. its normalized full gradient) would invalidate (CF22.2); it need not have zero Haar divergence or preserve Haar conditioning. Taking a trace in (CF22.2) instead incurs E. The result is an actual quantitative constraint on slow eigenvectors, not a conclusion that their energies are bounded below.

A second consequence is genuine uniform anti-concentration of one stationary link: take S one link and identify x_e with a unit quaternion in R^4. Let m=E_{pi_z} x_e. Then
```
1-|m|^2 >= 9/(9+54 beta).                                   (CF22.4)
```
Indeed the trace of the Fisher matrix in the three orthonormal left-translation directions is at most 54 beta. If m=0 the bound is immediate. Otherwise F=(m/|m|) dot x_e satisfies Delta F=-3F and |grad F|^2=1-F^2 on the unit S^3. Haar integration by parts gives 3|m|=E grad F dot grad log pi_z, and Cauchy--Schwarz and E F^2>=|m|^2 yield 9|m|^2 <= (1-|m|^2)54 beta. Two independently sampled conditional links given the **same** z consequently have expected squared chord distance at least 18/(9+54 beta). This controls the true Perron slice marginal even with arbitrary values of all its other raw links, not a whole-path resampling law. It does not imply a lower bound on the variance of every gauge-invariant mark.

## CF22.3: one common-period overlap creates a constant-loss accepted local kernel

There is an actual spectral comparison, with no per-coordinate volume charge. For the same S, take a measurable law nu_z of product left shifts A on S, symmetric under inversion (e.g. A=exp(X(z)) or its inverse with probability 1/2). Given x, propose x'=Ax; define the acceptance
```
a(x,A)= (1/pi(x)) int min(q(x,y),q(Ax,y)) dy.                  (CF22.5)
```
Rejecting stays at x. This defines a Markov kernel K_acc on the actual stationary slice, reversible in pi: its accepted measure is dx nu_z(dA) dy min(q(x,y),q(Ax,y)), invariant under (x,A)->(Ax,A^{-1}). The auxiliary measure is computable from the actual pair, not from an independent field ensemble or from postulating independent link proposals conditional on the two slices. For every real or complex f in L2(pi),
```
E_acc(f) = <f,(I-K_acc)f>_pi <= 4 <f,(I-P)f>_pi.             (CF22.6)
```
Indeed |f(x)-f(Ax)|^2<=2|f(x)-f(y)|^2+2|f(Ax)-f(y)|^2. Integrate against the accepted measure divided by two. Bound the min separately by each corresponding q; change variables in the second term. Both costs are exactly 2 E_P(f). No upper bound on an operator norm of an unnormalized row is used. Mixtures over fixed S and symmetric shift laws preserve (CF22.6), so the auxiliary spectral gap on all L2(pi) would give a quarter of that gap in the true transfer, including the neutral restriction. For fixed S alone K_acc leaves exterior functions invariant; a gap bound must really control a joint update schedule, or its application on the specified neutral complement.

Conditional average acceptance at fixed z of any one shift A=exp(X) is exactly 1-TV(q_z,q_z(A.,.)) and hence at least
```
1-sqrt(9 beta L_X^2/2).                                     (CF22.7)
```
For L_X<=c/sqrt(beta), c<sqrt(2)/3, this is positive uniformly in beta, n and in the prescribed exterior. Thus one has simultaneous accepted motion at natural collective angular scale with constant Dirichlet loss. An ordinary pi-Metropolis proposal's acceptance integral minus this one equals TV(q_z,q_z(A.,.))-TV(pi_z,pi_z(A.,.)), nonnegative by data-processing and bounded by the same square-root entropy price. That bound is **average**: neither it nor (CF22.7) bounds the fraction of accepted flow across an arbitrary bottleneck set. Multiple coordinated shifts on one field charge sum_e |X_e|^2 in (CF22.1), not the number of raw link coordinates regardless of displacements. For k independent complete stationary field replicas, entropy adds, giving 9 beta sum_{replicas,e}|X_e|^2 before the TV estimate, and each replica uses its own true Perron q. Repeated marks or shifts on one common field are not independent. There is no free multiplicity.

## Controls and the unresolved hard input

A naive use of (CF22.3) with a volume-uniform L1 Poincare in the seminorm sup_{||X||_2<=1} E|D_X f| fails even on the gauge-invariant center-neutral Haar slice (actual beta=0 stationary law). Take d geometrically disjoint plaquettes with disjoint edge supports (d proportional to n^3 along a sequence of large even boxes). Their real traces r_i are independent Haar S^3 coordinate readings, with mean 0, second moment 1/4 and fourth moment 1/8. Put f=d^{-1/2} sum r_i. Then E f^2=1/4, E f^4<=3/16, so by Holder E|f|>=1/(2 sqrt(3)). Derivatives D_X r_i have zero mean by Haar invariance and are independent across plaquettes; each absolute value is at most 2 times the square root of the sum of |X_e|^2 on its four links. Therefore E|D_X f| <= ||D_X f||_2 <= 2/sqrt(d) for every deterministic unit X on the full slice. A directional Poincare constant would have to grow at least sqrt(d)/(4 sqrt(3)). This control concerns the fixed-direction seminorm only, not exterior-dependent directions, and not a slow Haar dynamical eigenmode (beta=0 transfer has no such mode). It exposes a geometric missing estimate in converting (CF22.3) to an all-vector energy gap.

For the **massless Gaussian** oscillator mode on a spatial torus of side n, write omega=2pi/n, rho=exp(-omega), pi=N(0,sigma^2) with sigma^2=(beta omega)^{-1}, P_x=N(rho x,sigma^2(1-rho^2)). Its exact joint Fisher for shifting the first coordinate is I=1/[sigma^2(1-rho^2)]=beta omega/(1-exp(-2omega))=O(beta) as n grows. Its relative entropy shift cost is I t^2/2, exactly the type in (CF22.1); the overlap kernel construction and comparison apply without compactness since this joint Gaussian is positive and shifts preserve Lebesgue measure. Mean acceptance at t=c/sqrt(beta) is close to one as c decreases. Yet the normalized even mark (x^2-sigma^2)/(sqrt(2)sigma^2) has eigenvalue rho^2 and derivative L1 norm 2/(sqrt(pi)sigma)=O(sqrt(beta omega)), consistent with (CF22.3); the even-sector normalized heat has excess at least exp(-2u omega). At u=floor(eta n), this does not tend to zero and violates short-aspect passing for small eta. The physical infinite-box spectral lower edge vanishes if a n tends to infinity. Thus high typical acceptance and a dimension-free local Dirichlet comparison do not by themselves rule out a massless field. An unrelated nonmicroscopic two-phase landscape can likewise have nearly unit local acceptance inside each phase and exponentially small bottleneck flow; the actual accepted kernel has not been shown to have such a landscape or to avoid it.

These formulas do not solve the missing stationary global isoperimetry/dynamics at divergent bare spatial stiffness. They isolate a new quantitative route: establish a volume-independent coercive bound for the accepted joint-row auxiliary kernel on true neutral Wilson slow modes, or use exterior-dependent directions to detect those modes at a scale with controlled cumulative displacement. The directional Haar control and massless oscillator exclude inference from fixed directions and typical acceptance alone. Do not repeat the already refuted constant-loss whole-slice Poincare premise of F18. A physical gap would additionally require nontrivial matched isotropic continuum reconstruction and control of vacuum multiplicity. No result here settles either SU(2) continuum or the general compact-simple-gauge-group problem.

## Reading and diagnostics

Scoped repo search in the saved actual branch notes for conditional Poincare, conductance, isoperimetry, Hessian and Fisher comparison found F18, H19, norm17 and the R21 singleton and anisotropic arguments, but no earlier conditional stationary-row entropy/overlap comparison of this form. No priority assertion. This estimate is derived directly from the local Wilson action and probability normalization; no external conductance theorem is invoked. The source pins read in the saved [OpenAI record](reading-openai.md), separately from [Alpöge](reading-alpoge.md), remain as in R21: Euclidean introduction 12--118; arithmetic rank/minor 432--520, modular shared labels 2013--2064, code 6991--7084; adelic theorem A.1 368--459 and simultaneous comparison 683--780; Dedekind digit 444--512 and activation 5813--5876. The comparison here pays for weighted simultaneous changes via a common probability law and the sum-of-squares action Hessian, not unweighted rank, arithmetic divisibility or global height. Separately the November remark.pdf p.1 and p.4 items 8--10,12,14--16 outline theta-lift multiplicity/common-period averaging; the December source and project-zeros reading includes mirror e4d4ff2... modules M40988/M29208/M71675/M56340/M62381/M98999/M13249/M58923/M87040/M80051 and unresolved metric/norm, multiplicity and displacement hypotheses. Here the common period is the true Wilson pair from one stationary path, the comparison is an accepted overlap (not automorphic lifting), and per-independent-replica entropy costs are paid. A shared microscopic path is not multiple independent periods. This worker reused the saved reading record; no new primary-text retrieval, mirror byte-match, Lean replay or audit of arithmetic claims is asserted.

[Finite diagnostic](alternative22.py) checks actual periodic plaquette incidence and quaternion directional Hessian, exact finite joint-row accepted Dirichlet and reversibility identities and normalization, SU2 one-coordinate anti-concentration Fisher identity, gauge-neutral Haar moment control and massless Gaussian scaling. Finite checks are not verification of the infinite-volume inequalities. Same-lineage exploratory derivation only.
