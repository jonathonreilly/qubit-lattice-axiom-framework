# Ladder THM-T: the large-N clustering theorem itself (row 1708 Theorem T)

Check 1715 found the architecture of Theorem T incomplete. These are the missing implications, as rungs.

| Rung | Statement | Status | Row | Gate |
|---|---|---|---|---|
| T1 | A response equation on good regions: for the change caused by a boundary condition or a second insertion, a source localised at the perturbation and errors bounded by a small multiple of the response, on regions with holes and fixed exteriors | built WITH a floor exp(-c N^(2/3)); check 1729: error bounds and conditional floor HOLD, identity and local response HOLD AFTER CORRECTION, printed sourced coefficient, centre defect and planar-class substitution FAIL | 1724 | proof, checked |
| T2 | Control of long words under pinning finitely many short traces | T2-N bounded, not uniform: floor exp(-c N^(2/(1+q))); not needed for a gap if CONV holds | 1730 | |
| T1-C | The centre row of the response equation (Z-lin) | REFUTED in the one-plaquette twin (row 1730, unchecked); rerouted to VORT and RESP-Q | 1730 | check 1733 |
| VORT | Plaquette winding suppression: P(n_p != 0) <= C exp(-c_v beta), uniform in N >= 3, region and boundary; sharper: no eigenvalue of U_p within gamma of -1 | PROVED in part (row 1734, unchecked): fixed N, P(n_p != 0) <= (1+4 sqrt3 N)^(8N^2) e^(-4 beta); uniform N reduces to CORE (tilt below pi), open; as written was empty | 1734 | check 1742 |
| RESP-Q | Response hypothesis with the SU(N) operator and a winding row delta(Theta_p^(J)) = 0; false for U(N), absent for U(1) | restated as RESP-Q* (spectral-measure class) plus VORT-R, both open (row 1734) | 1734 | |
| CONV | Total variation at one scale from short-loop responses (degree up to N^2 against Theorem R's degree < N); GUESSED route: relative entropy and a strictly convex rate function | open | | needed for a gap; queued 1736 (Mini) |
| T3 | Bad regions, including the exterior collar, as a convergent expansion of the law (factorisation or conditional mixing across good regions; signed cutoff terms) | open | | |
| T4 | The rank count N0 with every cost paid (reads per cube, loop letters, diameter factor) | open | | |
| T5 | Transfer conclusion: floor-free clustering with translation-uniform constants gives a transfer gap | HOLDS AFTER CORRECTION (check 1715) | 1708, 1715 | done |
| T6 | A planar connected-response object (limit of N^2 Cov, or a connected observable algebra) and its relation to (PS): named (RESP) by row 1722; Theorem T step 3 fails in a weak phase without it | open | | needed for a gap at fixed N |
| CORE | The tilt N Im tr U_p below pi, uniformly in N (the open core of uniform VORT) | open | | |
