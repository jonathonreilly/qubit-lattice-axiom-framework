# Actual virtual-face insertion: thermal interval cutoff by common-period Hölder, and a massless finite-tube benchmark

16 December 2026 UTC, R23 same-lineage working derivation. Inherited PT20.1, SR22.1–7, SV22.1–7 and MS21.1–5; not independent or formal verification. We remove the *thermal* virtual-interval tail's heat-degeneracy factor without using any continuous-sector lower edge. At second order in mixed fugacity, a fixed finite list of explicit scalar Wilson tube observables remains. A Gaussian control shows exactly when such local thermal-versus-Perron cancellation can occur at physical scale **even when the spectrum is massless**. It also gives a failure of the Gaussian expansion for a genuine curl insertion at full sign-flip strength.

## VT23.1. Single-flipped-face isometry and positive insertions in the true zero-syndrome blocks

Keep n,u>=10, N=n^3, beta large, spatial fugacity z, temporal fugacity eta. Use the decoded-zero compression B_z(eta) and its own top r_z(eta) as in SV22. Let A_mu denote its hard-temporal, spatial-syndrome-zero restriction to true magnetic class mu, with all eight classes retained; A_0 has simple top r and positive normalized psi by SV22.2. The class reference isometry from PT20.1 is valid for any affine class of spatial face bits modulo exact signs, whether its spatial syndrome vanishes or not. For a fixed spatial face f, the two adjacent cubes form s_f=d_s f. The eight affine classes of s_f have representatives sigma_mu+f, where sigma_mu is the closed representative of mu. Each has the same reference mass 2^(-N-2), and absorption of exact signs uses probability Haar in each endpoint. For eta=0 the crossing bit c is flat after absorption, with reference mass 2^(2-2N); combined factor 2^(-3N). For the degree-one crossing word exactly f from class mu to sigma_mu+f, the same absorption also imposes flat c, with exactly that factor. A word f cannot go to a different affine class: the endpoint face words must differ modulo exact cochains by exactly f. The single-face crossing coefficient has no combinatorial multiplier.

Write R_mu,f(x)=exp[-beta (-1)^(sigma_mu)_f Re U_f(x)] and F_mu,f=R_mu,f^2. The representative change sigma_mu -> sigma_mu+f changes the spatial multiplier by F_mu,f. Its square root changes by R_mu,f. The flat crossing, gauge and flat-sign projections are unchanged; R_mu,f commutes with these projections to invariant functions (not generally with the crossing convolution). G depends only on the adjoint record, so it is unchanged by exact sign absorption, and it commutes with R. Thus on the corresponding common continuous invariant function space:
    
    D_mu,f = R_mu,f A_mu R_mu,f,
    V_mu,f = R_mu,f A_mu,                                (VT23.1)
    J_mu,f = A_mu^(1/2) F_mu,f A_mu^(1/2).

D_mu,f is the hard crossing block at spatial fugacity 1, and V_mu,f is the first crossing coefficient into that block, also at spatial fugacity 1. These are exact non-null spectral isometries on each affine class; any remaining redundant bit directions are null under the crossing. The scalar z from each mixed crossing into/out of s_f and z^2 on D_mu,f are as in SV22.4. D_mu,f and J_mu,f are positive compact with equal nonzero spectra including multiplicity (two orders of X*X). No commuting multiplication/convolution approximation has been made.

Let ell=l+1. The trace of the SV22.6 contribution equals
     
    Tr[V_mu,f* D_mu,f^(ell−1) V_mu,f A_mu^(u−ell−1)]
      = Tr[J_mu,f^ell A_mu^(u−ell)]
      = Tr[F_mu,f (A_mu F_mu,f)^(ell−1) A_mu^(u−ell+1)],  (VT23.2)

for 1<=ell<=u−1, by cyclicity and (VT23.1). The last expression is exactly the ordinary periodic A_mu path expectation of the product of F_mu,f on ell consecutive time slices multiplied by Tr A_mu^u. No commutation of F and A has been used. The Perron term SV22.4 divided by r is the series
     
    sum_f sum_(ell>=1) z^(2ell)
      <psi, F_0,f ((A_0/r) F_0,f)^(ell−1) psi>.           (VT23.3)

These are genuine stationary (Perron Doob) path expectations of the same tube products when using A_0. In particular F_0,f=exp[-2 beta Re U_f]; a rare negative plaquette is amplified, so naive small-fluctuation substitution is dangerous.

## VT23.2. Adjacent-pair action cost and common-period thermal tail

For every fixed pair of consecutive primal spatial cubes sharing f, their two signed bad-cube identities imply sum of the five noncentral angles >=pi−theta on each cube, with theta the central face's signed angle. The ten noncentral faces are distinct, including at periods n>=10. Put h(x)=1−cos x. For each group of five angles the cost is >=5 h((pi−theta)/5): Jensen if all are <=pi/2, otherwise one alone costs >=1 while 5h(pi/5)<1. Thus the action of the eleven faces is at least h(theta)+10h((pi−theta)/5). For theta<=pi/2 apply h(x)>=4x²/pi² to both terms to get 4(theta/pi)^2+(8/5)(1−theta/pi)^2 >=8/7. If pi/2<=theta<=2pi/3, the first term is >=1 and the second >=8/45, and for theta>=2pi/3 the first >=3/2. All cases imply a uniform cost sigma=8/7, a quantitative improvement over the single marked cube cost alpha/4 of SR22.6.

On all u slices in the hard-temporal D_mu,f trace both fixed bad cubes must occur, and these eleven-face sets are disjoint between slices. Apply the true simultaneous face-tilt SR22.1 (no marked cubes needed) in the full actual spatial-soft z=1, eta=0 model. With L=min(n,u),

    sum_mu Tr D_mu,f^u / Z_(1,0)(u) <= v_adj,L^u,
    v_adj,L = C beta^(33/4+99/(2L)) exp[−(8/7) beta].      (VT23.4)

The event on the left includes decoder compression; dropping this condition only enlarges the marked-event numerator. Bound is uniform over f, n,u>=10 and uses one actual joint field law rather than independence. Taking u->infinity at fixed n,beta gives norm D_mu,f <= v_adj,n lambda, with lambda the hard-temporal full top (unchanged by z per SR22). Thus q_inf=z² v_adj,n lambda/r <= z² v_adj,n/(1−2delta), with delta the MS21.4 true-zero decoder bound.

At physical exponential scale n=exp(c beta+o(beta)), u=exp(d beta+o(beta)), c,d>0, a common lower fraction of the full z=1 hard temporal trace is

    Tr A_0^u / Z_(1,0)(u) >= p_u
      := (1−u delta) exp[−N v_L^u]/8,                    (VT23.5)

from within-zero decoder retention MS21.4, raw zero-class dominance MS21.3 at z=0, and SR22.4 at eta=0; v_L is the one-cube cost of SR22.1. In particular p_u>=1/16 eventually for these scales. The same A_0 appears at every spatial fugacity, so Tr B_z(0)^u >= p_u Z_(1,0)(u). Do NOT extrapolate (VT23.5) to arbitrarily long u at fixed cutoff. The stationary estimate q_inf instead uses the fixed-cutoff trace-root limit and r/lambda lower bound.

Crucial new step: Schatten Hölder at the **same complete period u** in (VT23.2) gives

    Tr(J_mu,f^ell A_mu^(u−ell))
      <= (Tr D_mu,f^u)^(ell/u) (Tr A_mu^u)^(1−ell/u).

Summing over mu by scalar Hölder and using (VT23.4–5) bounds the exact normalized thermal excursion at length ell, after including z^(2ell), by

    sum_mu z^(2ell) Tr[J_mu,f^ell A_mu^(u−ell)]
       / Tr B_z(0)^u <= q_T^ell,
       q_T=z² v_adj,L p_u^(−1/u).                        (VT23.6)

This is stronger than an estimate employing ||D|| times Tr A^(u−ell), which can be exponentially worse because of the uncontrolled continuous heat ratio. For the stationary excursion, positivity and (VT23.1) show <psi,F psi> <= ||J||/r = ||D||/r (psi is eigenvector of A_0). Apply ||D||^(ell−1) to the remaining factors in (VT23.3); its ell-th summand for a given f is <=q_inf^ell. All tails ell>M have sum <=q_T^(M+1)/(1−q_T) or q_inf^(M+1)/(1−q_inf) for sufficiently large beta. Multiplying by 3Nu and taking any fixed integer M with (M+1)8/7>3c+d makes both errors vanish. No bound on physical-size continuous eigenvalue counts, no independent slabs, and no gap assumed. Unlike the previous fixed-cutoff Perron Neumann tail, this directly bounds the finite-period thermal tail with its true denominator on the same scales.

## VT23.3. Finite-tube reduction of the connected coefficient

At fixed cutoff define the actual second Taylor coefficient C_2=[eta²] log(Tr B_z(eta)^u / r_z(eta)^u). SV22.4–7 applies. At zero temporal fugacity, the sum of all wrong magnetic-class trace in the decoded-zero spatially closed blocks is <= d_L^u Z_(1,0)(u), where d_L=d from SV22.1 (large n), by the every-slice simultaneous decoder mismatch marks. The sum of nonzero spatial-syndrome blocks at z is <=N(z v_L)^u Z_(z,0)(u), since at least one whole vertical line is marked; Z_(z,0)<=Z_(1,0). Thus (Tr B_z(0)^u − Tr A_0^u)/Tr B_z(0)^u <= p_u^(-1)[d_L^u+N(z v_L)^u]. For each of the finitely many ell<=M, F is bounded above by exp(2 beta), so wrong-magnetic-class contributions to thermal trace insertion are bounded by exp(2 beta M) d_L^u / p_u; replacing the denominator by Tr A_0^u similarly costs at most exp(2 beta M) p_u^(-1)[d_L^u+N(zv_L)^u]. SV22.7 bounds both-nonzero-syndrome cycles, relative to Tr B_z(0)^u, by p_u^(-1) C N[(Nu)^2+1](z vhat_L)^u vhat_L², with vhat_L as there, since Tr B_z(0)^u >= p_u Z_(1,0)>=p_u Z_(z,0).

Combining, uniformly z in [0,1] along the stated exponential scales,

    C_2 =
      u sum_f sum_(ell=1)^M z^(2ell)
      [ E_(A_0,u) W_(f,ell) − E_(A_0,infty) W_(f,ell) ] + o(1),
    W_(f,ell)=exp[−2 beta sum_(j=0)^(ell−1) Re U_f(j)].   (VT23.7)

Quantitative error bounded by 3Nu times [q_T^(M+1)/(1−q_T)+q_inf^(M+1)/(1−q_inf)+C M exp(2 beta M) p_u^(-1)(d_L^u+N(zv_L)^u)] plus the both-nonzero loop coefficient bound above. The error goes to zero even when Nu grows faster than exp(2 beta) and the raw pressure change from elementary squares is extensive; no unsigned defect-cost >2 is claimed. This is a genuine truncation estimate, not mere rewriting of the full coefficient: it restricts the comparison to finitely many consecutive local Wilson plaquette tubes of bounded lattice length on the entire exponential window. At the actual finite box, A_0 is the decoded neutral Wilson hard-temporal transfer, not automatically the same stationary expectation as its uncompressed counterpart; keep its own denominator. In the periodic trace the decoder can be removed at relative probability O(u delta), with bounded tube weight exp(2 beta M); that finite-period estimate does not by itself authorize removal in the infinite-period expectation. No uniform Taylor radius in eta is asserted.

## VT23.4. A successful massless cancellation benchmark, and a sharp Gaussian pitfall

Let a real spatial scalar field have periodic n^3 spatial box and positive mass m=n^(-2), Gaussian Euclidean action (1/2)sum over spacetime of nearest-neighbor squared differences plus m² phi². At a fixed edge choose g(t)=phi(x+e_i,t)−phi(x,t); set W_ell=exp(−2 beta ell+sum_(j=0)^(ell−1)g(j)^2). This is the exact quadratic analog of the Wilson tube, not a proof that the sign-flip expansion of a Wilson field can be replaced by this Gaussian measure. Write k for centered spatial Fourier indices, q_i(k)=4 sin²(pi k_i/n), a_k=m²+sum_i q_i, cosh E_k=1+a_k/2. The stationary covariance is
     
    C_infty(s)=(1/N) sum_k q_i(k) exp(−E_k |s|)/(2 sinh E_k).

The finite periodic covariance C_u(s) is its image sum over shifts p u, p integral (all modes massive at finite box). In either case the temporal convolution covariance has Fourier symbol N^(-1)sum_k q_i(k)/(a_k+4 sin²(omega/2)) <=1/3, by equality of the three spatial orientation sums and m>0. This holds for the full time-circle covariance and the infinite-time convolution, hence for every ell-consecutive-time principal matrix with ell<=u in finite period. Thus I−2 C>=I/3 in the ell-dimensional Gaussian determinant. The exact Gaussian positive moment E W_ell=exp(−2 beta ell) det(I−2 C)^(-1/2) is finite, bounded by (sqrt(3) exp(−2 beta))^ell.

Fix 0<t_-<=u/n<=t_+<infinity. For |s|<=u/2, the nonzero time images give absolute covariance difference <=C(t_-) n^(-4). Indeed k=0 drops out, q_i<=C|k|²/n², sinh E_k>=c |k|/n and E_k>=c(1+|k|)/n (sine lower bound on centered indices and bounded a_k). Summing the geometric image tail gives <=C n^(-4) sum_(k!=0) |k| exp(−c t_- |k|); denominator 1−exp(−u E_k) bounded away from zero. This proves the n^-4 uniformly in box, independently of beta, without assuming a Gaussian gap at physical scale. For ell<=u/2, interpolate covariance matrices linearly; I−2C>=I/3 throughout. Derivative of log Gaussian determinant is Tr[(I−2 C)^(-1) Delta C], bounded by 3 ell² C n^-4 (entry maximum controls operator norm by ell times that maximum). Differentiating moment itself gives
     
    |E_u W_ell−E_infty W_ell| <= C(t_-) ell² n^-4
                   (sqrt(3) exp(−2 beta))^ell.           (VT23.8)

For larger ell (up to u−1 and stationary beyond that) use the above unconditional geometric bound, so the sum of tube differences times uN is O(exp(−2 beta)) plus a geometrically tiny tail as u,n→infinity with u/n in the compact aspect window, uniformly z<=1. This works even for n=exp(c beta+o(beta)). The normalized Gaussian heat of this same actual transfer is >=(1−exp(−u E_0))^-1, with E_0≈1/n², diverging for u/n bounded (physical first edge n E_0→0). Thus successful connected cancellation alone is compatible with masslessness; it is only a comparison step. Independent complete Gaussian experiments pay their separate actual normalizers and have multiplicative moments; consecutive observations are correlated exactly by the covariance used above.

Important stronger failure test: for two independent such Gaussian components A_i,A_j (the free gauge-fixed Maxwell curl covariance in spatial directions i,j), replace g by ∇_i A_j−∇_j A_i. Its symbol has q_i+q_j instead of q_i, so the same argument gives operator bound 2/3 and connected n^-4 estimate for a **tamed** exponent exp(t sum g²), t<3/4. At the true sign-flip quadratic exponent t=1 that argument fails for substantive reason: at zero temporal frequency the symbol tends to 2/3 as n→infinity, by symmetry and dominated convergence (mass m→0); the infinite-time limiting symbol is continuous there by the same dominated convergence. The constant unit vector on an interval of ell times has covariance quadratic form equal to its Fejér average of this temporal symbol, tending to 2/3 as ell→infinity. Choose ell fixed but sufficiently large to make the limiting value >1/2. For n→infinity the finite-n stationary matrix entries converge to limiting ones by bounded spatial integrands (or the temporal symbol bound and dominated convergence), and the finite-period entries differ by O(n^-4) at u~n as above. Thus both matrices at that fixed ell eventually have eigenvalue >1/2. The exact moment E exp(sum g²) diverges (one-dimensional Gaussian moment threshold). This is an informative obstruction to importing an untamed Gaussian expansion of the actual sign-flip insertion from perturbative Maxwell theory, not to compact Wilson itself, where F is bounded. The problematic tails are precisely those that need nonperturbative Wilson control. No assertion about gauge fixing of actual compact fields enters the calculation.

## Verification, transferred ideas, next obligation

Check script virtual23.py tests the finite matrix factorization/Schatten bound, exact rational adjacent energy constants, and covariance determinant estimates with scalar and untamed curl comparison. Not proof verification. Proof uses the saved OpenAI primary reading record (reading-openai, pinned d8a83e95f2784780115951f4e26343f0de305676: Euclidean intro 12–118, arithmetic 432–520/2013–2064/6991–7084, adelic 368–459 and simultaneous 683–864, Dedekind 444–512/5813–5876); the common index and compatible weighted comparison motif is precisely realized by positive J/D same-spectrum and simultaneous Schatten loss. Separately Alpöge's original November remark.pdf pp.1,3,4, common-period seesaw/averaging and multiplicity, and December source/index/mirror modules in FN22/R22-REPLAY (M40988, M29208, M71675, M56340, M62381, M98999, M13249, M58923, M87040, M80051). The same-period Hölder exponents are proved here; this is not a theta lift nor a proof of arithmetic height hypotheses. No fresh primary retrieval by this worker; saved source limitations, unofficial mirror byte comparison and Lean replay still open. No independent sampling claim for common-period Hölder powers.

Next actual open estimate: for each of the fixed finite list of tube lengths from VT23.7, show thermal minus actual Perron expectation of W is o((Nu)^−1), or an appropriately summed one-sided version, on matched isotropic boxes. A possible concrete speculative transfer input, suggested by the successful benchmark, is a nonperturbative bound |E_u W−E_infty W| <= C_M beta^p exp(−a beta) n^-4 at u/n in compact intervals, a>0. This is stronger than unsigned marks, weaker than claiming a spectral edge, and not licensed by the arithmetic results or perturbative Gaussian Maxwell at full flip strength. Seek an actual curvature/tube comparison that can handle compact large-fluctuation tails. Must separately continue eta to 1 with uniform remainder or linked excursions and separately obtain the matched continuous construction/gap/unique vacuum. None of these, including the general compact simple group problem, is solved here.
