# Single-layer cube incidence gives a better exponential rate for the softened kinetic law

R21 complement to replica21/RL21 and replica21-global/RG21. Same-lineage working argument on the actual spatial-code-constrained soft crossing model, conditional on RL21.1 (hence H17.1 etc.). This improves the *exponent* of all one-layer defect probability and kinetic entropy/transport estimates, not just a polynomial or local-volume term. No physical heat bound is inferred by itself.

Fix a single temporal crossing layer j to j+1 of the original time axis 0. Let A be any deterministic set of its mixed cube defects (cube types 0ij), and F(A) the union of their boundary faces. Each such cube has two purely spatial faces, one at each endpoint slice, and four temporal faces in the layer. A spatial face is in at most **one** selected mixed cube in this layer: its extruded cube along time is unique (the preceding/extrusion-other-side cube is in the preceding layer). Each temporal face is in at most four selected cubes (two adjacent cubes for each of the other two spatial axes). Hence for any configuration with every c in A bad,

    sum_{f in F(A)} h_f^b >= sum_{c in A} [sum_two_spatial h_f^b + (1/4) sum_four_temporal h_f^b]. (REn21.1)

Let h(theta)=1-cos(theta) on [0,pi], theta the signed effective plaquette angle. Each bad cube has sum of six angles >=pi by the central sign cube identity and geodesic triangle inequality. Write theta_i for its four temporal angles and delta_j for its two spatial angles. Set a=(sin(pi/4))/4=1/(4sqrt(2)). The tangent at pi/4 is a GLOBAL supporting affine lower bound for h on [0,pi]: on [0,pi/2] this is convexity; on [pi/2,pi] the difference from the tangent is concave, hence no smaller than the smaller of its endpoint values. At pi/2 the difference is nonnegative by convexity; at pi it is 1+sqrt(2)/2-3pi sqrt(2)/8>0. For instance pi<22/7 and sqrt(2)<10/7 suffice for this strict inequality (or square positive bounds directly). Therefore

    (1/4) sum_i h(theta_i) >= h(pi/4)+a(sum_i theta_i-pi) >= h(pi/4)-a(sum_j delta_j).

The minimum of h(delta)-a delta on [0,pi] occurs at delta_*=arcsin(a): the derivative sin(delta)-a changes from negative to positive there, then positive to negative at pi-delta_*; endpoint values are 0 and 2-a*pi>0, so the negative interior local minimum is global. Thus uniformly over all bad cube holonomies the weighted expression in REn21.1 is at least

    gamma = 1-1/sqrt(2) + 2[1-sqrt(1-a²)-a arcsin(a)] > 1/4.                    (REn21.2)

For an elementary rigorous lower comparison, on 0<=delta<=pi/2 use h(delta)>=4 delta²/pi² (sin(delta/2)/(delta/2) decreases there; evaluate at pi/4). Hence h(delta)-a delta>=-a² pi²/16. On pi/2<=delta<=pi the expression is >=1-a*pi>0. It follows gamma>=1-1/sqrt(2)-pi²/256>1/4, e.g. use 1/sqrt(2)<71/100 and pi²<10. This proof handles all angles including nearly -identity. Numerically gamma is about 0.26156 (not a needed constant). The bound is a geometric relaxation, not a claim of sharp attainable local Wilson action.

Combine REn21.1-2, |F(A)|<=6|A|, and the exact normalized tilt RL21.1 with S=F(A): on the event all selected cubes are bad, its tilt costs at least exp(beta gamma |A|) eta^-|A|. Therefore

    P(A all bad within one layer) <= (eta v_new)^|A|,
    v_new=C beta^(9/2+63/(2L)) exp(-gamma beta), L=min(n,P).                    (REn21.3)

This is uniform 0<eta<=1, n>=5, P>=4, beta>=2, with absolute constants. RL21.2's previous rate alpha/4=(6-3sqrt(3))/4 applies when marks are in arbitrary layers; REn21.3 is stronger specifically for one layer, exactly the geometry used by all RL21.3-6 and RG21.1-4 estimates. The component rooting and independent-replica colored union counting use only one layer per experiment. They therefore hold verbatim with v_new (and constants enlarged for geometric sums) in place of v. For the stationary word law pass P->infinity at fixed n,beta,eta as in RL/RG, obtaining v_new_{beta,n}. Endpoint eta=0 passes by the same fixed-cutoff continuous limit, eta=1 is directly point mass parity. In particular any deterministic region R has log(1+chi²)<=C |R|(1-eta²) v_new^8, and actual thermal versus Perron full kinetic Hamming discrepancy

    W1 <= C N sqrt(1-eta²) beta^(18+126/min(n,u)) exp(-4 gamma beta).            (REn21.4)

Here 4 gamma>1, improving even the hard-end exponential factor exp[-(6-3sqrt(3))beta] of HE20.3, though with a slightly worse finite-short-period polynomial. There is an additional direct scalar improvement uniformly through ALL softening, not just the D20.6 hard window. Apply RL21.3 with one marked face, now with v_new: P(f in w)<=(eta v_new)^4. Thus E_{P,eta}|w|<=3N(eta v_new)^4, including the actual Perron insertion limit with L=n. The exact SE20 derivative identity at each fixed cutoff is partial_lambda log M_lambda(u) = -u[E_{u,eta}|w|-E_{infty,eta}|w|], with lambda=-log eta. Both expectations are nonnegative, so the absolute difference is at most the larger one. Hence

    |partial_lambda log M_lambda(u)| <= C u N (eta v_new_{beta,min(n,u)})^4.

Integrate from the hard endpoint lambda=infinity, using fixed-cutoff transfer continuity and integral_lambda^infinity exp(-4s) ds=eta^4/4. The soft endpoint follows by continuity (eta=1, lambda=0). This gives

    |log(M_lambda(u)/M_infty(u))| <= C uN (eta v_new)^4.                           (REn21.5)

This *improves the previous SE20.1 scalar bound exponentially* since gamma>alpha/4 (uniformly L>=4 in the large-beta limit, even allowing the extra polynomial factor). Nonetheless the extensive uN remains, still too expensive at the hypothetical physical exponential spatial/temporal sizes, and no inverse-volume cancellation of the true thermal/Perron difference is proved. No matched continuum construction or continuous heat seed; a trivial-parity massless tensor factor still passes these bounds.

A finite [diagnostic](replica21-energy.py) checks the single-layer incidence, global tangent/minimum and explicit strict improvement arithmetic. The lower-energy geometric step needs no arithmetic tensor or theta theorem; downstream exact normalization and independent replication are as in replica21-global, with source readings and limitations unchanged. Next: exploit geometry of each *actual* marked component (minimum length four may have many unique outer faces, allowing stronger costs than the worst degree-four incidence), and tackle continuous-background connected temporal residual after vacuum subtraction, not merely local defect rarity. General compact-simple-group extension not claimed.
