# Direct endpoint-transport evaluation of the common-period spectral Gram

R24 follow-up to [L24](lift24.md), 16 December 2026 UTC, same-lineage OpenAI GPT-6.2 working result on actual isotropic Wilson SU(2). L24.8 proves exponential relative variance for independent hidden-Haar estimates of single fixed-endpoint arc partitions. This does **not** obstruct the following normalized bridge-transport evaluation, which never estimates those partitions separately and requires neither Perron state nor full partition oracle. Its cost in *exact independent equilibrated fixed-endpoint bridge draws* is polynomial and depends on endpoint area rather than temporal volume. Efficient production of those draws is an explicit unproved premise.

## LT24.1. Actual normalized kernel, fixed beta and moving endpoint

Keep n>=4, N=n^3, beta>0, s>=2 as in L24, with integer arc length u=2s. Write

    T^u(x,y)=m(x) m(y) A_beta,u(x,y),

where m(x)=exp(-beta/2 H_sp(x)) is the endpoint spatial half weight and A integrates the full hidden temporal links and interior spatial links with probability Haar, including spatial and temporal faces at their actual isotropic coupling. A may inherit an overall scalar convention independent of x,y; all such scalars cancel below. Omitting the endpoint halves in A does not change its normalized hidden bridge law (those factors are constant once endpoints are fixed). Both T^u and A are symmetric. The full gauge average is implemented by the hidden temporal link integration. On the actual common-period 2s marginal mu from L24, define g by the exact row inner product

    g(x,y)=<h_x,h_y>_mu
          = T^u(x,y)/sqrt(T^u(x,x)T^u(y,y))
          = A_beta,u(x,y)/sqrt(A_beta,u(x,x)A_beta,u(y,y)).       (LT24.1)

The second equality glues the two arcs in the *same* real normalized Wilson kernel; it also follows by conjugating H^2 in L24.2. No full partition function appears in the last expression. Since T^u is PSD, its kernel is a Gram of T^s rows, hence 0<g<=1 and g(x,x)=1.

For any endpoints v,w, choose a geodesic v_e(t) for each of the 3N spatial links from v_e to w_e, 0<=t<=1 with constant speed <=pi, including a fixed great-circle choice in the antipodal case. The product path exists even for arbitrary boundary fields; gauge fixing is unnecessary. Denote by D_t the corresponding derivative of the arc hidden action H(z;x,v(t)) with first endpoint x fixed. The temporal faces incident to the moving endpoint are the only terms that change; exactly 3N such faces occur in the last time interval of the arc after removing its constant spatial endpoint half weight. For a varying link or inverse link factor with speed <=pi the derivative of a real half-trace of a unit-quaternion product has absolute value <=pi, by isometry of multiplication and inversion. Thus

    |D_t| <= 3 pi N                                         (LT24.2)

pointwise on all hidden configurations, independent of u and t. Differentiation under the compact hidden Haar integral at finite cutoff gives

    d/dt log A_beta,u(x,v(t)) = -beta E_{x,v(t);beta,u} D_t,  (LT24.3)

in which the expectation is the **true normalized fixed-endpoint bridge** at the original beta (not an artificial reference). This derivative is bounded even when the full arc normalization is exponentially small.

Use two paths: one from second endpoint x to y with first endpoint x, the other from second endpoint y to x with first endpoint y. Symmetry yields

    log g(x,y) =
       (1/2)[log A(x,y)-log A(x,x)] +
       (1/2)[log A(y,x)-log A(y,y)].                         (LT24.4)

Integrate (LT24.3) on both paths. Hence a single unbiased random reading of log g consists of choosing one path with probabilities 1/2, uniform t in [0,1], then drawing *one complete hidden bridge* at these moving endpoints and reading Y=-beta D_t. In particular

    E Y = log g(x,y),  |Y|<=3 pi beta N,
    Var(Y)<=9 pi^2 beta^2 N^2.                              (LT24.5)

No endpoints, legs, or interior links of a single sampled bridge have been counted as independent replications. There is no signed-history expansion. This exact unbiased reading of the **logarithm** of a Gram entry does not claim the exponential of its empirical mean is unbiased. It gives concentration and a deterministic log-error certificate. In particular integration also gives the (rough) uniform lower bound g(x,y)>=exp(-3 pi beta N) for every u. For the commuting flat-neutral projection, one may integrate the positive finite mixture over twisted endpoints with an extra hidden twist label drawn according to its true normalized weights. The path derivative bound is unchanged (flat multiplication is an isometry). That case requires the mixture bridge oracle, not an unprojected conditional sampler.

## LT24.2. Simultaneous finite spectral reading and complete cost

Take k>=2 independent landmarks X_i from independent complete 2s circles, at the original beta. Their exact Gram has entries G_ij=g(X_i,X_j)/k. Evaluate each distinct off-diagonal log g via M independent readings of (LT24.5) conditional on the endpoints. Use exact G_ii=1/k and the same symmetric off-diagonal estimate in both entries. The elementary bounded-variable Hoeffding inequality gives

    Pr(|mean Y - log g|>eta | x,y)
         <=2 exp[-M eta^2/(18 pi^2 beta^2 N^2)].

This follows by bounding the centered log moment generating function of a real variable on an interval of length b by t^2 b^2/8, then optimizing the exponential Markov bound; here b=6 pi beta N. Union over the k(k-1)/2 unordered queried pairs. It suffices to choose

    M >= ceil(18 pi^2 beta^2 N^2 eta^(-2) log(k^2/gamma)),
                                                    0<gamma<1, eta>0,

so with probability >=1-gamma every log error is <=eta. Uniformity in the endpoints justifies taking the additional probability over landmarks. This event implies the relative bound on every off-diagonal Gtilde entry, and hence

    ||Gtilde-G||_op <= ||Gtilde-G||_F <= (e^eta-1)||G||_F <= e^eta-1.       (LT24.6)

Thus combining with L24.3 and min-max certifies all the first k true normalized eigenvalues up to any prescribed error eps, provided e^eta-1 plus the operator sampling error fits eps; e.g. take eta=log(1+eps/2) and k>=4/(gamma eps^2) for landmark failure <=gamma. On this event, L24.7 is a finite-cutoff gap certificate. Its total success probability is >=1-2gamma. This removes the additional Z batch in L24.4 by integrating the full-length arc directly. If heat B and target spectral margin are known, k remains polynomial in B/tolerance/inverse failure probability as in L24; there is no amplification due to signed coefficients or rare pointwise g.

There are k(k-1) M/2 independent fixed-endpoint bridge draws in addition to k complete-circle landmark draws, each bridge on O(Ns) hidden links. Each bridge read after generation uses only 3N temporal face derivatives at the moving endpoint. Thus the *number of bridge calls* is polynomial in beta,N,k,eta^-1,log(1/gamma), **not** exponential in beta N s, and the number per entry is independent of temporal length s. Matrix arithmetic and geodesic evaluation are polynomial in k,N,M. This is not an efficient end-to-end algorithm unless independent equilibrated bridges for all queried endpoint paths and full circles can be generated at an acceptable complexity. They may be harder than the unknown mixing/gap. In particular random t gives endpoints lying on artificial deterministic interpolants; merely taking independent ordinary full circles does not directly produce these fixed-endpoint conditional laws. No hidden Markov-chain mixing premise is supplied by L24 or the arithmetic sources.

An alternative using arbitrary-temperature samples is log A_beta,u = log A_0,u + int_0^beta -E_t H dt: take uniform t in [0,beta], one actual fixed-endpoint bridge at t, read -beta H. Range <=C beta N u, giving a polynomial bridge-call count but with volume-dependent variance. Boundary transport above improves that route by retaining actual isotropic beta and removing u from the per-entry variance.

## LT24.3. Why annealing by independently resampled rejection is not this bridge oracle

L24.8 establishes D_2>=c N(u-1) for actual length u>=2 with arbitrary endpoints and beta>=1. Consider trying to realize LT24.5 bridge samples by a temperature ladder 0=t_0<...<t_m=beta, using only recursive independent rejection at every stage from the preceding normalized Gibbs law. Let H_min be the minimum hidden action for these fixed endpoints. The best rejection envelope at stage j uses acceptance probability exp(-(t_{j+1}-t_j)(H-H_min)), whose expectation under nu_{t_j} is exp((t_{j+1}-t_j) H_min) Z(t_{j+1})/Z(t_j). Expected recursive work in original Haar draws multiplies the reciprocals of these acceptance probabilities, since every proposal independently requires generating an entire predecessor sample. Optimally these factors telescope to

    exp(-beta H_min) Z(0)/Z(beta)
       = ess sup (d nu_beta / d nu_0)                        (LT24.7)

(the hidden Haar support is full and H continuous). For any density L with E L=1, E L^2<=ess sup L; hence the work in Haar proposals is at least exp(D_2)>=exp(c N(u-1)). Naively subdividing the change of measure into many small, independent rejection maps cannot supply the cheap conditional-bridge oracle. This does not cover refreshed exact bridge transports, MCMC using correlations, SMC with errors and coupled trajectories, exact dynamic programming, or other procedures that amortize predecessor work without recursive independent rejection. The bound is for the explicitly specified algorithm.

## Falsification, source scope and open obligation

The massless oscillator and unknown-label controls in L24 survive: exact g and arbitrarily accurate Gram readings do not supply spectral separation or low-energy multiplicity. The fixed-box heat bound still does not prove a positive physical gap at increasing box sizes. This transfer test uses the same November Alpöge common-period and cost reading (p.4 171–190) and distinct December verified-source/mirror locations in L24, in particular M56340 lines 205–257 and 260–372 where budget constraints precede normalization; no arithmetic conclusion is imported. The derivative of a Wilson endpoint log integral comes from the actual action only. This is a genuine positive escape from the naive independent-weight mechanism at the *oracle-call* level, not a proof of cheap independent bridge sampling. A candidate next mathematical step is a cutoff-uniform fixed-endpoint bridge sampler or a deterministic **relative** estimate of the same boundary response (LT24.3) on the actual paths, preserving common-period normalization; alternatively derive a margin directly without sampling. Nontrivial matched continuum OS construction, vacuum uniqueness and a physical lower spectral edge remain open for SU(2) and are separate from the full general-group problem.

[Finite diagnostic](lift24-thermo.py) checks endpoint-transport differentiation and geodesic integration, exact boundary-half cancellation and recursive rejection identity on a finite quaternion-rotor quadrature, not a proof verification. Same-lineage only.
