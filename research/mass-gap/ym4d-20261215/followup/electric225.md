# EM225. Scalar multiplicity transport via an electric commutator

27 December 2026. Same-family working proof for the isotropic Wilson SU(2) transfer, without independent or formal verification. This tests whether removing almost stationary states makes the [SR225 (13)](scalar-rank225.md) bound easier at polynomial precision. See the [finite algebra check](electric225.py).

Fix beta>0 and integer inverse spacing m>=1. On sufficiently large periodic cubes of volume V in lattice units, let T be the actual Perron-normalized one-step transfer and P the gauge-invariant zero-momentum cubic scalar projector with or without trivial center. We argue that some $0<e=e(\beta)<1/2$ independent of side satisfies

$$
\operatorname{rank} P 1_{[1/2,1]}(T)
\le C_\beta V\,\operatorname{rank} P 1_{[e/2,1/2)}(T).
$$

Consequently the filtered and full physical heat bounds with arbitrary cutoff-dependent polynomial degree stand or fall together at the same logarithmic period. This leaves [SR225 (12)](scalar-rank225.md) with a prescribed degree on a specified band as a distinct target.

## Local algebra

On the full row L² of probability Haar use T=D C D /rho, D=exp[-beta/2 sum_spatial (1-Tr U_p/2)], C the product convolution with exp[beta(x dot y-1)], rho the actual Perron eigenvalue. The positivity-improving full kernel has invariant Perron vector by uniqueness. Thus rho is the physical divisor and restriction to the gauge invariant space is the required transfer. Work first on smooth vectors. Every operator below preserves smoothness and all spatial scalars after summing. Use real vectors, or real parts. Constants may depend arbitrarily on beta.

Here are local estimates justifying the unbounded operators. For fixed bounded link set I write D_I for all incident plaquette half factors, D_o=D/D_I. Then

    T = D_I [ C_I tensor (D_o C_out D_o)/rho ] D_I .

The bracket has norm bounded by ||D_I^-1||². In particular T maps the unit ball to uniformly entire vectors in the I variables, meaning uniformly bounded L²(outside) norms for analytic continuation to any fixed compact complex coordinate set. Directly apply C_I with the bounded outside operator, then multiply by D_I. Fourier projections onto link degrees n_i on I have norms <= exp[-d log(d+1)+O_I(d+1)] for d=max n_i. Indeed expand the incident exponential and the convolution kernel together in their Taylor order. Each single link degree is at most that order and all absolute sup coefficient bounds before integration cost at most H_I^k/k!. The outside operator is applied before these expansions. The same estimate holds after fixed extra incident multipliers D_J^{±1}, and for any subset of the incident exponents. Polynomially weighted square sums are consequently uniform.

On one link with harmonic degree n (dimension (n+1)^2), C has eigenvalue c_n=e^-beta (2/beta) I_{n+1}(beta), by integrating sin((n+1)theta) sin(theta) exp(beta cos theta) and dividing by n+1. Expanding the exponential in e^{±i theta} gives c_n between fixed positive multiples of (beta/2)^n/(n+1)!. Products with a degree N matrix coefficient have output degrees between |N-n| and N+n by SU(2) tensor products. Equivalently the upper bound follows by polynomial degree and the lower by applying the upper bound to the other two entries in a triple integral.

For each unoriented elementary spatial plaquette p take the real multiplier f_p=cos(N theta_p), theta_p the conjugacy angle, N large fixed. This is (chi_N-chi_{N-2})/2. In each individual participating link its degrees are N,N-2. Define

    B_p = D_p^-1 C_p^-1 f_p C_p D_p,     F=sum f_p,   B=sum B_p,

where I=p denotes its four links. Then T B=F T, B* T=T F. Both B_p and its formal adjoint have only fixed polynomial derivative loss for fixed N, since the ratios of shifted c_n have polynomial growth. Densely defined identities suffice on smooth vectors. The summed operators preserve the indicated sectors by covariance, including center flips. Write v=T u for a unit u with ||v||>=1/2.

## Local large commutator

Put L=N log N. Uniformly in this u and p,

    exp(4L-O(N)) <= ||B_p v|| <= exp(4L+O(N)),   ||B_p* v||<=1.

For the last use B_p* T=T f_p. For the lower, h=C_p D_p v has norm bounded below since ||T v||>=||T u||² and the outside factor above has bounded norm. Truncate h to input degrees <=k fixed, keeping a uniformly small L² error. For the truncation h_k, ||f_p h_k||²=||h_k||²/2 since cos(2N theta_p) pairs to zero by degree in any one link. Its support has all four degrees >=N-2-k. Thus f_p h has uniformly positive norm there. Apply C_p^-1 and the boundedly invertible D_p^-1.

For the upper, on an input block with maximum degree d on a fixed neighborhood (any fixed enlargement is allowed), C_p^-1 f_p C_p has norm <= exp(4L+O(N+d+1)). Indeed the ratio on each edge is at most C_beta^{N+1}(n+N+1)!/(n+1)! <= C_beta'^{N+1} N! 2^{n+N+1}. Sum with the factorial tail for D_p v. Restricting the output **before** D_p^-1 to degree <N/2 on one p edge improves 4L to 3.5L, by bounding that inverse by exp(L/2+O(N)) and its input convolution by one.

For distinct nearby p,q select an edge i of p absent from q. In

    <B_p v,B_q v> = <C_p^-1 f_p C_p D_p v, D_p^-1 B_q v>

split at degree N/2 in i. The low part costs exp(7.5L+O(N)). The second vector has high part <=exp((4-1/4)L+O(N)). Indeed before multiplying by D_p^-1 D_q^-1 the output degree i is unchanged from D_q v, and input blocks d>=N/4 cost this by the preceding ratio and factorial tail on the union. Otherwise the multiplier needs Taylor order at least N/4 to make that degree. Hence all such off-diagonal products are <=exp(7.75L+O(N)).

Set S=B+B*-2F formally symmetric and J0=B-B* skew. Disjoint local terms commute, and each term meets boundedly many others. Expand

    Re <S v,J0 v> = (1/2)<v,[S,J0]v> >= c_N V .

Indeed this is ||Bv||²-||B*v||²-2 Re<Fv,(B-B*)v>. In both differences all disjoint pairs cancel after summation by adjunction. The 3V diagonal contributions of ||B_p v||² dominate the O(V) remaining costs above for sufficiently large fixed N. No volume times a nonlocal truncation error is allowed.

## Retaining finite energies

Replace J0 by a skew local sum J of polynomial-coefficient differential operators so that the preceding lower still holds with c_N/2. This replacement is only in the local commutator. For each p approximate B_p and B_p* simultaneously on T's unit-ball image to arbitrarily small norm error by an operator and its adjoint. Truncate C_p^-1 f_p C_p in both indices first, using the finite derivative loss and uniform smoothness of D_p^{±1}v. Each finite harmonic kernel is an integral of right translations against polynomial coefficients in the current links and translation parameters, by writing y=xg. For each g choose bounded measurable logarithms. Approximate translations by Taylor polynomials in the joint right-translation generator. The error tends uniformly to zero on the stated input vectors by Cauchy on |z|=2 for x exp(z log g), including after multiplication by the fixed kernel coefficients in the reversed adjoint order. The outside variables only enter through local D_p factors. Approximate D_p^{±1} by polynomial multipliers to the finite differentiability order required after Taylor truncation, or conjugate the polynomial differential operator by D_p exactly since logarithmic derivatives are polynomial. Subtract the adjoint and average over gauges and spatial symmetries, and center if needed. All errors stay uniform by covariance and the support neighborhood remains bounded. Thus errors in the commutator are O_N(error V), by pairing only intersecting terms in the two possible orders. Fix this J.

Now K=T J T^-1 denotes the local sum D C (D J D^-1) C^-1 D^-1 with the middle conjugation restricted to the finite supports. Polynomial coefficients and derivatives shift harmonic indices only finitely and incur only polynomial loss, as do their adjoints. In particular K T=T J and T K*=-J T. All local terms applied to T have bounded norms. Locality gives

    | ||K* v||² - ||K v||² | + | ||B v||² - ||B* v||² | <= C V

for v in T's unit ball image, again by commutators.

## Summing before Cauchy

Work in the projected scalar space. Take E=1_[1/2,1](T), d=rank E. This is a finite-dimensional smooth subspace. In each commutator take the trace on E. The terms with both vectors in E cancel by cyclicity in finite dimension, with no small-error term. Each unit eigenvector u in E with eigenvalue lambda is 1/lambda times v=T u used above. Thus the positive local lower persists and the two absolute local upper bounds hold with changed constants. For a target eigenvector with eigenvalue t<1/2, put y=t/lambda<1. The following are exact component identities, with subscripts denoting the component at this target,

    (B* u)_t=y²(B u)_t,    (F u)_t=y(B u)_t,
    (J u)_t=-y(K* u)_t,    (K u)_t=-y²(K* u)_t .

Write b=(B u)_t and k=(K* u)_t. Hence, summing over source and target **with multiplicities**,

    sum (1-y^4)(|b|²+|k|²) <= C V d,
    |sum y(1-y)² Re(conj(b) k)| >= c V d.

Indeed these are respectively the trace of the two norm differences, and the absolute trace of half [S,J]. For y outside [e,1-e] the ratio y(1-y)²/(1-y^4) tends uniformly to zero as e decreases. Choose e small by the first estimate. On the remaining entries Cauchy now gives sum |b|² >= c' V d. Such targets have t in [e/2,1/2). For each such target w, summing all its b squares costs at most ||B* w||² <= C_e V² by B* T=T F. Therefore

    rank P 1_[1/2,1](T) <= C_beta V rank P 1_[e/2,1/2)(T).       (b)

In particular write X=T^m, W=V/m³, j=ceil(A log W)≥1, q=(e/2)^m (1-2^-m) and H=Tr P[X(1-X)]^j. For precisely the same Wilson scalar trace, normalization and side,

    H <= Tr P X^j <= [ C_beta V q^-j + (1-2^-m)^-j ] H.          (c)

The first term covers all t>=1/2 by (b), the second term t<1/2 by pointwise comparison. The cost is O_{beta,m,A}(W^{1+A log(1/q)}) for large W. Thus, subject to scrutiny of the proof, the SR225 (13) polynomial test and the ordinary projected heat polynomial test are equivalent at the **same A**, even for the same subsequence. In fact there is also a direct comparison with the entire physical heat. All constants are at fixed cutoff, which is enough because the polynomial degree can depend arbitrarily on m. Hidden collapsing spectral lists alone, including the SR225 comparison spectrum, need not obey (b). A true Wilson bound on either trace remains open. No assertion on vacuum simplicity, construction or spectral matching. We conclude that the binomial filter does not gain polynomial feasibility by discarding an enormous near-Perron cluster. Exploit ordinary positive twisted traces if easier, or reverse this conclusion if the local analytic approximation or off-diagonal estimates fail.

## Full physical heat

Write U_g for spatial symmetry on gauge-invariant functions. Each Tr_phys U_g T^n is nonnegative. Indeed it equals the trace on the full link space with the additional vertex-gauge average, and for each gauge transformation the trace is the integral of the continuous positive n-step kernel on a transformed diagonal. For n≥2 this follows immediately by factoring into two Hilbert-Schmidt kernels. For n=1 one can use the uniformly convergent expansion of product C in harmonics with positive summable coefficients and bounded D. All transformations, including inversions of group elements and center flips, preserve Haar and act by pullbacks with no signs. Average the finite spatial group with translations of size V, signed permutations of size 48 and optionally the eight center flips. Center seams can be chosen in any fixed location since alternative parallel seams differ by vertex gauges on the physical space. The identity term alone gives

    Tr P T^n <= Tr_phys T^n <= 384 V Tr P T^n.

Thus the ordinary **full physical** Perron-normalized heat at n=mj also has the same polynomial feasibility. This second argument uses no sector ordering for excited states. The vacuum is included throughout. The normalizing denominator is rho^(mj), with rho the same scalar Perron eigenvalue, so the trace equals the ordinary Wilson time-circle partition divided by this denominator. The signed binomial expansion at unequal periods may still be computationally useful, but the allowed arbitrary polynomial degree erases its apparent gain for the actual Wilson transfer, assuming the above working proof.

## Reading record

Consulted the current sections of .claude/science/physics-loops/ym4d-gap-20261215/{GOAL.md,parts/gap.md}, research/mass-gap/ym4d-20261215/README.md and read followup/scalar-rank225.md, entropy225.md and the opening local proof of neutral218.md at jonathonreilly/qubit-lattice-axiom-framework c8001bbde149184c5a6fbc36536fc0576aff7721. Main docs/ai_methodology/RULES.md blob 099130f5bb19212465cacf858fe316de81d4242d. NZ218 §2 supplied the one-bond conjugation and commutator method. Separate main code queries and open PR queries for “filtered trace”, “collapsing levels”, “spectral multiplicity”, “Perron” plus “scalar” yielded no matching code paths or usable open PR result in the returned material. Literature searches on lattice transfer positivity and local commutator variational bounds. Read Hal Tasaki, Long-range order, “tower” of states, and symmetry breaking in lattice quantum systems, https://arxiv.org/pdf/1807.05847 §4.4 (4.46)–(4.48), including the use of the two orders for non-self-adjoint insertions, credit there to Hosho Katsura. In our application twice the real part of <S v,J v> equals <v,[S,J]v> when S*=S and J*=-J, and disjoint terms commute. No long-range order theorem or spin assumption is imported. Martin Lüscher's Wilson transfer construction was screened, see https://bib-pubdb1.desy.de/record/396349 and https://luscher.web.cern.ch/luscher/lectures/LesHouches88.pdf §2. The actual normalization is fixed as in NZ218/SR225. Nothing here is an independent check or priority claim.

## Controls

For a massive Bose comparison with single-particle energies >=mu>0 and V momenta, the unprojected heat has log <= V exp(-j mu)/(1-exp(-j mu)), bounded at fixed m for A mu>=1. For the massless SR225 comparison the positive scalar windows already force filtered failure. A direct sum of a vacuum and D=ceil(exp((log W)^(3/2))) scalar levels at physical energy W^-2 passes the filter and fails ordinary heat. Now tensor that hidden sector with the massive Bose comparison: its zero-momentum one-particle scalar of energy mu supplies D levels at mu+W^-2, so the filter now also fails by the fixed positive base raised to j times D. This last distinction models the effect of (b) while importing no free-field structure into Wilson.

## Analytic domain details

All inverses in formulas such as C^-1 f C and C M C^-1 are spectral matrix formulas on finite harmonic inputs followed by continuous extension in the smooth topology. The degree-band and polynomial ratio bounds justify this convention in both adjoint directions. In particular C M C^-1 need not be evaluated by applying a naked C^-1 to a general smooth function. The identities with T follow first by coefficient cancellation on smooth vectors after the bounded D factors are stripped, then by local smooth estimates. Commutators used under a spectral trace can equally be read as differences of paired local forms, with no assertion of a bounded commutator on all L². Only the finite-dimensional source E and norms on T's unit ball image are needed.
