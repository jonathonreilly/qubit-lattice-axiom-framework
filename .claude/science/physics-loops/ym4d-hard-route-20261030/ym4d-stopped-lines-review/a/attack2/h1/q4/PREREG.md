# Q4: test of result A at beta = 0.85, fixed before any run (23 December 2026)

Notation: x_p = tr(U_p)/2, plaquette weight exp(beta x_p), Phi(beta) = 2 I_1(beta)/beta, u = I_2/I_1 at 0.85 = 0.2064.
Box 3^3 = spatial torus with three sites per side; period-two time direction with two distinct temporal layers.

## Primary quantity
F = 2 log Z(2;3^3) - log Z(4;3^3) at beta = 0.85.
MT (2008) says S(2;3^3) < 0.00813, so 0 <= F <= 2 log(1.00813) = 0.016194.

Own expectation (leading strong coupling): S(2;3^3) about 27 u^6 + 81 u^8 = 0.0024, F about 0.005.

Method: own C program, SU(2) links, Metropolised heat bath, one-link integrated estimator.
Path 1 (primary): spatial coupling fixed at 0.85, temporal coupling s from 0 to 0.85.
  F(s=0) = 0 exactly (the slices decouple), dF/ds = 324 ( <x_t>_{T=2} - <x_t>_{T=4} ), odd in s, starts at s^5.
  Gauss-Jacobi quadrature in y = s^2 with weight y^2, three nodes.
Path 2 (cross-check, less statistics): all couplings equal, beta from 0 to 0.85, dF/dbeta = 648 (<x>_2 - <x>_4), same quadrature.

Decision for F with sigma = statistical error combined with the quadrature error (difference of 3- and 2-node rule):
* F - 4 sigma > 0.016194 : A is REFUTED (at least (2008), hence (2016) and everything after it).
* F + 4 sigma < 0        : positivity violated; either my program or the positivity used in (1957) is wrong. Nothing may be concluded before this is resolved.
* otherwise A survives. If F + 4 sigma < 0.016194 the test had the power to refute.
* Paths 1 and 2 must agree within 4 combined sigma, otherwise the program is wrong and the test is void.

## Secondary quantities (intermediate bounds of the proof, all on the 3^3 torus)
A printed bound is REFUTED if the measured value is on the wrong side by more than 4 sigma.
1. (1974) Y_3 <= 5.2 and (1989) Y_3 < 2.9, where Y_3 = Z(3^3; coupling 1.7)/Phi(1.7)^81.
2. (1989) H_0 < 2.31; (1991) sum_c H_c^2 <= E U_1^2 < 71.7 (and (1972) <= 110).
3. (1988): <chi_p> in [0.395, 0.431]; <chi_p^2> <= 1.125; <chi_W^2> <= 1.02; |<chi_p chi_q>| <= 0.207; |<chi_W chi_W'>| <= 0.044 on different parallel layers.
4. (1982): Var(K_L) < 0.003317, E K_L > 0.0228.
Exact (no Monte Carlo): (1978) T_{0.415}(0) < 1.188; (1998) counts N_4..N_12; (1984) small determinants; d_k of (2011).
A violated secondary bound breaks the written proof at that place, not necessarily the statement A.

## Checks of the program before it is trusted
a. one orientation switched on only: exact two-dimensional answer sum_n r_n^9 per layer.
b. small beta: <x> = u + 4 u^5 + ... in four dimensions (12 T V plaquette lattice large enough) ; 3^3: exact series.
c. planted error: a run with the period-two lattice built wrongly (temporal plaquettes identified, i.e. coupling of one layer dropped) must give a clearly different F.

## Addendum, 23 December 2026, 13:53, written before the runs it describes
The proof bounds more than S(2;3^3), namely V := E K^2/(E K)^2 - 1 = Var(K)/M^2 (MT (1960), (2012)), and claims V < 0.00813.
E K is the two-slab box with one temporal layer only, E K^2 the period-two box, all over the same spatial weights. Hence
  log(1+V) = int_0^0.85 ds ( [sum of <x> over the 162 temporal plaquettes, period two] - 2 [sum of <x> over the 81 temporal plaquettes, one layer] ).
The one-layer box is what `ym ... planted=1` simulates (printed xt is normalised by 162, so the sum is 162*xt).
Same three nodes and weights as path 1. Decision: V - 4 sigma > 0.00813 refutes (2012). V + 4 sigma < S(2;3^3) means my program is wrong.
Exact inequality S(2;3^3) <= Tr P^2 - 1 <= V must hold for the measured numbers.
Difference test at zero spatial coupling (bs = 0): d/ds [2 log(1+S(2)) - log(1+S(4))] = 324 (xt_2 - xt_4) with S(t) = sum over gauge blocks of r(n)^t, known exactly up to small terms; must agree within 4 sigma.
Further exact tests, no Monte Carlo: (1965') for the Z2 model with random weights and an uphill search; (2001) by own enumeration of all classes.

## Second addendum, 23 December 2026, 14:36, written before the run it describes
Third node of path 1 (temporal coupling 0.46166644): first run -0.000296 +- 0.000627, repeat (seeds 115, 116) 0.001012 +- 0.000609, average 0.00038 +- 0.00044.
Leading order expects about 0.0017, so the average is 2.9 sigma low. One more run of the same length with seeds 117, 118 (runD.sh). All three are averaged with their weights, whatever comes out, and there is no fourth run.
If the three-run average is still more than 3 sigma below the leading order I report the program as having an unexplained offset of a few 1e-6 in <x>. The effect of such an offset on F is at most 0.0007, against the distance 0.012 to the bound.
