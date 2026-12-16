# Joint slow-phase partition, whole-period survival, and rare-state preparation (TP25)

16 December 2026 UTC, R25 OpenAI GPT-6.2 tensor lane. Same-lineage working argument, following [TP24](tensor24.md), [IH24](inverse24.md), [TW24](phase24-weighted.md) and [LS24](lift24-seam.md). The advance is one **common exact partition** of the actual Wilson slice whose conditional expectation approximates the **entire** isolated slow band, with a relative probability of ANY exit over a physical interval bounded uniformly even on arbitrarily rare cells. This produces positive killed-sector transfers, and a rare-state preparation scheme by conditioning true Wilson complete periods. It does not prove an upper heat bound, exclude cells under Wilson dynamics, construct a matched continuum, or solve the gap. All estimates below use the true Perron normalization; no arithmetic assertion transfers.

## TP25.1. One common near-identity positive partition

Use exactly TP24.1: at any finite isotropic SU(2) spatial torus n>=4, beta>0, the positive compact true neutral gauge-invariant transfer T has positive simple Perron top r0, unit positive Perron vector psi. Probability Haar dx, pi=psi^2 dx, Markov R(x,dy)=T(x,y)psi(y)dy/(r0 psi(x)), acting on the real neutral invariant L2(pi). Equivalently use the separately gauge/flat-neutral averaged positive kernel on the raw slice: it acts as zero on the orthogonal complement of the invariant space, is PSD, preserves pi and 1. R is self-adjoint and PSD. The trace on the invariant space equals the raw trace of this projected kernel. Multiplication by any invariant indicator commutes with the group averages. This permits all the positive path traces below, with the neutral projection, not an unprojected circle supplied with a new denominator.

Fix integer u>=2. Write M=Tr R^u < infinity. Suppose the spectral subspace S of R^u has dimension r>=1, includes 1, all eigenvalues on S >=1-delta and on S-perp <=gamma, where 0<delta<=1/2 and 0<gamma<1-delta. Let P be its orthogonal projector. These are assumptions on the actual transfer, not deductions of a heat seed. Let real orthonormal eigenvectors f_0=1,f_1,...,f_(r-1), eigenvalues lambda_i of R, and F(x)=(f_0,...,f_(r-1))(x), A(x)=||F(x)||>=1, w(x)=F(x)/A(x). Their squared norm budget is int A^2 dpi=r. For the joint lag-u Dirichlet form E_u(h)=<h,(I-R^u)h>=(1/2) E|h(X_u)-h(X_0)|^2 under the true stationary path, sum_i E_u(f_i)<=r delta.

Choose 0<s<=1 and 0<eps<1/2. Grid log A and the r Cartesian coordinates of w independently into half-open intervals of width s with offsets in [0,s). In each interval let the hat be 1 at distance >=eps s from its endpoints, 0 at endpoints, linear on the two strips. In each joint rectangular bin j define H_j(v)=||v|| times the product of the r+1 hats at (log||v||,v/||v||) within that bin, zero otherwise. Countably many bins; at every v at most one H_j is nonzero. Use v_0=1, so the norm never vanishes. The array H maps this affine hyperplane to ell^2 with Lipschitz constant

    L=1+(r+1)/(eps s).

Indeed the derivative of the norm is bounded by 1, that of log norm by 1/||v||, and that of v/||v|| in operator norm by 1/||v||. Each hat derivative is bounded by 1/(eps s), with other factors <=1. Along a segment in v_0=1, the coordinate changes are continuous piecewise differentiable and H vanishes at each grid boundary. On a compact segment there are finitely many relevant grid levels, and any nonconstant algebraic angular coordinate crosses each level at finitely many times (log norm levels are quadratic equations). A segment lying along a grid boundary has H=0 there. Integrating the one-coordinate derivative bounds over the segment proves the claimed global ell^2 Lipschitz constant.

Averaging offsets gives a common grid with weighted mass of its initial boundary strips

    b_actual=int A(x)^2 1_(bad grid strip)(x) dpi <= b=2(r+1) eps r.

This is an offset existence argument by union bound, not independent Wilson sampling. In particular sum ||H_j(F)||^2>=r-b. Disjoint support of all hats and the true lag form give

    sum E_u(H_j(F)) <= L^2 r delta,
    sum ||(1-P)H_j(F)||^2 <= L^2 r delta/(1-gamma).

For nonzero hats ehat_j=H_j(F)/||H_j(F)|| are orthonormal, sum ||P ehat_j||^2<=r. Sorting m_j=||H_j(F)||^2 as in IH24, the r largest masses sum to >=sum_j m_j ||P ehat_j||^2 >=r-b-L^2 r delta/(1-gamma). Retain their bins (all positive ones if fewer), and denote discarded region D. Since H_j(F)<=A pointwise,

    int_D A^2 dpi <= W = b+L^2 r delta/(1-gamma).             (TP25.1)

Assume W<1; then pi(D)<=W<1 and at least one bin remains. Choose a representative v_j from an actual F value in each retained bin (on any positive-measure subset, using measurable versions). Its norm A_j satisfies e^(-s) A(x)<=A_j<=e^s A(x) on that bin, and both angular vectors differ by at most sqrt(r)s. Thus

    ||F(x)-v_j|| <= c_s A(x),   c_s=e^s-1+e^s sqrt(r)s.

Choose j* with smallest representative norm; A_(j*)^2<=e^(2s)r/(1-W) from the retained weighted average. Assign D to j* and keep other bins unchanged, yielding a partition with at most r genuine invariant cells C_j of positive pi mass. The step vector Fstep equals v_j on C_j, including j*. Its total squared error is at most

    E = r c_s^2 + 2W(1+e^(2s)r/(1-W)).                     (TP25.2)

Reason: good-bin error <=r c_s^2; on D use ||F-v_(j*)||^2<=2A^2+2A_(j*)^2 and pi(D)<=W. Let Q be the conditional expectation on this exact partition in L2(pi). Since all coordinates of Fstep are in ran Q, sum_i ||(I-Q)f_i||^2<=E. In particular ||(I-Q)P||^2<=E. If E<1, rank Q>=r, because otherwise some unit vector in S lies in ker Q; construction gives rank Q<=r. The partition has exactly r cells. For equal finite ranks the principal-angle identity gives

    ||P-Q||^2=||(I-Q)P||^2=||(I-P)Q||^2<=E.                (TP25.3)

This identity follows from the singular values of the matrix of scalar products of two orthonormal bases and the two-dimensional principal-angle subspaces (also if any angle is pi/2). TP25.3 controls the whole band simultaneously, not an independently fitted shell for each f. No moment beyond L2 occurs. In particular normalized indicators e_j=1_(C_j)/sqrt(pi_j), pi_j=pi(C_j)>0, are a common orthonormal basis of the approximating rank-r positive subspace. Each ||P e_j||>=sqrt(1-E); also by Cauchy--Schwarz and TP25.2,

    || sqrt(pi_j)v_j - ( <f_i,e_j> )_i || <= sqrt(E).

For E<=1/16 this gives sqrt(pi_j) A_j >=sqrt(1-E)-sqrt(E)>=1/2, even if pi_j is arbitrarily small. This relative amplitude bound is load-bearing below.

## TP25.2. Relative ANY-exit probability during the whole true stationary interval

Given X_0 distributed according to pi, run the actual Markov transfer R for u steps. Each lambda_i^(-t) f_i(X_t), t=0,...,u, is a square-integrable martingale (lambda_i>0). Its squared increment from time zero has expectation lambda_i^(-2u)-1 at t=u. Doob's L2 maximal inequality for the difference martingale, and lambda_i^u>=1-delta, imply

    E max_(0<=t<=u) |f_i(X_t)-f_i(X_0)|^2
      <= 8(lambda_i^(-2u)-1)+2delta^2 <= 66 delta.

Here f_i(X_t)=lambda_i^t times the martingale, and the deterministic multiplier error is <=delta |f_i(X_0)|. The bound lambda_i^(-2u)-1<=8delta holds for delta<=1/2. Summing across i gives E max_t ||F(X_t)-F(X_0)||^2<=66r delta, at the true stationary path normalization. No u-times-union-bound, sampled-label independence, or replacement of the Perron stationary law by a finite period.

Set h=eps s/8. For any path with X_0 in a retained bin outside the bad boundary strips, and max_t ||F(X_t)-F(X_0)||<=h A(X_0), all log-norm coordinates change by <=2h, and angular Euclidean norm changes by <=2h (triangle and reverse triangle for the two norms). Thus the entire trajectory of the grid coordinates stays in the initial bin, and the partition label does not change. On the initial retained bin, A(X_0)^2>=e^(-2s)A_j^2. Divide the weighted bad-strip estimate and the maximal moment estimate by this factor and pi_j; use pi_j A_j^2>=1/4. For the merged cell j*, also charge starting in D with conditional probability pi(D)/pi_j*<=4 A_j*^2 W<=4e^(2s)r W/(1-W). Hence, for every j, uniformly regardless of pi_j,

    Pr(any X_t outside C_j for 0<=t<=u | X_0 in C_j) <= eta,
    eta = 4e^(2s)[ b+66r delta/h^2 + r W/(1-W) ].           (TP25.4)

This is stronger than small lag-u exit probability; it bounds excursions and returns inside the interval as well. Assume eta<1 wherever used. Fix r,gamma and let delta->0; for example s=eps=delta^(1/8), then W,E,eta->0 because L^2 delta=O_r(delta^(1/2)) and delta/h^2=O(delta^(1/2)). In applications select s,eps in the stated ranges (eventually true). TP25.4 explicitly retains the normalized rare-state regime rather than using unweighted stationary concentration.

## TP25.3. Positive killed-sector transfer and the actual complete-period bridge

Let K_j=1_(C_j) R 1_(C_j) on functions supported on C_j, compact PSD. It has a positive simple top theta_j by strict kernel positivity on the positive-measure cell. From the true stationary path and normalized e_j,

    <e_j,K_j^u e_j> = Pr(all X_t in C_j for 0<=t<=u | X_0 in C_j)
                   >=1-eta,
    theta_j >= (1-eta)^(1/u).                            (TP25.5)

The other eigenvalues are bounded too: if z is unit supported on C_j and perpendicular to e_j, then Qz=0. TP25.3 gives ||Pz||^2<=E. Thus

    <z,K_j z>=<z,R z> <= gamma^(1/u)+(1-gamma^(1/u))E.

By min-max all but the top eigenvalue of K_j are <=this bound, whose u-th power is at most exp[-(1-E)(1-gamma)]=:g<1. The last step uses (1-gamma^(1/u))u>=1-gamma by concavity of 1-exp(-x). For small eta with 1-eta>g, the normalized positive Perron vector phi_j of K_j satisfies

    1-|<phi_j,e_j>|^2 <= eta/(1-g).                       (TP25.6)

Indeed decompose e_j along the top and its complement in TP25.5, with top at most 1 and all other u-th powers <=g. All of this uses positivity of the true killed paths, not a signed spectral filter.

For any integer ell>=1, take a genuine neutral Wilson complete period P0=ell u with its own trace normalization Tr R^(ell u); P0>=2. The kernel is the above projected one, whose trace is computed by actual periodic path integration. Since particles/fields on the same period are NOT independent, use the exact insertion identity

    Pr(all slices have label j) = Tr K_j^(ell u) / Tr R^(ell u)
      >= (1-eta)^ell / [r+M gamma^(ell-1)].               (TP25.7)

The numerator equals the positive path integral with indicator at each slice, and min-max gives Tr K_j^u<=M; denominator bound follows from the r slow eigenvalues <=1 and all others lambda^u<=gamma. Distinct events are disjoint, and their union has probability at least r times the displayed lower bound. Each event's probability is also <=1-(r-1)(1-eta)^ell/[r+M gamma^(ell-1)]. In particular for a bounded true M, fixed r,gamma, delta->0 and then ell->infinity, the r stationary metastable cells contribute asymptotically equally to a common long physical period, **even if their stationary pi masses become extremely unequal**.

This also gives a rare-state preparation method beyond TW24: assume access to independent exact samples of the *neutral complete-period Wilson path* and an exact evaluator of the common grid labels (hence of the f_i); reject complete paths unless every slice has label j, then output one prescribed slice. Its conditional law has density relative to pi equal to the spectral mixture of squared eigenfunctions of K_j, normalized by Tr K_j^(ell u). The mixture identity follows by inserting an arbitrary bounded multiplication test in the positive trace. The tail weight is at most

    (Tr K_j^(ell u) - theta_j^(ell u))/Tr K_j^(ell u)
       <= M g^(ell-1)/(1-eta)^ell,

from Tr K_j^u<=M. The top component has TV distance to pi restricted and normalized on C_j at most sqrt(1-|<phi_j,e_j>|^2) (Cauchy--Schwarz on the difference of squared densities). Thus total TV error of this actual conditional-circle output is

    <= sqrt(eta/(1-g)) + M g^(ell-1)/(1-eta)^ell.          (TP25.8)

The expected number of whole-path proposals per accepted output is <=[r+M gamma^(ell-1)]/(1-eta)^ell. Each costs one true complete period of ell u crossings, and evaluating the labels over the period. For m independent outputs use independent complete-path proposals and disjoint rejection runs; the joint TV error relative to m independent ideal conditional slices is at most m times TP25.8, and proposal counts add in expectation. At fixed error and bounded M,r,gamma, take ell large enough and then small enough delta that (1-eta)^ell>=1/2, giving bounded rejection count independent of pi_j. By contrast raw iid pi rejection needs 1/pi_j expected samples. This is conditional on expensive and presently unproved oracles: an exact neutral Wilson period sampler and the spectral label evaluator. It is NOT a polynomial-time simulation of Wilson, NOT the stationary law obtained by guessing a trace denominator, and NOT a way to replace independent periods by multiple slices of one period. If one uses the unprojected Wilson trace instead, the denominator and possible other center sectors must be controlled separately. A full path can be sampled exactly only as an assumption here.

## TP25.4. Physical-scale application and falsification tests

Suppose along a matched fixed physical box family a->0, u=ceil(t/a) for fixed t>0, true M(u)<=B uniform, and a slow physical excitation has -log(lambda)/a->0. Extract a subsequence on which the ordered eigenvalues of R^u above 1/2 have limits (there are <=2B and missing eigenvalues can be padded by zeros). The count r of limits equal to 1 is finite, includes the vacuum, and r>=2 if the excitation exists. On that subsequence choose fixed gamma<1 bounding all eigenvalues after r, and delta->0 covering the first r. TP25.1--8 then give an actual common persistent phase partition. In particular each phase has a path restriction yielding a true Perron top at physical cost at most -log(1-eta)/(u a)->0. Their heat weights under the conditioned common period do not collapse even if the vacuum assigns most phases extremely small probability. This statement reduces the bounded-heat zero-momentum problem to ruling out these genuine positive persistent partitions in the actual isotropic Wilson dynamics; it is strictly stronger than separate one-vector amplitude-shell approximations. A bounded heat at fixed matched box is still not established, and closing gap only on expanding physical boxes does not imply the premise.

Concrete countercontrol: on two phase states with pi=(rho,1-rho), 0<rho<1, R=lambda I+(1-lambda)Pi_pi, lambda=exp(-a^2), u=ceil(t/a). Kernel strictly positive, PSD, simple vacuum; M(u)=1+lambda^u<=2, r=2, delta=1-lambda^u->0, any fixed gamma>0 bounds nonexistent complementary spectrum. Singleton phase j survives all u steps with probability [lambda+(1-lambda)pi_j]^u>=lambda^u, and actual trace probability of staying in a rare cell for ell u steps equals [lambda+(1-lambda)rho]^(ell u)/(1+lambda^(ell u))->1/2 for fixed ell, even with rho=exp(-1/a^2). Thus TP25.7/8 solve the abstract rare-slice preparation overhead without eliminating zero gap. Adding a rank-one independently refreshed spatial label with cyclic translations gives the translation-trivial control of TP24.4; no high-order character is needed. These are NOT local Wilson kernels.

A regulated zero-momentum oscillator with physical frequency ->0 has true M(u)>=1/(1-exp(-u omega))->infinity, hence fails the bounded-heat premise. A massless free field on expanding spatial boxes likewise has low modes with diverging oscillator occupation heat; finite physical box nonzero momentum does not have vanishing physical frequency. So TP25 does not falsely exclude these massless controls. Honest next step: attack a local/collective Wilson estimate that makes any such persistent r>=2 cell partition impossible (or construct a matched continuum and bound spectral edge by another route). On physical fixed-box Wilson path samples, the all-slice cell event has asymptotically nonvanishing thermal probability within the hypothesized contradiction regime, so estimates depending only on small stationary pi(cell) are now avoidable; use actual positive killed-sector spectra or long-period conditional local comparisons. No cutoff-uniform heat or exclusion of collective phase bottlenecks, no continuum matching/unique physical vacuum/gap, and no general compact simple-group result.

## Source scope and reproducible checks

Fresh primary reading via original OpenAI/math commit d8a83e95f2784780115951f4e26343f0de305676: Euclidean intro.tex 55--118 (common label costs mean width, appending a copy on segment no extra charge, cut rank averaging fails general sum axiom); Arithmetic main.tex 6991--7084 (abelian code Gaussian cut formula, affine cosets, copy along segment); Adelic main.tex 368--459 (Theorem A.1 local normalized comparison and sum of nonnegative expected losses bounded by height); Simultaneous main.tex 683--864 (one compatible geometric functional and all-scale local laws by restrictions, compactness and rescaling; joint midpoint comparison induction rather than independent motions); Dedekind application main.tex 5813--5876 (mask activation has binomial occurrence price; subtract dummy pressures, one common ultrafilter before differentiation). Exact direct source links and other earlier sections in [reading-openai](reading-openai.md). The adaptation is a common label and rank budget paid once on a single normalized transfer, with an actual positive trace to prepare all surviving states. No number-field height, arithmetic divisibility, adelic product formula or zeta result is claimed for Wilson.

The distinct Alpöge November original remark.pdf and December Alpöge--Anonymous--Claude release readings are retained in [reading-alpoge](reading-alpoge.md), [ALP23](alpoge23.md) and R24-REPLAY, with the December unofficial mirror e4d4ff2f8631c051f6ddfc27bb8e47996bd4ff92 not byte-verified or Lean replayed. See parallel R25 Alpöge lane for fresh original/module retrieval. Here common-period multiplicity is applied only by the explicit positive trace identities, not any theta-lift theorem.

[targeted finite diagnostic](tensor25.py) tests the joint partition, whole-lag path bounds and true killed-sector trace predictions against strictly positive reversible PSD finite chains, including a rare cell and massless oscillator heat. Finite diagnostics and any same-lineage review are not independent or formal verification.
