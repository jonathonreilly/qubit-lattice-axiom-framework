# Uniform polynomial energy collars require quadratic degree in inverse coupling

R23 supplement to [curvature23](curvature23.md), same lineage. NC23.2 shows that nonlinear one-link Wilson collars admit uniformly exponentially accurate polynomials of degree O_K(beta^2) in the fifteen two-staple trace variables. Here the order is necessary for that exact type of approximation, even for a single incident plaquette and allowing arbitrary beta-dependent real coefficients. This addresses the actual mathematical cost of a candidate tensor representation; it is not a general lower bound on algorithmic cost or a gap estimate. No N17 or weak-field assumption enters.

## ND23.1: obstruction at every finite cutoff

Use the ordinary 4D isotropic Wilson model with periods >=4, exact normalized one-link collar b_j=beta[1-F_beta(r) S dot a_j] of NC23.1, and beta>=2. Let g_ij=a_i dot a_j (i<j), the fifteen real Wilson two-staple traces. For any real polynomial Q in these variables of total degree at most D>=0, denote by delta its uniform absolute error to b_j over all raw link exteriors. Then, with j_1 the first positive zero of the ordinary Bessel function J_1,

    delta >= [j_1/(18 beta sqrt(1+(j_1/(6 beta))^2))]
              exp(-(D+1) j_1/(3 beta)).                     (ND23.1)

In particular delta<=exp(-K beta) for fixed K>0 forces

    D >= (3 K/j_1) beta^2 - O(beta log(2 beta))                (ND23.2)

as beta->infinity. The upper degree in NC23.2 is thus optimal in order for all-exterior, exponential-accuracy approximation of this type. Coefficients, support or signs of Q otherwise need no restrictions. This is not a statement about average error under the Wilson measure, arbitrary other loop polynomials, rational functions, nonlinear circuits or tensor ranks.

**Actual exterior restriction.** Set three of the staples to a unit quaternion a and the other three to a unit quaternion b. Such values are realizable by the true raw link exterior: keep the transverse edges in the staple paths identity, and choose each distinct opposite parallel edge to have the desired value in its oriented staple path. None is e and all six are distinct for periods >=4. Vary a dot b over [-1,1]. Then r^2=18(1+a dot b) ranges over the full interval [0,36]; S dot a_j=3(1+a dot b)=r^2/6 for each j. Every g_ij in the same triple is one and every cross-triple g_ij is a dot b, hence affine in r^2. On this restriction the general polynomial Q reduces to a polynomial R(r^2) of degree <=D, while each exact b_j is the same scalar

    B_beta(r)=beta-[beta/6] r^2 F_beta(r).

No condition of positive probability for this lower-dimensional exterior family is needed for a uniform approximation statement. Positivity of the finite Wilson density means every open neighborhood of any such exterior is admitted; continuity also gives the same supremum for essential-uniform error.

**Bessel coefficients.** The Haar S^3 integration gives Z(w)=2 I_1(w)/w, by expanding its exponential against the axial density (2/pi)sqrt(1-x^2) dx. The classical Bessel product in [NIST DLMF 10.21.15](https://dlmf.nist.gov/10.21.E15), checked at section 10.21(iii), specialized to nu=1 and z=iw, gives

    Z(w)=prod_{k>=1}(1+w^2/j_k^2),

where j_k are the positive J_1 zeros in increasing order. This is a cited analytic input (not independently re-proved); the product converges locally uniformly and sum j_k^-2<infinity (also follows from its quadratic coefficient). Log differentiation on real w yields m(w)=2w sum_k (j_k^2+w^2)^-1. Put x=r/6, alpha_k=j_k/(6 beta). Then uniformly for -1<=x<=1,

    B_beta(6x)=beta-(1/3) sum_k x^2/(x^2+alpha_k^2).         (ND23.3)

The apparent infinite constants must not be split off: the summands displayed in ND23.3 are bounded by alpha_k^-2 giving uniform absolute convergence at each beta.

For alpha>0 put A=1+2alpha^2 and Q_alpha=A-sqrt(A^2-1)=exp(-2 asinh alpha)<1. Direct expansion of the Poisson kernel, or summing the geometric cosine series, gives the coefficient of cos(2n theta), n>=1, in 1/(cos^2 theta+alpha^2) as

    4(-1)^n Q_alpha^n / sqrt(A^2-1)
      = 2(-1)^n Q_alpha^n / [alpha sqrt(1+alpha^2)].

Indeed 1/(cos^2 theta+alpha^2)=2/(A+cos 2theta) and 1+2 sum_{n>=1}(-Q)^n cos(2n theta)=(1-Q^2)/(1+2Q cos(2theta)+Q^2); substitute A=(1+Q^2)/(2Q). For x^2/(x^2+alpha^2)=1-alpha^2/(x^2+alpha^2), the nonconstant coefficients have the opposite sign and the extra factor alpha^2. Termwise on ND23.3 (using the uniform convergence of the *original* summands), its Chebyshev coefficient at degree 2n is therefore

    c_{2n}(B_beta)= (2/3)(-1)^n sum_k [alpha_k/sqrt(1+alpha_k^2)] exp(-2n asinh alpha_k).  (ND23.4)

At each n>=1 every term has the same sign. Hence keeping only k=1 is a legitimate lower bound with no cancellation assumption. The even polynomial R(36 x^2) has degree <=2D in x and zero coefficient at 2(D+1). A uniformly delta-bounded error has each nonconstant Chebyshev coefficient at most 2 delta in absolute value, by its integral (2/pi) int_0^pi error(cos theta) cos(2n theta) dtheta. Use ND23.4 at n=D+1 and asinh alpha_1<=alpha_1. This proves ND23.1 and then ND23.2 by taking logs, including the -log(beta) prefactor cost. This exact argument uses the complete DLR normalization Z, not a polynomial Taylor truncation of an unnormalized exponential.

## Scope and controls

The restricted exteriors include r=0, which is precisely the endpoint where a crude good-staple approximation would avoid the degree lower bound and pay an uncontrolled rare-event cost. A rational function with nearby poles or a direct integral may have very different costs. Also arbitrary nonlinear tensors could encode these same real functions without using uniform polynomials in the fifteen traces. The result says neither that such tensors must have large rank nor that a meaningful Wilson analogue of arithmetic height exists. It gives a tight-order complexity obstruction **only for this specified uniform collar family**. The exact reflected-state replacement of NC23.4 survives with quadratic degree, but proving anything about its correlations at the physical interacting scale remains open. A massless Gaussian quadratic collar needs only degree two in real gauge-fixed linear variables; thus the Wilson degree blowup is a genuine compact normalized-conditional effect, not evidence of a positive physical edge (a change of observable or norm could avoid it). Replicating energy marks at multiple stars incurs approximation orders and L1/testing costs as in NC23, and independent whole fields are not multiple marks in one physical path.

[Finite diagnostic](curvature23-degree.py) checks the actual three-plus-three exterior restriction, the analytic rational cosine expansion and numerical Bessel coefficients including the lower bound on finite modes. The primary analytic identity DLMF was read directly; source-method scope for OpenAI versus Alpoge follows the separate NC23 record. No same-lineage reading or finite diagnostic confers independent/formal standing. Next: estimate joint reflected correlations of the exact nonlinear collar, or develop rational/tensor comparison with controlled normalized operator rather than polynomial degree alone; the four-dimensional matched isotropic SU(2) and general-group mass gap remain unresolved.
