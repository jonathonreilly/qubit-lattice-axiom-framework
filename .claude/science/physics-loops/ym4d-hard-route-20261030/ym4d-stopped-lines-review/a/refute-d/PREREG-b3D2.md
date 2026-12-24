# Criteria fixed before any run (2026-12-23), GUIDE only
Question: does (MK-Phi)_{b=3} of library/opus56-attempt.md (2) fail at D = 2? The note says this case was not tested (line 116).
Quantity: Phi2[Wilson beta](6) (tori 6 and 12) against Phi2[b=3 map of beta](2) (tori 2 and 4).
Program: unchanged copy of record/opus56-attempt/mc.c, compiled in work/refute-d/.
Wilson side: trapezoid in beta of (dPhi/ds)/beta. Map side: Simpson in s, 8 intervals, node s=0 equal to 0 (D=2).
KILL: Wilson side minus map side > 5 standard errors at one beta in [2.0, 3.0].
A pass proves nothing: the note's own scale test (5.2) already expects a pass at b = 3.
Quadrature error is not in the standard errors; a kill must also survive halving the beta step near it.
