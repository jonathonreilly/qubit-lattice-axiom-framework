# Equal-half-arc marginalized sewing: exact second moment, bounded spectral-moment reading

R25, 16 December 2026 UTC, same-lineage GPT-6.2 working deduction. This attacks the extensive likelihood cost of [LS24](lift24-seam.md): retaining both opposite endpoints and integrating the **complete equal half-arcs** in each circle exactly abolishes the extensive second-moment cost at bounded actual heat. There is an even better bounded estimator. Together with normalized moving-endpoint transport [LT24](lift24-thermo.md) this gives a finite-cutoff moment-based certificate with polynomial conditional query price, without a Perron oracle. It still requires exact independent equilibrated circles and hidden conditional bridges, and there is no new unconditional physical margin or continuum construction.

## L25.1. The complete marginal, with the actual Wilson normalization

Use n>=4, N=n^3, beta>0, integer s>=2, m>=2, the positive gauge-averaged isotropic Wilson transfer T of L24. Set A=T^s, M=Tr A^2, C=A^2/M (on the original spatial Haar space, unitarily equivalent to L24's normalized Gram). Write c_j for the ordered eigenvalues of C (vacuum j=0), c_0=1/B_s, B_s=Tr(T/||T||)^(2s), and p_m=Tr C^m. The same argument works for the commuting flat-neutral projected transfer T Pi, using its positive kernel, projected circle and projected heat, not substituting that sector for all sectors.

Take m independently generated complete 2s Wilson circles, each including its spatial slices at opposite times 0 and s. Retain only X_i,Y_i at those times. By time reflection and exact transfer composition their joint law on one circle is

    J(dx dy)=A(x,y)^2 dx dy/M.

Here dx,dy are probability spatial Haar. Thus the law P_0 on the m opposite pairs has density M^(-m) prod_i A(x_i,y_i)^2. The fully sewn 2sm circle, after integrating all hidden variables in each of its 2m half-arcs, has density

    dP_1 = [prod_i A(x_i,y_i) A(x_i,y_(i+1))]/Tr A^(2m) prod_i dx_i dy_i.

Indices i are cyclic; orientation reversal gives the same partition. This follows by arranging the cycle x_i--y_(i+1)--x_(i+1) and using symmetry of A, no approximation or replica independence under P_1. These two common marginals occur in the original Wilson graph comparison: cut each circle at times 0 and s, sew one half-arc of each to the next circle, and keep its other half-arc unaltered. At the level of LS24 raw graph, relabel the closing arcs to regard the first endpoint as x, last as y; keeping the middle slice as well as the initial slice produces precisely the above alternating cycle after gluing. All temporal links and hidden intermediate spatial states in every half-arc are integrated, not just the original gauge-seam links. Define the strictly positive complete-marginal ratio

    W=prod_i A(X_i,Y_(i+1))/A(X_i,Y_i).

Then, exactly,

    E_0 W=p_m,
    dP_1/dP_0=W/p_m,
    E_0 W^2=1.                                                (L25.1)

The first is the transfer trace identity. For the third, square W and cancel all diagonal A factors against the density P_0; the remaining integral is M^(-m) prod_i A(x_i,y_(i+1))^2. It is exactly one by the Haar-coordinate permutation of y's. Hence the complete-marginal D_2(P_1||P_0)=-2 log p_m <=2m log B_s; the raw unbiased W's relative variance on K independent groups is (p_m^(-2)-1)/K. This removes the extensive lower bound of LS24 *only after* full half-arc marginalization. In particular the logarithmic gauge cost mN log beta in LS24.5 cannot hold for this marginalized comparison at a bounded actual B_s. No assertion that taking a shorter seam collar suffices.

## L25.2. A bounded calibrated reading, improving the second moment itself

Introduce an independent uniform bit epsilon=+/-1 choosing the forward or backward cyclic permutation of y's, and define W_epsilon accordingly. Let z=(x_1,y_1,...,x_m,y_m,epsilon), P the joint law with this bit. The transformation tau permuting y labels in direction epsilon and flipping epsilon is an involution preserving reference Haar times counting measure. Its density satisfies p(tau z)/p(z)=W_epsilon(z)^2, and W(tau z)=1/W(z). This applies also for m=2, when the permutations coincide. Define

    F=2W/(1+W^2) = sech(log W),  0<F<=1.

Since F(tau z)=F(z), the coordinate change gives E_P W^2 F=E_P F, while pointwise (1+W^2)F=2W. Consequently

    E_P F=p_m,  Var_P F<=p_m(1-p_m).                         (L25.2)

Both orientations have the same p_m, so random orientation does not change the target. This also identifies p_m as the Hellinger affinity between P and its involuted probability law Q: dQ/dP=W^2; the normalized sewn law is the normalized geometric mean of P,Q, not Q itself. F is the symmetric bounded reading for this exact common-period comparison. K groups now have relative variance <=(p_m^(-1)-1)/K <=(B_s^m-1)/K. In particular no extreme pointwise W value forces an extreme output.

For 0<delta<1, the sample average of exact F on K groups satisfies

    Pr(|mean F-p_m|>delta p_m) <=2 exp(-K p_m delta^2/3).
                                                               (L25.3)

For completeness, e^(tF)<=1+F(e^t-1) for real t by convexity on [0,1]; multiply iid mgf bounds, optimize t for the two tails, and use the elementary Bernoulli Chernoff inequalities for 0<delta<1. Thus if an actual bound B>=B_s is supplied, K>=ceil(3 B^m delta^(-2) log(2/gamma)) controls failure by gamma. Each group contains m complete independent periods; arcs, spatial links, permutations and multiple conditioned values inside it are not independent replicas. Shared endpoint observations between different groups are not counted as independent.

This is an exact probability statement for the cutoff, not a deterministic proof or a gap estimate from positivity alone. It improves L24's full Gram readout if only a few power sums are needed; for many high moments B^m is expensive even with oracle access.

## L25.3. Controlled evaluation, no small-partition denominator separately

Write A(x,y)=v(x)v(y) a_s(x,y) with v the endpoint spatial half-weight and a_s the hidden arc integral. The endpoint v factors cancel from W exactly. For each permuted pair fix the first endpoint X_i and transport the second from Y_i to Y_(i+epsilon). As in LT24 choose product SU(2) geodesics of individual speed <=pi, using deterministic antipodal conventions. Only the last temporal faces in the half-arc change after the endpoint half-weight is removed. The derivative D_i(t) of hidden Wilson defect sum satisfies |D_i(t)|<=3 pi N pointwise. Differentiating the finite compact Haar integral gives

    L=log W= -beta sum_i int_0^1 E_{X_i,Y_i(t);s,beta} D_i(t) dt.

The expectation is exactly normalized at the queried endpoint and original beta. Conditional on the given group choose i uniform, t uniform, then draw one independently equilibrated **complete hidden fixed-endpoint half-arc** under that probability law. The read Y=-m beta D_i(t) has E Y=L, |Y|<=3 pi m beta N. For J readings, independently conditional on the group,

    Pr(|mean Y-L|>eta | group)
       <=2 exp[-J eta^2/(18 pi^2 m^2 beta^2 N^2)].

Thus J=ceil(18 pi^2 m^2 beta^2 N^2 eta^(-2) log(2K/gamma)) suffices for simultaneous errors <=eta on all K groups with failure <=gamma. Since the derivative of log sech is -tanh, absolute value <=1,

    e^(-eta) F <= Ftilde=sech(mean Y) <= e^eta F.

On both concentration events Ftilde averaged over K groups controls p_m via the interval

    [ e^(-eta) mean Ftilde/(1+delta),
      e^eta mean Ftilde/(1-delta)].

No claim that Ftilde is unbiased. K m independent complete-circle draws and K J conditional bridge draws are required; each bridge has O(Ns) links, a read uses 3N last-face derivatives, and each query chooses a fresh i,t. For fixed m,B,delta,eta and failure tolerance, these are polynomial counts in beta,N,s, not the exponential microscopic relative-variance cost of LS24. Projected version uses a genuine normalized twisted mixture bridge with its twist label drawn according to normalized mixture weights (exact endpoint actions cancel as before). This does **not** supply a mixing theorem for exact independent bridges or independent circle generation. As LT24.3 proves, recursive independent rejection starting from hidden Haar can itself cost exponentially in Ns. Full bridge sampling remains an actual unresolved premise.

For a raw permutation on all hidden variables rather than complete integration, the Hellinger affinity has the extra conditional factor: with endpoint marginal densities p_E,q_E, it is int sqrt(p_E q_E) A(P(.|E),Q(.|E)) dE. By Cauchy--Schwarz the last factor <=1, with equality precisely if the hidden conditional laws agree almost everywhere under the overlap. Therefore simply evaluating the raw swapped graph and applying sech to its log likelihood is not this estimator. The vanished cost is not free; integrating complete half-arcs, or a genuinely efficient normalized oracle for their ratios, does the work.

## L25.4. Two-power-sum finite-cutoff certificate

For c_0>=c_1>=...>=0, sum c_j=1, let r_m=p_(m+1)/p_m. Then 0<r_m<=c_0 by the weighted average identity, and

    c_1/c_0 <= (p_m/r_m^m-1)^(1/m).                         (L25.4)

Indeed c_1^m<=p_m-c_0^m<=p_m-r_m^m; divide by c_0^m>=r_m^m. The bound includes zeros and does not assume degeneracy a priori. Given valid intervals [L_m,U_m] and [L_(m+1),U_(m+1)] from independent batches, set r_*=L_(m+1)/U_m>0; if U_m <= (1+q^m) r_*^m for q in (0,1), then c_1/c_0<=q. At physical time 2sa this certifies the cutoff edge at least -log q/(2sa) (infinite if c_1=0). Both traces use the same original 2s period and coupling; there is no unmatched ratio of independent estimates of Perron free energies.

Conversely, suppose B_s<=B and the actual c_1/c_0<=q'<q. Put u_m=sum_(j>=1)(c_j/c_0)^m. Then u_m<=(B-1)(q')^(m-1)=U and

    p_m/r_m^m=(1+u_m)^(m+1)/(1+u_(m+1))^m <=(1+U)^(m+1).

Choose integer m>=2 with (1+U)^(m+1)<=1+q^m/4, possible for fixed B,q',q (also if q'=0). If the intervals lie within relative delta' of their true moments, upper p_m/r_*^m grows by at most (1+delta')^(m+1)/(1-delta')^m <= exp((3m+1)delta') for delta'<=1/2. Take delta'<=q^m/[16(3m+1)] to keep the enlarged result <=1+q^m, using e^x<=1+2x at x<=1/16. The intervals in L25.3 have this property on the concentration events when eta=delta=delta'/16 or smaller, from e^(2eta)(1+delta)/(1-delta)<=exp(2eta+3delta)<=1+delta' and the reciprocal bound. Therefore bounded heat plus a strict physical margin imply a finite successful moment reading at a controlled number of independent oracle calls; no eigenvector-density or landmark reconstruction is required. The sufficient cost can be very large in B and shrinking margin. Missing actual uniform B and margin remain missing.

## L25.5. Falsifiers and the next dynamical estimate

Equal lengths are essential to the universal second moment. For two replicas of an unequal split A=T^r, D=T^t, ordinary joint density A(x,y)D(x,y)/Tr T^(r+t), the same swap ratio W does not have denominator cancelled by squaring. For the symmetric stochastic two-label T=[[1-e,e],[e,1-e]], r=1 and t=ceil(1/e), the event x_1=0,y_1=1,x_2=1,y_2=0 contributes

    ((T^t)_(0,1)/Tr T^(1+t))^2 (1-e)^4/e^2

to E W^2, diverging for e->0 since (T^t)_(0,1)->(1-exp(-2))/2 and Tr T^(1+t)<=2. This is an exact transfer control, not an SU(2) dynamics estimate. A short arbitrary collar substituted for a full common half-period does not inherit L25.1/L25.2.

For the long-wave massless oscillator of L24 at box side L_box, energy spacing omega=2pi/L_box, set rho=exp(-2sa omega). Then c_j=(1-rho)rho^j and p_m=(1-rho)^m/(1-rho^m). All equal-arc readings above are valid for its positive bridge. At fixed time 2sa, rho->1 and B_s=1/(1-rho) diverges; at 2sa proportional to L_box the heat and every fixed-m relative oracle cost are constant, but the physical edge is omega->0. The even restriction replaces omega by 2omega and behaves identically. A uniform estimator cost at growing physical period is thus not a mass certificate. L24's hidden-label example still excludes obtaining all arc ratios from unstructured ordinary common-time endpoint samples alone, and no new efficient bridge sampler is claimed.

At m=2 the log swap is the *rectangle difference* of the two-endpoint log hidden integral, so pure one-endpoint terms cancel. For s>=2 choose any two product geodesics x(t) and y(v) between the two endpoint sets. Let D_x,D_y denote the initial and final temporal-face derivatives of the hidden action after dropping endpoint halves. They involve disjoint face sets, so mixed derivative of the action is zero (even when s=2 and some hidden variables are shared). Differentiating the same normalized hidden bridge twice yields the exact identity

    log W = - beta^2 int_0^1 int_0^1 Cov_{x(t),y(v);s,beta}(D_x,D_y) dt dv.
                                                               (L25.5)

The sign is from the crossed minus uncrossed corners. This holds on the ordinary, unprojected bridge even for arbitrary endpoint fields; no positivity of the covariance is presumed. It also specifies a new actual target: bound the averaged integrated connected boundary covariance restricted to geodesics arising from independent opposite-pair endpoints. A bound E[min(1,|log W|^2)]<=eps implies p_2>=1-eps because 1-sech l<=min(1,l^2/2). The latter inequality follows by integrating |(sech)'|<=|l| from zero. Since p_2<=c_0, if eps<1/2 this yields c_1/c_0<=eps/(1-eps). That is a strong sufficient target for given s, not yet an estimate. Direct LT24 derivative bounds only give |log W|<=6pi beta N (and the absolute covariance bound gives at best O(beta^2 N^2)), so no small eps. Sampling the two endpoint path bridges independently is not justified by their different geometry; covariance is in the same true bridge. Two independent conditional bridges at the same (t,v) give unbiased covariance via one-half the product of derivative differences, but do not prove its cancellation.

## Source scope and exact reading locations

Separate November Alpöge [remark](https://alpo.ge/remark.pdf), reread extracted p.1 lines 22--31, p.3 lines 101--109 and 138--151, and p.4 lines 168--205. Items 8--10 place the iterated theta lift multiplicity and divisibility/level cost; item 12 holds the Bessel period fixed through the seesaw; items 14--16 calculate cost then add cross-character averaging and approximate orthogonality. Here the common equal half-period is essential to the exact cancellation of the endpoint-marginal variance, but it creates no new low-energy multiplicity and uses no theta correspondence, arithmetic integrality or divisibility theorem.

For distinct December Alpöge--Anonymous--Claude release, read [MIT source](https://math.mit.edu/~drew/alpoge-anon-claude/source/index.html) lines 0--18 and [project-zeros status](https://math.mit.edu/~drew/alpoge-anon-claude/project-zeros/index.html) lines 0--22 again. They report the received tarball pin, separate checks and targets including ERH, not a physics result. In the separately identified unofficial [mirror at e4d4ff2f](https://github.com/Deicyde/alpoge-dec14/tree/e4d4ff2f8631c051f6ddfc27bb8e47996bd4ff92/Arithmetic/project-zeros/src/P), fetched M98999.lean (blob 4ebc7d5f84305c431adc18a51106ebcdcfe8f32a, entire file, w979540), M17011.lean (blob 5a21f87ac03baea0b807030f0a8e2c92e81e9e9b, entire file, w518355/w075831) and M71675.lean (blob 17978c7f119069beeeb15e2cd3bb55b966b69e0d, entire file, w354439/w327258/w782170/w937835). The first module begins with normalized share nonnegativity and sum bounds, takes a displaced scale x' under w536640, splits a finite prime set at floor Z, pays a tail proportional X/Z and a displacement proportional (X-x')/x', then bounds both using eps=x^(-delta), Z>=X^2 and x'>=X(1-eps). The final error is (C+36 log 4)eps. M17011 proves the displacement bound through the cubic clipped profile difference and an envelope g(v)<=log(4) exp(v), then integrates the exponential tail. M71675 explicitly requires several quantified field hypotheses, rational approximation and simultaneous norm/prime-place control, rather than a profile alone. The equal-period bounded F here likewise keeps scale/displacement errors explicit via log-Lipschitz sech, but does not apply an arithmetic statement. No official tarball byte-identity comparison or Lean replay was done. Reuse L24's full M56340/M62381 reading and earlier reading-alpoge; the two releases and the separate OpenAI tensor route are not equated.

Numerical [diagnostic](lift25.py) checks exact finite transfer moment, Rao--Blackwellized D2, bounded swap reading, unequal-arc failure, moment certificates and massless price. Same-lineage only, no formal standing. The independent bridge simulator, actual L25.5 Wilson cancellation/physical margin, nontrivial matched continuum OS construction, unique continuum vacuum and strictly positive lower edge remain unresolved even for SU(2). General compact simple groups are separate.
