# BR27P: exact parity-constraint auxiliary swap instead of all-edge clusters

R27 supplementary same-lineage working result for ordinary Wilson SU(2). Uses BR27's normalized two independent complete circles and optional deterministic forest gauge. Improves the algebraic form of the admissible nonlinear transport; no global rank or gap estimate.

For the ordered quaternion link pair at each oriented face slot let A=(u^1+u^2)/2, B=(u^1-u^2)/2 (use linear quaternion conjugation for inverse slots). Flipping any link pair fixes A and changes sign of its B. Expanding the two replica plaquette traces and adding cancels every odd term. Exactly,

    w_p = exp[-2 beta + 2 beta Re(prod A)] prod_(S even, nonempty) exp(J_(p,S)),
    J_(p,S)=2 beta Re(prod C_i), C_i=B_i if i in S, A_i otherwise,

products in plaquette order, with |S|=2 or 4; fixed tree links have B=0. The first factor and |J| are invariant under arbitrary link flips. Split each factor independently as

    exp(J)=exp(-|J|)+[exp(J)-exp(-|J|)].

Sum all binary marks to recover the exact original two-circle partition. Given actual fields, mark active with probability 1-exp(-|J|-J), which vanishes if J<=0. An active row imposes a homogeneous parity constraint sum_(e in S) b_e=0 mod 2 on an additional flip mask b. Indeed its positive active factor is unchanged if the sign of J stays fixed; inactive factors are always unchanged. Choose, based only on the marks, the lexicographically first solution to the binary linear equations with b=0 on time 0 spatial variables and b=1 on time s spatial variables, if it exists; otherwise choose zero. This is a normalized, reference-Haar-preserving involution, realizing the endpoint swap on all feasible samples. BR27.2/3 hold with d the actual probability of the **infeasible** system, not a cluster-spanning probability. An active four-edge row allows any even partial flip, including patterns forbidden by an all-edge cluster. This is not claimed to dominate BR27's different mark law. The feasibility computation is polynomial finite binary elimination (at most 7 rows per plaquette). True complete samples and normalizer costs remain the same as BR27.

In BR27.3's actual deterministic forest chart, all internal spatial and mixed non-seam face slots have h(u'_e)<=m sum filling h, m<=3R. S19.3 implies (E h_f²)^(1/2)<=C/beta uniformly: integrate the uniform tail Ke^(-beta t/2) or use the exponential moment. By Minkowski, ||h(u'_e)||_L2<=C R²/beta. Since ||B_e||²<=h(u'^1_e)+h(u'^2_e), E||B_e||^4<=C R^4/beta². Conditional on actual fields the four-slot active mark probability is <=2|J4|<=4 beta prod ||B_i||; Hölder thus gives unconditional

    P(active four-body row on an internal non-seam face) <= min(1,C R^4/beta).

No independence of slots or native faces. A tree slot gives probability exactly zero. In contrast pair-row activation bound from Cauchy only gives O(R²), so no small parameter for the two-body network and no global control on interblock/seam rows. A union over exponential volumes cannot discard all four-body rows using this local estimate. The new obligation is actual parity feasibility (rather than requiring every four-body active support to be a connected cluster), with rare and massless controls of BR27 still applying. Finite identity/partial-flip diagnostics below, no independent/formal verification.
