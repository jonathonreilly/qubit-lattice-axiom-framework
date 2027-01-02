# Finite-subgroup test of the 2D -> 4D comparison (written before any run)

Statement under test (CD_c): for every closed subgroup G of SU(2), if the 2D nearest-neighbour G x G chiral model with
weight exp(b (1/2) tr(g_x^-1 g_y)), b = c*beta, has exponential decay, then 4D lattice gauge theory with group G and weight
exp(beta (1/2) tr U_p) has an area law.

Necessary condition: c >= R(G) := beta_c^{2D}(G) / beta_c^{4D}(G), where beta_c is the end of the disordered (2D) or
confining (4D) phase.

Useful window for the crux: c < 1.283 (present tolerance 3/2), c < 1.71 (tolerance 2, an O(a^2)-improved comparison).

Decision rule, fixed now:
- R(G) > 1.30 for some G in {Q8, 2T, 2O, 2I}: the route is dead at tolerance 3/2.
- R(G) > 1.72 for some G: dead also at tolerance 2.
- otherwise: survives this test. A pass proves nothing.

Method (floating-point Monte Carlo, a guide only). Heat bath over all group elements.
4D: L = 6 (check 8), start half ordered / half random; beta_c is where the final state changes.
2D: L = 64 (check 32), energy and specific heat on a beta grid; beta_c is the specific-heat peak or the jump.
Validation: Z2 must give 0.4407 in both; Z4 must give 0.8814 in 2D.
