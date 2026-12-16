# Spatial density of the excitation measure away from zero energy

OpenAI Codex scalar worker, 15 December 2026. Working estimate for four-dimensional isotropic pure Wilson SU(2). We use the short passing seed (J9.1), all local-law comparisons of [local9](local9.md) and the diagonal reflection on the skew quotient of [physical16](physical16.md). There is no Ward expansion or small-field approximation in this argument.

Let t>=1 index time units, L/n tend to infinity and t/L tend to zero as in physical16. Take any real gauge-invariant mark F, bounded by one, on a cube of side w<=Ct centered at an integral site, with all link endpoints included. The marks may vary with the cutoff. Translate its times to [0,w]. Let f be its centered conditional mean at the initial slice in the Perron cylinder. Use the joint spectral measure of f for E=-t log R and scaled spatial momentum q=t p, where p in [-pi,pi]^3 are the angles of the three one-step translations. We allow E=+infinity. For a subsequential limit mu on the compactified product, we obtain
$$
 \mu(\{E\ge\epsilon,\ |q-q_0|_\infty\le h\})
      \le C_1(C)\,(h/\epsilon)^3,qquad 0<\epsilon\le1,\quad h>0,       \tag{D17.1}
$$
for every finite q_0 in three-dimensional real space. We can use any compactification in which open neighborhoods of finite momentum cubes are ordinary Euclidean neighborhoods. This says in particular that the spatial pushforward of the restriction to E>=epsilon has a bounded Lebesgue density on finite momentum space. It excludes an atom at zero scaled momentum at any strictly positive energy for all bounded local mark families. Combined with [scalar16](scalar16.md), zero energy and zero scaled momentum thus agree as possible infrared atoms on the joint finite-momentum support. The atom at (0,0) itself remains completely uncontrolled by this method.

## Decay of a temporally differentiated mark in spatial directions

Write tau for translation, let s be any integer at least t, and let
$$
                G=(I-\tau_{s e_0})^k F
$$
for a fixed positive integer k that will eventually be four. Its mean is zero and its absolute bound is 2^k. First suppose F has definite parity under each spatial coordinate reflection about the center. It suffices to decompose into these eight components for general F. Each component is bounded by one. The time translation and difference commute with these three reflections, so G retains the parity of F. Shifting the time center of G to its own center is optional. Its support has time length w+ks and spatial widths w.

Here is a quantitative diagonal reflection test. Work first in the skew periodic law for the plane x_0-x_i=0, swapping axes 0 and i by J. Choose an integer a>w+ks+2. For any positive integer N use the coefficients of the polynomial
$$
       W_N(z)=\left(\frac{1+z+\cdots+z^{N-1}}N\right)^k .
$$
They are nonnegative, supported at indices 0 through k(N-1), and sum to one. They satisfy
$$
        (1-z)^k W_N(z)=(1-z^N)^k/N^k,qquad
        \|(1-z)^k W_N\|_{\ell^1}\le(2/N)^k.                 \tag{D17.2}
$$
The same bound holds for backward differences and reversed coefficients. Define the two averages
$$
 A_+=\tau_{a e_i} W_N(\tau_{s e_i})G,qquad
 A_-=\tau_{-a e_i} W_N(\tau_{-s e_i})G .
$$
Their supports lie strictly in opposite diagonal halves for sufficiently large periods at fixed N,k and s/t. The forward average points farther into the half containing +i, not farther into time. Use the reflection J and its RP Cauchy--Schwarz inequality:
$$
 |\mathbb E' A_+ A_-|^2
   \le \mathbb E'[A_+(JA_+)]\ \mathbb E'[A_-(JA_-)] .
$$
The prime is the normalized skew law of physical16. Both factors on the right are nonnegative. The second reflection plane is arbitrarily distant: for every fixed N and s/t each support width is O_{N,k}(t)=o(L).

Under J, the kth temporal difference becomes the kth spatial difference in direction i. Translation invariance of the **same** normalized skew law moves that spatial difference onto the first factor. By (D17.2) applied to its spatial average,
$$
 0\le \mathbb E'[A_\pm JA_\pm]
      \le 2^k (2/N)^k,
 \qquad |\mathbb E' A_+ A_-|\le 2^{2k}N^{-k}.                 \tag{D17.3}
$$
No covariance of F is assumed. The absolute norm of the other, undifferentiated average of JF is at most one. This proof pays for k temporal differences through ||G||_infinity and pays for k spatial differences entirely through the explicit filter. A fresh independent field for either half would delete the correlation being estimated.

Take the normalized periodic ordinary law and the Perron cylinder with axis i as transfer direction. By the local comparison in physical16, the difference of each skew expectation from its ordinary counterpart is o(1), uniformly for bounded insertions contained in boxes of widths O_{N,k,s/t}(t). The uniformity follows directly from its spectator-axis proof, since the required width is o(L), n/L tends to zero and every bound depends only on the uniform supremum. Apply local9 again in axis i to compare with its Perron cylinder. The expectation of A_+ A_- there is a convex combination of spatial-axis correlations of G at separations between 2a and 2a+2k(N-1)s. Indeed the normalization of W_N makes the total coefficient one. On account of the definite parity of G, every such correlation has the **same sign**. In the i-direction cylinder its modulus is
$$
            \big\langle g_i,R_i^{r-w}g_i\big\rangle,\qquad r\ge w,
$$
where g_i is the (centered) left conditional mean at the boundary of the i slab. This follows by the Markov property and the i-reflection parity. It is nonnegative and nonincreasing in r by the positive transfer. Even for odd G the modulus has this representation and all correlations before the absolute value are nonpositive. Consequently for any r>=2a+2k(N-1)s, the modulus of the i-cylinder correlation at r is at most 2^{2k} N^{-k}+o(1). For a general spatial displacement v with |v_i|=r>=w, the analogous correlation is bounded in absolute value by the same axial modulus at r. This is Cauchy--Schwarz for R_i^{r-w} with a commuting unitary translation in the remaining spatial dimensions. No reflection in time was needed for this step. Local9 compares both expressions back to the original time cylinder.

For clarity of the quantifiers choose a=w+ks+4, so a/s<=C+k+4. For any fixed B and s/t bounded, for all integer v with ||v||_infinity<=Bs, take an axis i with r=||v||_infinity. At r>=4(a+ks), use N=floor(r/(4ks)) so the maximal separation of the two averages is <=r. At smaller r use the raw bound 4^k. There are only a fixed finite number of possible N for this range of v. Each expectation comparison is uniform even over the changing mark and v. This gives in the original time cylinder
$$
 \big|\mathbb E_{\rm cyl} G\,\tau_vG\big|
       \le C_k(C)(1+|v|_\infty/s)^{-k}+o_B(1),
       \qquad |v|_\infty\le Bs .                               \tag{D17.4}
$$
The vanishing error is uniform for bounded B and bounded s/t. The i-direction marks always fit a contractible rectangle inside the prescribed half-tori. This estimate uses positivity in the diagonal direction in an essential way.

## Spatial averages and a spectral bound

Choose k=4 so that the right side of (D17.4) is summable on the three-dimensional lattice, with total sum at most C_2(C)s^3. To check, the integer shell at radius r>=1 has (2r+1)^3-(2r-1)^3=24r^2+2 sites. Sum r<=s directly and r>s using the bound s^4/r^4. For each fixed N>=1 write M=Ns and use the normalized spatial array
$$
 \bar G_{N,q_0}=M^{-3}\sum_{x\in\{0,\ldots,M-1\}^3}
                 e^{-i q_0\cdot x/t}\tau_x G .
$$
The phases are deterministic and their moduli one. Bound the variance by the absolute covariance row sum, using (D17.4) with B=N. The number of errors per row is at most M^3, canceled by the normalization. Thus
$$
         \mathbb E_{\rm cyl}|\bar G_{N,q_0}|^2
                         \le C_2(C)N^{-3}+o_N(1).              \tag{D17.5}
$$
For general F write the finite sum of eight parity components. Apply the squared triangle inequality to their averages or conditional means, at most multiplying the constant by 64. The claim holds uniformly over any q_0.

The left boundary of the original time slab has not moved. The Markov property gives exactly
$$
 \mathbb E[\bar G_{N,q_0}\mid X_0]
   =\prod_{i=1}^3\left(\frac1M\sum_{j=0}^{M-1}
                 e^{-i j q_{0,i}/t}U_i^j\right)(I-R^s)^k f .
$$
The mean of G is zero, so there is no subtraction other than that already made in f. Let rho be the finite-mesh joint spectral measure of f. Conditional Jensen applied to (D17.5) gives
$$
 \int (1-e^{-sE/t})^{2k}
       \prod_{i=1}^3
       \left|\frac1M\sum_{j=0}^{M-1}
                    e^{ij(p_i-q_{0,i}/t)}\right|^2
       d\rho(E,tp)
       \le C_3(C)N^{-3}+o_N(1).
$$
For E>=epsilon and s=ceil(t/epsilon), the first factor is at least (1-e^{-1})^{2k}. Since epsilon<=1 and t>=1, s/t<=2/epsilon. For |tp_i-q_{0,i}|<=epsilon/(2N) each geometric mean has real part at least cos(1)>1/2, because every angle j(p_i-q_{0,i}/t) has modulus <=1. Hence the rho mass of this region is at most C_4(C)N^-3+o_N(1). Apply the bound at epsilon/2 and compare an open neighborhood of the closed target region in (D17.1) with a slightly larger cube at threshold epsilon/2. Taking the limit at each fixed N first and choosing integer N comparable to epsilon/h (for h sufficiently small) proves (D17.1). Larger h uses the norm bound one. The atom at infinite energy is included in the argument by continuous truncations of the factor 1-e^{-sE/t}. The constant does not depend on N, epsilon or q_0; the comparison error may depend on the fixed epsilon,N. A bound on all finite cubes implies the asserted density by covering sets with cubes or by the Lebesgue differentiation theorem.

For q_0=0 this also gives a uniform low spatial momentum estimate relative to a specified positive energy threshold. It prevents planar-uniform modes with nonzero energy and finite momentum from surviving in the reflected vector of a bounded local mark. It does not assert an upper bound on the total spectral mass at E<=epsilon.

## Falsification and remaining physical estimate

A scalar random sign constant throughout spacetime satisfies even diagonal reflection positivity, and its balanced centered local reading has exactly the atom at E=0,p=0. Every temporal difference above vanishes identically. This is a control of the inference outside Wilson theory, and is not asserted to satisfy the short seed at finite volume.

A second control highlights the need for diagonal reflection. Take four independent stationary symmetric sign Markov chains X_j on the integers, j=0,1,2,3, with positive reversible transition having eigenvalues one and r in (0,1). Define F(x)=(sum_j X_j(x_j))/4. This field has the signed-permutation symmetry in law and positive reflection in the coordinate axes (the spectator chains are retained variables). But G=(I-tau_{s e_0})F is invariant under all spatial translations, with positive variance (1-r^s)/8. For a diagonal swap J exchanging 0 and i, the reflected norms of both spatial averages are zero because independent centered chains X_0 and X_i enter. Their cross expectation is positive. This violates (D17.3)'s RP premise, so axial positivity alone cannot justify the estimate.

A massless Euclidean scalar Gaussian with covariance Fourier multiplier |p|^{-2} is invariant under rotations and RP on every plane: Fourier transforming the tangential variables gives the half-space kernel exp(-|p_spatial|(a+b))/(2|p_spatial|) at positive distances a,b. This is an integral of positive rank-one kernels. After smearing with a smooth compactly supported scalar test, its sine is a bounded local reading. The first Gaussian chaos projection of sin(X) is exp(-Var(X)/2) X, with nonzero spectral weight down to E=0 if the test has nonzero integral. Its one-particle energy is E=|p_spatial| and the spectral weight for finite nonzero E has spatial density bounded by C/epsilon on E>=epsilon. The full bounded sine mark also satisfies the estimate by the same reflection argument. The estimate therefore passes a reflection-positive massless control. Independent samples for the opposite arrays or for the factor whose differences are moved by translation invariance would instead erase the information about the true correlation. The replication normalization is sum of weights one per array, with cutoff margin growing linearly in kNs; for fixed k and arbitrary N the cost in reflected norm is explicit in (D17.2)--(D17.3). No product of independent sample labels or unrestricted amplification is taken.

The estimate (D17.4) also cannot be substituted for the concentration hypothesis of [witness15](witness15.md). The latter involves squares and reflected products of time differences. Temporal differences do not telescope through these products. As an exact control mix a global fair bit A in {0,1} with independent fair signs sigma_x at every lattice site, and take F_x=A sigma_x. This is a mixture of independent site fields, each reflection positive in every coordinate or diagonal cut, so the mixed law is reflection positive as well. For disjoint pairs of sites the covariance of G=F-tau_{s e_0}F at different spatial placements vanishes exactly. In contrast E[G^2|A]=2A^2, and at those same disjoint placements the covariance of squares is 4 Var(A^2)=1. Averaging arbitrarily many distinct spatial differences in one sample does not remove this variance of the square. The shared global mixing variable is crucial; independent resampling of it for each placement would fake concentration. This is not a finite passing Wilson seed. It tests the proposed inference from differentiated two-point decay to a fourth-moment concentration statement.

The positive physical gap requires control at small E with P comparable to E (including massless dispersion), and elimination of the joint atom (0,0). The spatial density bound degenerates like epsilon^{-3} there. A new dynamical estimate at a matched scale is necessary, for example a uniform irreducible control of the zero-momentum scalar mean. No such estimate, nontrivial matching, uniqueness of the full physical vacuum or extension to general groups is established. All finite estimates here depend on the previously conditional seed and local comparisons.
