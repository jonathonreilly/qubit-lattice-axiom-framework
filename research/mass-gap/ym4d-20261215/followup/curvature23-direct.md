# Removing the cell Gaussian input from the ordinary action covariance floor

R23 same-lineage strengthening of [NC23](curvature23.md). The proof of NC23.7 and the all-face ordinary covariance floor NC23.8 need **no N17 fixed-cell Gaussian hypothesis, no cell frame, and no mean saturation**. H17.3 alone plus exact one-link conditional geometry suffices. In particular they hold uniformly at sufficiently large beta on every ordinary Wilson rectangular periodic box with all four periods >=4, not just the earlier weak-field comparison margins. The all-exterior collar representation NC23.1-4 and polynomial obstruction ND23 are unchanged. This proof does not strengthen the ordinary bound to a physical reflected covariance bound.

## DC23.1: exact transverse six-star variation through a different conditioned link

Retain the actual six staples a_j around link e=u and X_j=sqrt(beta) Im(u^-1 a_j). For any deterministic vector q in R^6, every beta>=2, and every rectangular periodic box with lengths >=4, we show

    E |sum_j q_j X_j|^2 >= c ||q||_2^2                         (DC23.1)

for a universal c>0 without any weak-field moment input. (Indeed the same bound holds for the sum's ordinary centered variance.) Choose j with q_j^2>=||q||_2^2/6 and let f be the unique opposite parallel edge in face j around e. The 6 actual staple paths each contain a unique opposing edge, distinct from e and from the other five paths' edges, by the elementary geometry used in NC23 and ND23. Conditional on all links except f, u and all a_i for i!=j are fixed. As a function of f's unit quaternion z, the path a_j is O z for an exterior-dependent real orthogonal matrix O: quaternion left/right multiplication and inverse on S^3 are orthogonal. Thus the variable sum is an exterior-dependent fixed vector plus sqrt(beta) q_j times the imaginary projection of u^-1 O z. The projection onto this three-dimensional subspace of quaternion R^4 is rank three for every exterior.

The conditional law of z is the true normalized one-link vMF density exp(t v dot z)/Z(t) against probability Haar, with t<=6 beta and unit axis v when t>0 (arbitrary at t=0). The transverse three-dimensional covariance has all three eigenvalues >=c_2/(1+t). To see this without any Bessel asymptotics, let x=v dot z. For t<=1 the density is >=e^-2 against Haar; every transverse coordinate has squared mean >=e^-2/4, and its mean is zero by rotation. For t>=1 use axial y=t(1-x), with density proportional to exp(-y) sqrt(y) sqrt(2-y/t) on [0,2t]. Its normalizing integral is bounded above by sqrt(2) Gamma(3/2); the interval [1/4,1/2] has mass bounded below universally, since the square root factor is >=1 there. On that interval 1-x^2=(y/t)(2-y/t)>=3/(8t). Each transverse variance is E(1-x^2)/3, giving the bound, including t=0 by the first case.

The trace of the product of the rank-three projection onto the output imaginary subspace (pulled back by the orthogonal map) with the rank-three projection onto v-perp is >=2: for unit normals v,w the trace equals 2+(v dot w)^2. Since the covariance is PSD and has the stated eigenvalue in its transverse space, the trace of its compression to the imaginary subspace is >=2c_2/(1+6 beta). Taking conditional centered vector variance gives

    E[ |sum_j q_j X_j - E[sum_j q_j X_j| exterior of f]|^2
                          | exterior of f]
       >= 2 c_2 beta q_j^2/(1+6 beta).

This is valid for every prescribed exterior of f; there is no small-staple exception. Total variance and q_j^2>=||q||^2/6 prove DC23.1 both in centered and uncentered form. Crucially one does not keep the original e's exterior fixed when making this different-link estimate: it is averaged over the same unconditioned Wilson law. No independent field replicas are introduced. If working with colors in a common local head frame, u^-1 is exactly that rotation on the original raw variables; neither a gauge chart nor an independent field approximation is used.

## DC23.2: full signed-face ordinary covariance at all periods

In NC23.5-6 all steps before the explicit invocation of N17 used only H17.3 and local quaternion algebra, uniformly over every prescribed unit vector w in R^6 after taking ordinary expectation. Namely the exact conditional axial/transverse NC23.5 gives

    E Var(sum_j w_j beta h_j | exterior of e)
      = s^2/24 +(1/6) E |sum_j (w_j-s/6) X_j|^2 + o(1),
      s=sum_j w_j.                                             (DC23.2)

Here the error tends to zero uniformly in every such box: r>=3 expansion uses ||h_j||_p=O_p(beta^-1), fixed moments of X_j and beta r>=3 beta; r<3 has probability O(exp(-beta/4)) and the conditional variance is O(beta^2). The Gamma moments controlling beta^2 m'(beta r) and m(beta r)/r are the one-dimensional exact density of NC23.3/5. No comparison of joint Wilson plaquettes with Gaussian is used in this identity. Apply DC23.1 directly to w-(s/6)1. Since |w|^2=s^2/6+|w-(s/6)1|^2, this proves NC23.7 with a positive universal lower edge for sufficiently large beta, uniformly on every box where H17.3 holds (all periods >=4). For arbitrary large boxes and arbitrary signed deterministic face forms q, the 19-color argument NC23.8 is unchanged and yields

    Var( sum_faces q_f beta h_f ) >= c' sum_faces |q_f|^2.     (DC23.3)

Equivalently the full Hessian at the homogeneous point of log Z((beta_f)_f), with respect to fractional signed directions beta_f=beta(1+t q_f), has this lower bound at t=0. This does not extend to a finite mixed-sign perturbation or inhomogeneous interval by itself, since H17.3 is an isotropic input. It does cover *all real deterministic Fourier modes* at the isotropic point without any mean-energy or susceptibility saturation. It strengthens the homogeneous pressure curvature in TC23.3 in a different direction. Fixed-spatial Perron passage for finite support follows as in NC23, with no uniform time rate asserted. At positive-time support with reflection margin, all the variance lower bound can still be carried by an OS-null innovation conditioning on the maximizing conflict-color class. The regulated massless Gaussian control in NC23 still has this floor, so the lower covariance is not a physical gap. No uniform upper bound on the genuine reflected collar correlations follows.

[Finite diagnostic](curvature23-direct.py) verifies the transverse projection trace identity, its conditional vMF lower behavior on finite samples including t=0 and large t, and uniqueness of opposing edges at all tested periodic lengths. This is an elementary second-link derivation on the actual Wilson law, not a new independent verification; the source records remain as in NC23 and separate OpenAI arithmetic/simultaneous versus Alpoge theta-lift/common-period work. The explicit projection dimension reflects one common conditional law, and conditioning and averaging do not create independent replicas. Next attack actual joint reflected polynomial collar covariance or a genuine dynamical contraction on the neutral curvature sector. The isotropic matched 4D continuum construction, unique vacuum, positive physical edge and broader compact simple group problem remain open.
