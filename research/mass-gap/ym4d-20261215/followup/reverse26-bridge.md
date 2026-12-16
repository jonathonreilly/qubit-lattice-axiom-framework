# Exact successful hidden-bridge transport in the gapless Gaussian control

R26 supplementary control to RQ26.11. Deterministic whole-path orthogonal rotations fail with UV price, but the same Gaussian example admits a collective, normalized bridge-dependent surgery with no such price. This is a concrete calculation of the cancellation to seek in Wilson, not a Wilson estimate.

For one real spatial mode of stiffness q>0 set E=arcosh(1+q/2). On an arc of length s with endpoints x,y, the interior conditional mean solves

    (2+q) m_t - m_(t-1) - m_(t+1)=0,
    m_0=x, m_s=y,
    m_t(x,y) = [sinh((s-t)E)x + sinh(tE)y]/sinh(sE).

The conditional covariance is the inverse of the same positive tridiagonal Hessian (2+q) on the diagonal, -1 on adjacent entries, with Dirichlet endpoints. It is independent of x,y. Given x,y the two complementary arcs have independent centered residuals, because the periodic quadratic action splits into the arcs when their common endpoint values are fixed. This is true for each of the two independent circles and does not replace either full circle by independent time samples.

Now use two independently sampled true circles and swap their antipodal y coordinates. On each of the four interior arcs replace its path by itself plus m(new endpoints)-m(old endpoints), with the correct arc orientation (x to y or y to x). The transformation is triangular in endpoint/residual coordinates, Lebesgue-volume preserving (absolute Jacobian 1), and an involution. It preserves the actual normalized conditional residual law exactly on each arc at its new endpoints. In particular if P is the normalized true whole-path law and Q its pushforward by this transport, then Q's endpoint law is the crossed one and Q(arc paths | endpoints)=P(arc paths | endpoints). By exact relative entropy disintegration,

    D(P||Q)=D(P_end||Q_end)=2(I_plus+I_minus)
            = 2/sinh²(s E) 

for one scalar mode. Sum over independent real modes. There is no extra conditional sampling cost in this Gaussian transport once two true full circles have been generated and the mode transform and mean shifts evaluated; at s comparable to n the total remains uniformly bounded (zero spatial mode removed), in contrast to RQ26.11.

This endpoint-dependent surgery exposes the missing interacting input rather than assuming it. For actual Wilson W, if an involutive reference-preserving bridge-dependent surgery with crossed endpoint law Q_end were available, the exact disintegration formula would be

    D(P||Q)=2(I_plus+I_minus)
              + E_P_end D(P(hidden arcs | endpoints)||Q(hidden arcs | endpoints)).

The target is an upper bound on the full transported KL uniform in microscopic cutoffs, not merely making the nonnegative conditional term vanish. Matching conditionals alone only yields the endpoint quantity on both sides of this formula and is circular. A transport between nonlinear target bridge laws could match conditionals by construction without giving any control of its path log likelihood ratio. In the Gaussian example, evaluating the action shift gives the endpoint expression exactly because stationary harmonic profiles are orthogonal to Dirichlet residuals and the Hessian is endpoint-independent; neither feature is established for Wilson. A nonlinear analog would have to control genuine action/Jacobian cancellation, including rare bridges and their endpoint-dependent Hessians. A rare two-phase control (LP25.4) retains divergent endpoint KL even if hidden paths are exactly matched, so merely integrating or coupling hidden arcs never defeats rare sectors with bounded heat.

The same-lineage matrix diagnostic reverse26-bridge.py constructs the explicit full-path linear transport without using endpoint entropy to define its KL: computes the transformed precision and the Gaussian trace/logdet formula independently, and compares with the endpoint expression. It also evaluates the genuine normalized rare transfer entropy using log arithmetic. No formal or independent verification and no continuum result.

## Remove the residual O(log beta) pure-gauge seam charge

The upper spanning-tree integral in RQ26.4 has power c_beta^(N-1), rather than c_beta^N. Match this exactly in the lower bound: select any fixed spatial root v_0 and integrate a_(v_0)=a over its full Haar sphere; for every other v restrict a_v to the ball of geodesic radius beta^-1/2 about that same a. The product conditional Haar probability is at least (c beta^-3/2)^(N-1). For any endpoint-gauges x',y', on this event use unit chord triangle and conjugation invariance,

    |1 - x_e'^(-1) a_v y'_e a_w^-1|
      <= |1-x'_e| + |1-y'_e| + 2 beta^-1/2.

The arbitrary common a disappears from the y'_e chord by conjugation. Squaring and summing gives beta times crossed action at most C N + C beta sum_e(h(x'_e)+h(y'_e)). Thus

    log K_W(x,y) >= -log 8 -(3/2)(N-1)log beta
                            - C N - C beta sum_e(h(x'_e)+h(y'_e)).

As before omit the neutral factor 8 in the ordinary case. All endpoints and gauges are otherwise arbitrary. With the RQ26.7 soft gauge and same one-slice actual marginals, this replaces RQ26.9 with C N exp(C sqrt(log beta)) and exactly removes its residual O(log beta) from RQ26.10. It remains extensive, so the gap conclusion does not change.
