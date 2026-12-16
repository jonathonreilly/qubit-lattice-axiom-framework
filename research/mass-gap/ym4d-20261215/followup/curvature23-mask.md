# Signed inhomogeneous mask cost by two conditioned links

R23 same-lineage follow-up to [DC23](curvature23-direct.md) and [TC23](tensor23.md). The common-sign whole-field normalized mask cost of TC23.1 can be extended to arbitrary mixed signs with a factor of inverse beta loss, and without either H17.3 or D19.1. The proof is finite exact normalized Gibbs geometry, no weak-field premises. This is a bound for likelihood/affinity comparison of entire Wilson laws, not for every possible dynamical comparison, not a physical gap.

## MC23.1: all signed couplings and directions

On any rectangular four-dimensional periodic SU(2) lattice with each period >=4 and probability Haar, put h_f=1-Re U_f. Let P_kappa be the actual normalized density proportional to exp(-sum_f kappa_f h_f), with real |kappa_f|<=B<infinity. Nonnegative couplings are allowed, including zeros; the argument even allows negative couplings because it only uses the positive Gibbs density, not reflection positivity. There is a universal c>0 such that for every real deterministic signed face vector q,

    Var_{P_kappa}(sum_f q_f h_f)>= c sum_f q_f^2/(1+B)^3.        (MC23.1)

Proof: condition on the complement of a link e. Its true normalized one-link density is of the form exp(t v dot u)/Z(t), where t=|sum_{f incident e}kappa_f a_f|<=6B and the six unit-vector staples a_f are as in NC23.1. The conditional covariance of u has all four eigenvalues >=c_0/(1+t)^2; its three transverse eigenvalues are >=c_0/(1+t). This follows from the DC23.1 proof of the transverse bound. For completeness the axial variance at t<=1 is >=e^-2/4 by comparison to Haar and the characterization as infimum over centers. At t>=1, the axial y=t(1-v dot u) density from NC23.3 on [0,2t] gives probabilities bounded below by an absolute positive p_* on each of [1/8,1/4] and [1/2,3/4], using the common Gamma(3/2) upper bound on its normalizer. Two independent draws of this *one* conditional probability, in opposite bands, give variance of v dot u >=p_*^2/(16 t^2) by the half mean squared pair difference formula. Isotropy makes mixed axial-transverse covariances zero.

Writing A=sum_{f incident e}q_f a_f, the conditional variance of the incident-face combination is A^T Cov(u|exterior) A, at least c_0 |A|^2/(1+6B)^2. To lower its expectation on the true exterior, choose one j with q_j^2>=sum q_f^2/6. As in DC23.1, condition on the complement of its distinct opposite parallel edge f_j, which is not in any other staple path and is different from e. The variable A is now an affine function of f_j's quaternion z: fixed vector plus q_j O z for an orthogonal map O fixed on that exterior. The exact variation of this variable in the same original P_kappa law has conditional centered vector variance q_j^2 Tr Cov(z|exterior), at least 3 c_0 q_j^2/(1+6B) by the transverse covariance bound. Hence E |A|^2>=c_1 sum_{faces incident e} q_f^2/(1+B). This does *not* condition simultaneously on both link exteriors: use the expectation of A computed by the separate exact conditioning in the same law; there is no product of full-field samples. Combining yields the desired per-star expected conditional variance lower c_2 sum q_f^2/(1+B)^3.

As before color the link conflict graph with 19 colors, choose a class capturing >=4/19 of the face coefficient square sum over its disjoint stars, and condition on the common complement of that class. The density factors exactly on its link coordinates. The conditional variances add, so total variance proves MC23.1. No local moment comparison and no probability of simultaneous good exteriors is required. The constants apply at every finite cutoff even with arbitrary signs of kappa or q and B=0 (where Haar is the product law). No uniform upper covariance bound is asserted. For positive-time marks with reflection margin and a reflection-positive ordinary Wilson action the same conditional-projection mechanism places this particular lower bound in an OS-null innovation; for arbitrary inhomogeneous real signed action reflection positivity is not claimed.

## MC23.2: actual normalized likelihood cost

For two coupling arrays kappa^0,kappa^1 with absolute values <=B put d=kappa^1-kappa^0 and interpolate kappa(s)=kappa^0+s d, 0<=s<=1. Let F(s)=log Z(kappa(s)) with its exact original Haar normalization. At each s,

    F''(s)=Var_{P_kappa(s)}(sum_f d_f h_f)>=c ||d||_2^2/(1+B)^3,

by MC23.1 since the coupling bound persists on the segment. The affinity A=int sqrt(dP_0 dP_1)=exp(F(1/2)-(F(0)+F(1))/2) therefore satisfies

    -2 log A >= c ||d||_2^2/(1+B)^3.                            (MC23.2)

Constants absorb the midpoint factor 1/4. For either direction the log second likelihood moment D2(P||Q)=log E_Q[(dP/dQ)^2]>=-2 log A: use Holder 1=E_Q L<= (E_Q L^1/2)^(2/3)(E_Q L^2)^(1/3). Ordinary TV (sup event difference convention) >=1-A by min(p,q)<=sqrt(pq). These are exact comparisons of different full normalized laws.

Specifically compare the actual isotropic law beta>=2 to arbitrary inhomogeneous fractional perturbations beta(1+alpha_f) with -1<=alpha_f<=D, D>=0, signs unconstrained. Take B=beta(1+D), d=beta alpha to obtain

    min D2(P_i||P_{1-i}), -2 log A >= c sum_f alpha_f^2/[beta(1+D)^3]. (MC23.3)

This handles complementary + and - masks on arbitrary sets, any beta and volume, including a mask with zero average signed perturbation. The coefficient beta^-1 is weaker than the common-sign constant of TC23.1, but still makes whole-field likelihood asymptotically prohibitive for fixed fractional perturbation on a positive-density set at volumes exponential in beta. DC23.3 gives a stronger Hessian *at the homogeneous point* from H17.3; it is not legitimate to integrate that pointwise bound through all inhomogeneous couplings. MC23.1-3 supply a uniform intermediate estimate with no such hidden step. For k independent full configurations the log second likelihood moment adds k times MC23.2; the color-class product computation used one actual Gibbs sample, not k independent replicas. The lower bound rules out neither an efficient conditional estimator nor a direct operator/norm comparison that avoids this change of measure.

[Finite diagnostic](curvature23-mask.py) checks conditional covariance lower algebra, the affine opposite-edge variance trace, and the exact midpoint/Holder inequalities on a finite normalized probability control. All are same-lineage diagnostics. The arithmetic and theta-lift source scopes are distinct as recorded in NC23/TC23. The cost derivation here uses no arithmetic height, divisibility hypothesis, or automorphic lift. Next seek local connected normalized operator comparison rather than independent likelihood activation, especially for genuinely mixed-sign interpolation directions. Neither nontrivial matched isotropic SU(2) continuum construction, vacuum and physical gap nor the general group problem is established.
