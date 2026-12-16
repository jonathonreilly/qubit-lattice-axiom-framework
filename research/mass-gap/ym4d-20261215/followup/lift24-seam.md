# An actual common-period cyclic seam estimator, and its unavoidable normalized cost

R24 same-lineage OpenAI GPT-6.2 follow-up to [L24](lift24.md) and [LT24](lift24-thermo.md), 16 December 2026 UTC. We can avoid *all* fixed-endpoint bridge or density queries for the spectral moments of the true normalized Gram by a cyclic gluing on independent complete circles. The resulting raw importance estimator has a rigorously large relative variance. We give both a general covariance-cost bound and a stronger gauge-orbit comparison conditional on the earlier ordinary D19.1.

## LS24.1. Exact connected moment already on the actual Wilson law

Take n>=4, N=n^3, beta>0, integer u=2s>=4 and m>=2. Use the same actual gauge-averaged transfer T as L24. Take m independent full periodic Wilson configurations of temporal period u and spatial side n, including their temporal links, with product law P0. Each uses labels (i,j,x) with i read modulo m (replica), j=0,...,u-1 (time), x the spatial vertex. Rewire just the closing temporal links from layer (i,u-1) to layer (i+1,0) rather than (i,0), keeping their raw link values, and keep every other edge and its value. The resulting graph with plaquettes is exactly the ordinary Wilson torus of temporal period mu after reindexing. The changes in the action are restricted to the 3mN closing temporal faces; all spatial faces are unchanged. Write H0 and H1 for the original and sewn sums of unit Wilson face defects on this common raw probability-Haar product space, and P1 for the normalized sewn law. Then

    W=exp[-beta(H1-H0)],
    E0 W = Tr T^(mu)/(Tr T^u)^m = Tr C^m,
    dP1/dP0 = W/E0 W,                                      (LS24.1)

where C is L24's trace-one positive Gram operator T^u/Tr T^u up to the stated conjugacy. This is exact even for a gapless finite-volume transfer. Any transfer scalar convention cancels since both total temporal volumes equal mu. Equivalently condition on the initial spatial slices x_i of the independent circles: the closing seam ratio on circle i has conditional mean A(x_i,x_(i+1))/A(x_i,x_i), and their product has mean prod_i g(x_i,x_(i+1)) (all diagonal square-root factors telescope) with g from LT24.1 on the same period. Each complete circle is an independent draw; no additional conditional bridge samples are used. The output can be positive and known to lie in [exp(-6 beta mN),exp(6 beta mN)], since each changed face defect lies in [0,2]. To estimate Tr C^m by this unbiased raw importance reading, the relative variance of K independent *groups of m circles* is exactly

    [exp(D_2(P1||P0))-1]/K.                                (LS24.2)

This connects the desired spectral moments to one genuine normalized comparison, not an estimate of separate Perron tops.

## LS24.2. Unconditional extensive cost by mixed seam variance

Set P_t proportional to exp(-beta[(1-t) H0+t H1]) for 0<=t<=1. Its one-link conditional is an SU(2) quaternion vMF law with resultant norm <=6 beta: each of H0,H1 contains at most six unit staples through that link, and a convex combination preserves the bound. For this law its covariance dominates c/(1+beta)^2 times I_4, and its covariance trace >=c/(1+beta); these are the elementary vMF bounds proved in [MC23.1](curvature23-mask.md) (no ordinary moment premise). Fix a candidate spatial link e on the last slice of any replica and write v for its opposite spatial link on the first slice of the **same** replica in the original seam face. All m replicas are distinct, so the derivative action F=H1-H0 depending on e is an affine function -U_e dot B with B the difference of the two closing staples at that link. The opposite link v occurs exactly once in B, as a real orthogonal quaternion transform of v, and is absent from the other staple because the sewing goes to a different replica. Period u>=4 excludes any duplicate same-endpoint face. Thus, conditioning separately on the complement of v in the *same* law P_t, the centered vector variance of B is at least c/(1+beta), hence E_t |B|^2>=c/(1+beta). This does not require any relation among the other staples.

Color the 3mN candidate last-slice spatial links by the conflict of belonging to one common face of either H0 or H1. At most 12 incident faces, each meeting at most three other links, give degree <=36. One class contains at least 3mN/37 candidates. Conditional on their common complement the selected link law factors and their F contributions are additive; the vMF covariance lower bound and the preceding opposite-link variation yield

    Var_t F >= c mN/(1+beta)^3, all 0<=t<=1.                (LS24.3)

Every use of an exterior expectation is in this same Gibbs law with exact normalization. If f(t)=log int exp(-beta(H0+tF)), then f''(t)=beta^2 Var_t F. The midpoint-affinity identity and the Holder comparison in MC23.2 now give

    min(D_2(P1||P0),D_2(P0||P1)), -2 log A(P0,P1)
            >= c mN beta^2/(1+beta)^3.                     (LS24.4)

In particular even without earlier marked-event premises the plain cyclic seam estimator pays at least exp(c mN/beta) relative second moment for beta>=1. No physical edge follows.

## LS24.3. Gauge mismatch: stronger cost proportional to mN log beta

Assume ordinary [D19.1](defect19.md) on four-tori of all side lengths >=4 at beta>=2. It applies to P1 because its sewn graph is an ordinary Wilson torus; n_min>=4, so the deletion multiplier is at most C beta^(15/8) per marked face. Improve LS24.4 to

    min(D_2(P1||P0),D_2(P0||P1)), -2 log A(P0,P1)
            >= c mN log beta                                (LS24.5)

for all absolute sufficiently large beta uniformly n>=4,u>=4,m>=2.

Choose an independent set I of replica labels in the m-cycle (size >=m/3 by maximal independent set and maximum degree two, including m=2). On each chosen replica first slice choose an independent set V of spatial vertices (size >=N/7 by degree six). For each v in V and i in I select the NEW seam face on the preceding replica i-1, whose first-slice spatial link is the coordinate-1 outgoing link at v in replica i. Its other spatial endpoint is not in V. There are J=|I||V|>=mN/21 distinct selected faces. Under P0 perform independent Haar gauge rotations at exactly the chosen vertices of the first slices of chosen replicas. This operation leaves the full original law unchanged. In a selected **new** seam plaquette, exactly one transformed spatial-link endpoint contributes its chosen gauge rotation, since its other spatial vertex is unchosen and its closing temporal links are in unchosen replica i-1. The last-slice spatial link is untouched. Thus its new plaquette product after gauge rotation is an arbitrary fixed left and right quaternion translate (or inverse) of the single Haar element at (i,0,v). Conditional on any original raw configuration, the J distinct new products after these independent gauge rotations are exactly iid Haar. By original-law gauge invariance their untransformed products under P0 have the same joint law. This is gauge averaging on one product of complete circles, not an assertion that the underlying interacting face fields are generally independent.

Let delta=beta^(-1/2). For Haar on S^3, h=1-Re U has small-defect density bounded by C sqrt(h) (angle density is proportional to sin^2(theta), h=1-cos(theta)). Hence the P0 probability of h<=delta is p<=C beta^(-3/4) for each selected NEW face. Let E be the event that at least J/2 of them have h<=delta. A binomial union bound and exact independence give

    P0(E) <= 2^J p^(J/2).

Under P1 all the same selected products are ordinary Wilson face products at their sewn positions. For any deterministic subset of j of them, drop the full chosen face actions only after paying their event cost. D19.1 gives the simultaneous estimate P1(all j defects >delta) <= [C beta^(15/8) exp(-sqrt(beta))]^j, not independence. Thus with q=C beta^(15/8) exp(-sqrt(beta))<1,

    P1(E^c) <= 2^J q^(J/2).

Ceilings for odd J only improve these bounds. Splitting the true normalized Hellinger integral over E and E^c and applying Cauchy-Schwarz gives A(P0,P1)<=sqrt(P0(E))+sqrt(P1(E^c)). For beta sufficiently large this is <=exp(-c J log beta), absorbing 2 since J>=1 and both p,q tend to zero with logarithmic rates at least a positive multiple of log beta. Holder yields LS24.5.

Hence irrespective of the actual spectral moment being estimated, averaging the direct unbiased W over K independent batches requires K >= const [exp(c mN log beta)-1] for fixed relative RMS accuracy; this is not repaired by using all m full circles as one replica or by reducing trace normalization. At a bounded actual heat B_s an elementary upper cost is D_2<=6 beta mN+m log B_s: W^2<=exp(6 beta mN) W, E W=Tr C^m>=B_s^(-m). No claim about all estimators or conditional/connected seam reweightings.

The massless oscillator in L24 has exactly the trace-moment identity (LS24.1) in its path law even while gap vanishes; it does not satisfy the SU(2)-specific gauge mismatch proof. Conversely that proof supplies a cost of raw rewiring, not a positive lower bound on the physical spectrum. A normalized overlap estimate after integrating redundant seam gauge rotations and retaining collective actual IR correlations could escape LS24.5; the next obligation is to bound this marginalized sewn/parallel comparison, not unnormalized raw swap weights. LT24 provides a different endpoint-query approach but still needs its conditional bridge oracle. Source scope: separate November Alpöge remark and December M56340/M62381 complete proof steps as in L24; the common-period cyclic gluing and actual price above use only Wilson action and Haar geometry. No number-theoretic result is imported. [Diagnostic](lift24-seam.py) checks sewn graph moment identity on an exact finite rotor transfer, link-star coloring and majority/Hellinger algebra; same-lineage only.
