# The large-cutoff Wilson singleton score has a conditional Gaussian law

R21 matching worker, 16 December 2026 UTC. Companion to [matching21](matching21.md), same-lineage working calculation under the same inherited elementary and rectangular moment estimates. The **actual** score Y=lambda D_h H (not an injected Gaussian field) is conditionally nearly Gaussian at every localization radius R, including exponential scales. No ordinary mean or susceptibility saturation is needed for this assertion. The field reading X=Y+A additionally has a Gaussian-convolution comparison against the residual A. This is one fixed real color at one plaquette; mixed-color Hessians require separate work.

Use the deterministic seam-avoiding grid and definitions of QW21.1--2. Put p=P_pp=1/2, a=a_R=||Pq-dh||²<=CR^-4, v=||dh||²=p+a. The proofs of QW21.9 and QW21.10 separately give

    E|ℒY-v| + E|ℒX-p| <= C lambda^-2 log(2lambda).

Therefore E|ℒA+a| has the same bound. These bounds are on the actual ordinary law and constants are independent of R (the upper L margin still applies). Write d_lambda=C lambda^-2 log(2lambda), and let G_v be an auxiliary real normal comparison of variance v, not a Wilson reading. E denotes the sigma field of inactive links as in QW21.7. Let ||.||_TV denote the signed-measure norm sup_{|f|<=1}|int f d(mu-nu)| (no 1/2).

**QC21.1** Uniform actual conditional score law:

    E || Law(Y|E) - N(0,v) ||_TV <= C d_lambda.

The expectation is over the true exterior. It does not require each conditional density to be close at every boundary condition. In particular a score has a nondegenerate local Gaussian readout even with a huge Green support. Such a score itself is not a local matched observable; its support here grows with R.

**QC21.2** For bounded Lipschitz phi:R->R, |phi|<=1 and Lip(phi)<=M, define g_v(a')=E_G phi(G_v+a'). Then

    || E[phi(X)|E] - E[g_v(A)|E] ||_1 <= C[(1+M)d_lambda + M a] .

Thus this conditional reading has a comparison to the Gaussian convolution of the actual residual law. For Y with any bounded continuous phi, |phi|<=1, and any bounded Lipschitz psi of A with |psi|<=1 and Lip(psi)<=M,

    || E[phi(Y) psi(A)|E] - E_G phi(G_v) E[psi(A)|E] ||_1
                             <= C[(1+M)d_lambda + M a].

These compare weighted tests and retain actual normalizing measure. At R,lambda->infinity, Y and the residual A therefore have conditional approximate factorization for those tests, regardless of the magnitude of the residual. Applying QW21.4 additionally to force the residual to zero requires the inherited ordinary mean energy estimate, which is not needed for QC21.1--2.

## Elementary scalar Stein proof

For a real bounded continuous function phi(y,a'), |phi|<=1, with uniformly M-Lipschitz dependence on a', write m(a')=E_G phi(G_v,a') and solve the scalar normal Stein equation

    v d_y f(y,a') - y f(y,a') = phi(y,a') - m(a')
    f(y,a') = v^-1 exp(y²/(2v)) int_{-infty}^y
                    [phi(z,a')-m(a')] exp(-z²/(2v)) dz.

For y>0 the same integral can use minus the upper tail by Gaussian centering, and for y<0 use the lower tail. The Mills bound |y| int_{|y|}^infty exp(-u²/(2v)) du <= v exp(-y²/(2v)) gives ||y f||_infty<=2 and ||d_y f||_infty<=4/v. The bound ||f||_infty<=C/sqrt(v) follows by the same tail inequality for |y|>=sqrt(v) and the total Gaussian integral otherwise. Applying that estimate to differences in a' gives Lip_{a'} f<=CM/sqrt(v). Since v>=p=1/2 and bounded above by a constant, all constants are uniform.

First take smooth phi in both variables, with the boundedness and Lipschitz conditions. Apply the exact conditional Ward identity E[Y W|E]=E[ℒ W|E] with W=f(Y,A). Both X,Y,A are finite-cutoff smooth bounded functions on a finite product of compact groups (the bounds need not be cutoff-uniform). Chain rule and the Stein equation yield exactly

    E[phi(Y,A)-m(A)|E]
       = E[(v-ℒY) (d_y f)(Y,A) - (ℒA)(d_a f)(Y,A) |E].

Thus its L1 norm is bounded by C(d_lambda+M(d_lambda+a)). Smooth approximation by convolution preserves sup and Lipschitz constants and converges pointwise for continuous phi. Dominated convergence at each fixed cutoff, and again for the normal comparison, proves the inequality for bounded continuous tests uniformly Lipschitz in the second variable. This proves QC21.2 by using phi(y+a'), and the stated two-test comparison by phi(y)psi(a').

For QC21.1 use M=0 and arbitrary phi in a countable family of unit-bounded continuous piecewise-linear tests on R, with rational breakpoints and values and constant tails. Such tests are dense for evaluating the total variation norm of any difference of finite probability measures (first approximate on a compact interval by a bounded continuous test using regularity, then polygonal approximation, and enlarge the interval to make the tail mass small). Include both signs. Given any finite number of tests, select an E-measurable index attaining the largest conditional difference (ties resolved deterministically). Each conditional Ward identity is valid also after multiplying by the indicator of that selected index, since it depends only on inactive links. Sum across the disjoint selections: the error is charged once, bounded by C E|v-ℒY|. Taking a monotonically growing list proves the expected conditional total variation bound; there is no factor equal to the number of tests. For a general measurable marginal test one can equivalently use regularity at each cutoff and continuous approximation; this statement is not simultaneous TV in the pair (Y,A) where tests may have uncontrolled dependence on the residual.

For a characteristic-function diagnostic, the same identity gives for fixed s and t

    d_t Psi(t,s) = (-v t+a s) Psi(t,s)
                 + E[(-t (ℒY-v)-s(ℒA+a)) exp(i[tY+sA]) | E],
    Psi(t,s)=E[exp(i[tY+sA]) | E].

This is an exact differential equation with inhomogeneous term bounded in L1 by C(|t|+|s|)d_lambda. In particular the Gaussian characteristic exponent and residual derivative come from the actual Hessian, not from an independence ansatz. The Stein argument above avoids frequency truncation and signed kernel growth for Lipschitz comparisons.

## Limits and falsification controls

In the exact-form Maxwell control, Y=<dh,F>, A=<Pq-dh,F>, so Var(Y)=v, Cov(Y,A)=-a (since <Pq,dh>=p), and Var(A)=a. The derivative of A in the direction h equals -a exactly. The Gaussian conditional Ward identity holds for exterior curvature tests outside the active links, so Y's conditional law is precisely N(0,v) and the residual/test-factorization error tends to zero as R->infinity. At finite R, Y and A are *not* independent: the cross term -a is necessary. Their sum has variance v+a-2a=p; assuming independence at finite cutoff would give p+2a. The massless physical action-square control in action14 remains valid. These tests distinguish independent comparison noise from independently sampling the Wilson field: independent Wilson configurations in two slots would erase the physical connected correlation. Products of k genuinely independent copies of a bounded comparison law cost at most k times the probability-measure variation errors by telescoping; no such amplification is implied by k overlapping localized scores on one field. The score Y uses field-dependent compactly supported variations and generally is not a physical positive-time mark of fixed physical size.

The useful next question is a simultaneous low-frequency multi-score operator estimate where the diagonal Hessian accuracy survives off-diagonal frames and controls the coherent residual A for physical smearing. Even an exact product Gaussian law of finitely many scores would not by itself identify a local interacting continuum or its spectral edge. No number-theoretic premise is used; exact normalization and residual-law comparison are the finite Wilson operation motivated by the separate source records listed in matching21. Same-lineage/source-record limitations remain. [Finite diagnostics](matching21-char.py) test normal marginal/cross moments and Stein integrating factor; they are not a proof of the physical problem.
