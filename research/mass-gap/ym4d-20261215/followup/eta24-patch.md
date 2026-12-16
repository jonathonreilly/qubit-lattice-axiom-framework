# Positive deterministic local patch integration in the all-fugacity component collar

16 December 2026 UTC, same-lineage R24 complement to EC24. This replaces the raw sign-flip dependence of the finite-eta component by a bounded positive ratio of finite patch integrals. It applies to the actual full Wilson path and its true constant-zero spatial-hard version at every real fugacity. A temporally restricted integration is exact even in the interior decoded block (large component tail still unproved there). It is a deterministic local integration, not an efficient evaluation of the full physical transfer or a mass-gap proof.

## EP24.1. Exact integrated odds

Keep A, a_A, B(A), E_A/C_A, r_A=z^s eta^q and the canonical absent bits b^0 of EC24.1. Thus b^1=b^0+a_A is the present configuration on the pair orbit. Fix a deterministic finite set E of raw spacetime links, put P(E)={plaquettes whose boundary meets E}, m=|P(E)|, and integrate **only** those links. Choose E to include the four boundary links of every filling face in the full or true constant-zero law: then a_A is contained in P(E), |E|<=4 K², m<=6|E|. Alternatively, to preserve the *entire* decoder G in the actual interior compressed law, choose only the temporal links of the boundaries of filled temporal faces. No spatial slice adjoint link is changed, no requirement of a robust decoder exterior, and every filled temporal face is touched. The untouched filled faces a_ext=a_A minus P(E) are then all spatial. E can be empty if all filling faces are spatial.

On the union E_A or C_A, condition on the outside links and on the orbit of the bits under the involution b->b+a_A. The relative weight of the present orientation contains precisely the spatial/temporal fugacity factor r_A and the exterior untouched action ratio

    S_ext=exp[-2 beta sum_(f in a_ext) (-1)^(b^0_f) Re U_f].

All other exterior face factors, probability reference weights and cube penalties agree. The two local integrals are

    I_i = integral_(SU2^E) exp[-beta H_i(U)] dU_E,
    H_i(U) = sum_(f in P(E)) h_f^(b^i),   i=0,1.

Here all untouched links are held fixed; Haar is probability Haar. Integrating the two positive orbit weights gives the exact conditional expectation

    g_A^E = 1_(E_A union C_A) R_E/(1+R_E),
    R_E = r_A S_ext I_1/I_0.                                 (EP24.1)

Indeed the conditional measure of (orbit orientation, selected links) on the union consists of just those two continuous integrals with their stated relative weights. Outside the union define g_A^E=0. In the decoded path with temporal-only E the G indicators are constant under both the bit and link operations, so the same conditional measure calculation applies with the compressed normalizer. In the full constant-zero RL21.1 law all selected bits are temporal and the spatial fixed signs are respected. If a forbidden fugacity is zero use zero collar for the forbidden component. For actual stationary laws take the fixed-positive-fugacity, fixed-cutoff simple-top periodic limit for these bounded cylinder functions, as in EC24. No relative-cutoff trace denominator changes in (EP24.1).

These are genuine local gauge- and lift-invariant ratios: gauge transformations of outside links can be extended to corresponding transformations of integrated variables and preserve probability Haar and signed actions; center sign relabeling transforms b^i consistently. If E includes every filling face's boundary, S_ext=1. The elementary dual square is the one-link special case of this operation (choose one boundary link); I_i=exp(-6 beta) Z(beta|S_i|), with S_1=S_0-2a, Z(t)=int exp(t Re v) dv. Its probability is r_A Z(beta|S_1|)/[Z(beta|S_0|)+r_A Z(beta|S_1|)], on the pair union, rather than the potentially large RC23 hard-background ratio.

For every bounded test invariant under bit-pairing and measurable in the outside links, E_Q[H 1_C_A]=E_Q[H g_A^E]. Also g_A^E is the conditional expectation of EC24's g_A under the smaller information (orbit plus outside links), hence Var(g_A^E)<=Var(g_A). When the unions P(E_i) ∪ a_(A_i) are pairwise disjoint between patches and their syndrome neighborhoods are pairwise disjoint, the common conditional law factors jointly over their orientation/selected-link pairs (all weights involving them separate). The corresponding joint product identity EC24.4 now holds for g_A^E as well. It gives mixed cumulants on distinct separated shapes, not unconditional independence. For overlaps the actual common finite patch can instead be summed jointly without a product assertion.

## EP24.2. Positive cubature: fixed finite-patch exponential error with polynomial-in-beta evaluation count

For any precision exponent L>0 and fixed K, the exact I_i satisfy exp(-2m beta)<=I_i<=1 (all h in [0,2]). Their integrands are exponentials of a real polynomial H_i of total degree at most 4 in the quaternion coordinates (all exterior coefficients fixed, no gauge fixing needed). Truncate exp(-x) at degree k for x=beta H_i in [0,2m beta]. Lagrange remainder is at most (2m beta)^(k+1)/(k+1)! <= (2em beta/(k+1))^(k+1); choose k=ceil(C_(K,L) beta) so this is <=exp[-(L+2m+1)beta]. Thus a polynomial of coordinate degree at most 4k uniformly approximates each positive integrand. The dependence of the outside fields, bits and fugacities does not affect this degree bound.

There is an explicit positive probability cubature exact on all quaternion polynomials to degree 4k. Haar on S³ is the normalized standard Gaussian vector in R^4. Its signs are independent fair signs, and its squared coordinates are obtained by independent sticks t_1,t_2,t_3 with Beta(1/2,3/2), Beta(1/2,1), Beta(1/2,1/2) laws: the first three coordinates squared are t_j prod_(l<j)(1-t_l), the fourth is prod_(l<=3)(1-t_l). This follows by the gamma densities of the squared Gaussians and successive total/ratio changes of variables. Average over all sixteen signs so only even monomials remain; each then is a polynomial of degree <=2k in each t_j. Use (k+1)-node Gaussian quadrature for each of the three positive Beta measures, exact up to degree 2k+1. For completeness this ordinary Gaussian rule exists by using the roots of the degree-(k+1) orthogonal polynomial: all roots are simple interior (otherwise multiply the sign-changing factors to contradict orthogonality). Divide a polynomial of degree <=2k+1 by that polynomial, then interpolate its remainder at the roots. The weights integrate the Lagrange cardinals and are positive since each weight also integrates its cardinal's square. They sum to one. Hence this cubature has <=16(k+1)^3 points per link, positive weights, and exactness at the needed degree. Tensor the rules for the independent probability Haar integration variables of this fixed patch, not for physical field samples. Total number of positive integrand evaluations is <=[16(k+1)^3]^|E|.

Evaluate the true exponential at these nodes, not the possibly signed Taylor polynomial. Exactness on the polynomial plus positivity bounds the difference of integral and cubature by twice the uniform polynomial error. Since I_i >=exp(-2m beta), relative error <=exp(-L beta) for beta>=2. This is an exact-arithmetic positive quadrature theorem; the bound counts evaluations and does not claim finite precision costs for arbitrary real input exteriors or an efficient construction when K grows. At fixed K (chosen after c,d), the evaluation count is polynomial in beta, with potentially very large K-dependent exponent. Neither the number of actual random periodic samples nor cost of sampling each exact field law is included.

To integrate the error in fugacity, I_1/I_0<=exp(2m beta) and S_ext<=exp(2 |a_ext| beta). The approximate odds Rhat and true R_E have relative difference <=4exp(-L beta) for large beta, whenever r_A>0. For probabilities,

    |Rhat/(1+Rhat)-R_E/(1+R_E)|
      = |Rhat-R_E| / [(1+Rhat)(1+R_E)]
      <= 4 eta^q exp[-(L-2m-2|a_ext|) beta].

For any L0>0 choose L> L0+2m+2|a_ext| (uniform in shapes of size <K, since m and |a_ext| bounded by K). This yields <=eta^q exp(-L0 beta) after increasing the cutoff threshold. At r_A=0 both are zero. Consequently the integrated finite-eta formula EC24.8 retains an absolutely vanishing error multiplied by Nu when L0>3c+d, with actual finite-period and Perron normalizers unchanged. This is deterministic local summation escaping signed-history multiplication **only for fixed finite collars**; it supplies no cheap IR multiplicity lift.

## EP24.3. A weighted local transport estimate and its limit

For fixed orbit label and union event, compare outside links U,V via paths in SU(2), after any consistent gauge alignment. Let b^0 be the same signed-bit record (lift relabeling allowed). Let d_e=||U_e-V_e||_F/sqrt(2)= Euclidean quaternion chord. For a plaquette, telescoping its product along links and using unit quaternion multiplication isometric gives |Re U_f-Re V_f|<=sum of d_e over changed boundary links (also inverse preserves distance). Thus |H_i(U_E,U)-H_i(U_E,V)|<=6 sum_(e outside incident P(E)) d_e, uniformly in integrated links. Since probability integrals preserve the pointwise multiplicative comparison, |log I_i(U)-log I_i(V)| has that same bound times beta. The external ratio has the corresponding log bound 12 beta sum_(e touching a_ext) d_e. In all, with a fixed finite outer neighborhood L_A of those links,

    |log R_E(U)-log R_E(V)| <= 24 beta sum_(e in L_A) d_e =: Delta.

For positive r_A this yields

    |g_A^E(U)-g_A^E(V)| <= min(g_A^E(U),g_A^E(V)) (exp(Delta)-1),

on the union event (both zero off it), by the log ratio and logistic formula; if r_A=0 both zero. This retains the activation factor rather than a naked O(beta) Lipschitz bound. In any actual coupling of the two local exterior/orbit marginal laws with same labels on a selected matched event, this inequality bounds the collar difference by the weighted local transport cost on that event plus E[(g_A^E(U)+g_A^E(V)) 1_mismatch] on the rest. It is an exact sufficient dynamical target but no such thermal/Perron coupling with inverse physical-volume precision has been constructed. Ordinary same-geometry gauge concentration at scale beta^-1/2 does not meet that bound. The massless and AL22 controls in EC24 survive this deterministic integration unchanged, and one cannot substitute a bound on the polynomial evaluation cost for the physical correlation estimate.

Verification: [finite diagnostic](eta24-patch.py) checks explicit normalized positive sphere cubature moments and the actual one-link Wilson Bessel partition ratios (including vanishing eta and near zero staple norm), and weighted log-odds perturbation. Same-lineage, no analytic theorem proved by computation. Reuse distinct OpenAI and Alpöge reading records in EC24; this is a concrete fixed-local compatible positive summation and not an arithmetic transfer or independent-sample multiplier. The unresolved decoded interior tail and the matching/physical lower spectral edge remain as in EC24.
