# R22: a true single-link slice comparison with staple-dependent exponential cost

OpenAI Codex R22 alternative worker, 16 December 2026 UTC. Follow-up to [CF22](alternative22.md), retaining the actual isotropic SU(2) transfer and stationary Perron law there. This derives control of individual-link conditional variation by the **true** transfer Dirichlet, with a local activation exponent around 1/2 on typical weak-field staples, rather than a crude all-link density comparison. It neither bounds the global stationary heatbath gap nor closes continuum matching. The use of actual plaquette moments to control atypical staples is conditional on H17.3.

## VS22.1: exact mixture with common direction, conditional on every spatial exterior

For one spatial link e let u=x_e, z=x_{-e}. Quaternion SU(2) is the round unit S^3 in R^4. Since each of the four spatial plaquettes containing e uses this link once, its real trace is a real linear form in u of unit norm, including the case of inverse orientation (quaternion multiplication by fixed surrounding factors is an orthogonal map, and taking the inverse on S^3 is a linear conjugation). Their sum is a(z) dot u with staple vector a of length A<=4. Thus M(x)^2=e^{-beta H_s(x)} is a constant in z times exp(beta a dot u). Write psi=M phi. The exact Perron identity r phi=M K psi, K the crossing convolution of CF22, gives
```
pi_z(u) proportional to exp(beta a dot u) [ int exp(beta u dot v) nu_z(dv) ]^2,
```
where nu_z is a probability on S^3 obtained as the marginal y_e=v of density proportional to psi(y) prod_{j≠e} exp[-beta h(z_j y_j^{-1})] on the whole neighboring slice. It is independent of u, but generally not Haar. The scalar r has canceled only because the actual same Perron equation was used. Expanding the square, pi_z is a positive mixture of von Mises--Fisher laws
```
mu_b(du)=exp(beta (a+b) dot u) du / Z(beta(a+b)),
        b=v+v', |b|<=2, Z(R)=int exp(R dot u) du.             (VS22.1)
```
The mixing weights of (v,v') are nu_z(dv)nu_z(dv') Z(beta(a+v+v')) normalized by their integral; they are **not independent** with respect to these final weights. The two actual crossing rows are independent only conditional on the common actual full center slice, by the Markov path law, not as independent complete fields. This distinction is needed for (VS22.1).

For every a choose u_*=a/A when A>0 and any unit vector otherwise. Put
```
d(A) = { 4-2A  if 0<=A<=1,
           2/A   if 1<=A<=4 }.                               (VS22.2)
```
All possible b obey
```
|a+b|-(a+b) dot u_* <= d(A).
```
For A=0 this follows from |b|<=2. For A>0 set t=b dot u_*, t in [-2,2]. At fixed t the left side is at most sqrt(A^2+2At+4)-A-t, attained at maximal transverse length sqrt(4-t^2). For A<=1 the function decreases on this interval (or use the one-sided derivative at A=1,t=-2), so its maximum is 4-2A. For A>=1 its maximum occurs at t=-2/A (with the endpoint at A=1), giving 2/A. At A=2 and t=-2 the square root vanishes; the estimate follows by continuity or an explicit comparison to the interior maximum. Thus (VS22.2) is a global exact maximization, including extreme staples.

On the cap geodesic radius delta=1/(1+beta) about u_*, (a+b) dot (u-u_*) >=-6 delta. Since Z(R)<=exp(|R|), **every** component density relative to Haar is at least exp[-beta d(A)-6] on the same cap. The Haar probability of that cap is bounded below by an absolute c delta^3, by its radial sin^2(theta) density and delta<=1. All component laws dominate the same cap probability law kappa times the mass
```
epsilon >= c (1+beta)^(-3) exp[-beta d(A)].                    (VS22.3)
```
Absorb exp(-6) into c. This directly uses a common cap and avoids squaring a Hellinger estimate; it is stronger than pairwise overlap via the Jensen-norm deficit. No comparison of actual different Perron tops is made.

## VS22.2: rigorous single-coordinate equilibrium Poincare

Each von Mises--Fisher component has a Poincare constant <=pi^2 on the unit round S^3, uniformly in its resultant R. In polar theta around R (arbitrary axis if R=0), the radial density is proportional to exp(|R|cos(theta)) sin^2(theta) on (0,pi), and the angular S^2 is uniform. The radial density is increasing up to one mode theta_0 and decreasing thereafter: on theta<=pi/2 the derivative sign is that of 2 cos(theta)-|R| sin^2(theta), monotone through zero, and after pi/2 it is nonpositive. For any smooth scalar function F(theta), integrate (F(theta)-F(theta_0))^2 using Cauchy--Schwarz on the segment from theta_0 to theta. For theta>=theta_0, the decreasing density p satisfies int_s^pi p(theta)dtheta <= pi p(s); interchange the integrals to bound this side by pi^2 int_{theta_0}^pi |F'|^2 p. The increasing side is the same with reversed interval. Since variance is bounded above by the squared deviation from any constant, the radial Poincare follows. The variance decomposition into radial and angular parts applies this bound to the angular average; its radial derivative cost is bounded by Jensen. The angular sphere's constant is 1/2 (first nonzero spherical Laplace eigenvalue 2 on unit S^2), and its energy sin(theta)^(-2)|grad_{S^2} f|^2 is included in the S^3 energy. This proves the stated pi^2 bound.

Let m_b be the component mean of f, m_* its common cap mean under kappa. Dominance (VS22.3) implies |m_b-m_*|^2 <= Var_mu_b(f)/epsilon. Therefore the variance relative to pi_z is at most the deviation from m_*, at most (1+epsilon^{-1}) times the average component variance. Consequently, for **every** z and every smooth f in that coordinate, and by closure also its Sobolev domain,
```
Var_pi_z(f) <= C (1+beta)^3 exp[beta d(|a(z)|)] E_pi_z |grad_e f|^2.
                                                               (VS22.4)
```
This is a genuine conditional Poincare of one link with the actual normalized stationary boundary. It is not a Poincare estimate on the entire spatial slice. In particular penalization by d(a)=4 is allowed on low-staple exteriors; even the high-staple bound does not give a global one without an additional conditional-update mixing theorem.

## VS22.3: transfer compares to true one-link heatbath variation, at the same staple price

Choose a smooth radial left-step proposal on S^3, supported in geodesic radius delta=1/(1+beta), inversion-symmetric, with probability density k_delta of its increment. We can choose it to satisfy integral |grad k_delta|^2/k_delta <= C delta^{-2}: e.g. square a fixed smooth nonzero radial bump of radius one, rescale in geodesic distance with support strictly below the cut radius, normalize its square, and use cap-volume comparison. The integral is four times the squared derivative norm of the normalized bump; if it vanishes at its support edge the quotient is interpreted as zero there. At each exterior use the accepted proposal in (CF22.5).

For the true pair as a function of u at fixed y,z, the factor M(x)phi(x) is, up to constants, exp(beta a dot u) times one nu_z-integral of exp(beta u dot v), by the Perron equation above; the extra crossing factor in q is exp(beta u dot y_e). Thus the logarithmic derivative norm along the link of q(x,y) is pointwise at most beta(4+1+1)=6beta, uniformly in y,z,u. For each local step of length delta, q(Ax,y)/q(x,y)>=exp(-6), so the acceptance (CF22.5) is pointwise >=exp(-6). This uses the smaller O(beta^{-1}) radius to secure a pointwise comparison, instead of the larger O(beta^{-1/2}) average acceptance of CF22.7. It does not multiply a local penalty over the full spatial volume.

For L2(pi_z) function f, let F(u)=int k_delta(vu^{-1}) f(v) dv be its local smoothing using Haar and symmetric proposal. Jensen and the pointwise acceptance lower bound give
```
E_pi_z |f-F|^2 <= 2 e^6 E_acc,z(f),
E_pi_z |grad F|^2 <= C delta^(-2) E_acc,z(f).
```
For the second bound, differentiate the normalized smoothing kernel, subtract f(u) inside since its integrated derivative is zero, and Cauchy--Schwarz with kernel mass and |grad k_delta|^2/k_delta. Invariant metric assures the derivative integral same in every row; the gradient vector version is bounded by the full sum of three derivative energies, already charged in C. Integrate and use the accepted Dirichlet. Fixed-cutoff pi_z has positive smooth density on compact S^3, hence all L2(pi_z) functions are also L2(Haar) and smoothing is justified. The inequality for variance of sum and (VS22.4) now give a true conditional stochastic comparison:
```
Var_pi_z(f) <= C (1+beta)^5 exp[beta d(|a(z)|)] E_acc,z(f).    (VS22.5)
```
Finally apply (CF22.6), integrating over z. For each particular spatial link e, for every f in L2(pi) (with no boundedness assumption),
```
E_pi[ exp(-beta d(|a(x_-e)|)) Var_pi(f|x_-e) ]
       <= C (1+beta)^5 <f,(I-P)f>_pi.                        (VS22.6)
```
The left side means the expectation of the conditional variance and the staple weight over the stationary exterior. The same constants are uniform in n,beta and e. Averaging (not summing without a cost) across all e preserves the inequality.

The weak-field moment H17.3 of [heat17](heat17.md) gives for beta>=2, at the actual stationary cutoff,
```
Pr_pi(|a|<4-delta0) <= 4 C exp(-beta delta0/8), 0<delta0<3.
```
Indeed |a|>=a dot u=4-sum_{p contains e} h_p; if the sum exceeds delta0, at least one h_p>delta0/4. The projected Wilson stationary expectation of each plaquette function equals that of pi, by the common invariant simple top and taking fixed-cutoff period to infinity; apply H17.3 for all periods. This probability statement does not hold for every prescribed conditional exterior; the latter was handled exactly above. For a normalized neutral eigenfunction with eigenvalue lambda and on its good-staple exteriors, (VS22.6) gives
```
E_pi[1_{|a|>=4-delta0} Var_pi(f|x_-e)]
      <= C (1+beta)^5 exp[2 beta/(4-delta0)] (1-lambda).       (VS22.7)
```
For a trajectory with 1-lambda<=exp(-c beta) with c>2/(4-delta0), the good-staple conditional variance tends to zero for each link. For a uniformly bounded centered mark (not necessarily eigen) add at most its squared oscillation times the displayed bad-staple probability to extend to its total single-link conditional variance. For arbitrary normalized eigenfunctions one must not discard bad exteriors without additional uniform integrability. This local dynamical estimate at the explicit exponent 2/(4-delta0) tending to 1/2 uses actual conditional update geometry; it is not just a scalar defect moment. It remains insufficient to show that a collective slow neutral eigenstate is constant. A sum over E links in (VS22.6) would cost E, and the expectation on good exteriors does not ensure all links good in an exponential box.

## Controls, scope, sources

At beta=0 the stationary links are independent Haar; the vMF/polar and smoothing inequalities are consistent with the product reference and compare one-link motion only. To see why a volume-free conclusion does not follow from one-link comparison even with uniformly good local conditionals, take the periodic nearest-neighbor **massless Gaussian** mean-zero free field. A linear Fourier mode of momentum 2pi/n has stationary variance of order n^2 in unit-amplitude Fourier normalization for a Laplacian precision; conditional single-site Gaussian variance is O(1), and a unit-L2 global linear mode's single-coordinate variation is of order 1/(number of sites times n^2). More explicitly, on the mean-zero subspace one should use pair updates preserving the zero sum, or take an arbitrarily small positive infrared regulator and then send it to zero. Even with uniform single-site conditional Poincare on the regulated model, its global stationary Poincare degenerates with the low Fourier momentum. This is the stationary analogue of the CF22 massless even-oscillator check; one-link comparison and rarity of bad exteriors are compatible with genuinely slow long waves. No Gaussian claim is substituted into Wilson.

The next concrete obstacle is a **joint** conditional-update comparison where relevant collective degrees of freedom are bounded without an E factor, or a new geometric control of the stationary neutral low modes. (VS22.7) can be used to scope those modes' sensitivity on ordinary strong staples, not to assert a gap. The isotropic four-dimensional matched construction and general compact-simple-group problem remain open. Source record and normalization/replication scope as in CF22: the simultaneous common cap of actual component measures charges its exponential overlap explicitly, not tensor rank or arithmetic height; actual normalization weights the two endpoint copies by Z(R), so replacing them by unweighted independent Wilson draws is invalid. The distinct saved OpenAI and Alpöge primary/mirror records were reused, no new arithmetic theorem or independent verification. [Finite diagnostic](alternative22-staples.py) checks the exact staple maximization, shared cap density bound, vMF mixture and derivative/variance identities, and a regulated Gaussian one-site/global control. Same-lineage working derivation.
