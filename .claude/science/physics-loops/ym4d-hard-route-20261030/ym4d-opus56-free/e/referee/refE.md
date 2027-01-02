# Referee E report: Experiments CCCXLVI to CCCLII of transfer.md, equations (2366) to (2412)

All line numbers refer to `record/ym4d-method-transfer-astra63/transfer.md`.
"Re-derived" means I did the calculation again, by hand or by a program.
"Read" means I followed the written proof line by line and found no gap, but did not redo it.
"Not checked" means neither.

## 1. Verdict table

I looked for the first step that does not follow. I did not find one inside the chain (lines 42163 to 42980).
Every HOLDS below is a verdict on a conditional theorem. The standing hypotheses H1 to H6 are listed under the table. I did not verify these hypotheses for Yang-Mills.

| Claim | Verdict | First step I could not verify myself (exact quote, line) |
|---|---|---|
| (2397) slope bound, eta > 0 | HOLDS, given H1 to H4. eta is one universal number. | "**CITED, unrefereed.** The key available estimate is `O/CellsPacking` 68–79 applied as in `O/EyeFast` 22–31." (line 22052, input to (1254)) |
| (2376) one-phase dichotomy | HOLDS, given H1 to H4 | same |
| (2400) interval bound, common C | HOLDS, given H1 to H4 in each member. C is universal. | same |
| (2405) sharp cutoff and gap | HOLDS, given H1 to H5. Constants depend on the common ultraviolet bound A and on universal numbers. | same, and "Thus uniformly on the same viewers" (line 15099, before (814) at 15107) for the common A |
| (2410) thermal pressure | HOLDS, given H1 to H6. I re-derived the deduction from (2405). The way from the finite-volume inputs to (1881) I re-derived in part and read line by line in part. H6 itself is not verified. | "I use the SU(2) hypotheses of CXLIX. In particular retain (518), (520)–(521), (626), (695), the October family and refinement of CXVII.3 and (798), and **the full family of original lifts**." (line 31937) |
| (2411) one stress two-point value | HOLDS, given H1 to H5 | same as (2405) |
| (2412) Wilson ratios | HOLDS as a deduction from (2411), given H1 to H5 and the lattice limits (792), (850), (1703) to (1708) | same as (2405) |

Standing hypotheses. They are the class of theories for which the statements are proved.
- H1. Wightman axioms, one vacuum per phase, a local conserved symmetric stress tensor that generates translations.
- H2. The averaged null energy operators A(g) exist, commute, are positive for g >= 0, and obey the commutator rule (1490)/(1506). The log derives this from H3 plus short-distance input (lines 21991, 22885, 22902 ff., 26176, 26418).
- H3. Near-canonical power bounds of the stress tensor between energy cuts, (1254), (1255), and rho_2([0,v^2]) <= C v^2 for v >= 1 (after (1347)).
- H4. The trace is a little better than canonical at short distance, (1597). It is used only to make some quantities finite in each member. No rate and no uniform constant is used.
- H5. The bound in H3 has a common constant for all phases ((814), line 15107), and the gap test (1698).
- H6. Needed only for (2410). SU(2) on finite tori: the partition functions have a limit (518) with a discrete energy list (520), (521), (626). Each momentum component is bounded by the energy up to a slack (695). The log mass is bounded by (713), (714). The measure over the phases has full support (776). The cell bound of H3 holds for every period. These statements come from two sources. One of them ("SA") is a set of unrefereed statements with no machine check.

For Yang-Mills, H1 and H3 to H5 come from the "October" construction. That is a Lean release in `_releases/OpenAI-YM-20261028`. The cell bound behind (1254) is its definition `Wcmain` (`YM/Extraction/Center.lean` 38-40). It has the quoted form: every period, every power loss epsilon > 0, a constant that does not depend on the level m. It is part of the structure `Barn` (`YM/UVExtension/Harvest/Barn.lean` 20-23). The lemma `havens_log` (`YM/SharpGram/Assembly/SameFactory.lean` 60) supplies `Barn` for the constructed family. The release lists `Wcmain` and `Barn` as reached by the replayed headline result `YM.SharpGram.habitat` (`verification/declaration-usage.tsv`). Its log reports a passed kernel replay with the three standard axioms only. I did not run the replay. The steps from these Lean statements to (814), (1254), (1256) and the sign (1249) are by hand in transfer.md.

Known physics agrees with the claims. In a flow between conformal theories they follow from the a-theorem together with a/c >= 1/3 (section 6).

## 2. Glossary (what each symbol is, where it acts, how it is normalised)

Setting (lines 22902 to 23003). One vacuum phase. n is a null vector. K = H - e.P = n.p, L = H + e.P, KL = m^2 + |p_perp|^2. The null plane is v = 0.
- A(g) = int ds d^2y g(y) T_nn(s,y): null energy with transverse weight g. (1299), (1300), lines 22916, 22931. A(1) = K. A(g) >= 0 for g >= 0 is the sign (1249), line 21991, claimed proved at line 22885.
- nu = A/K: a probability measure on the transverse plane, operator valued, on K > 0. X = int y dnu is the centre, (1536), line 26845.
- lambda = (int |y-X|^2 dnu)^{1/2}: the transverse radius of the energy, line 27637. Self-adjoint, values in [0,infinity].
- omega(f): multiplication by int f(y-X) dnu(y) on the full space. omega(1) = 1. omega(|y|^2) = lambda^2. omega(y_i) = 0. After a row L it becomes a compression to single-stress states.
- P = omega({0}) = 1_{lambda=0}, (1891), line 32868.
- S = M^2 = m^2: the mass squared operator. On a column it multiplies the mass function.
- h (Hilbert space): L^2(d rho_2) of mass functions. rho_0, rho_2, kappa: spin-zero, spin-two and null parts of the stress pair, (840), line 15530.
- Columns (1594), line 27642: l = -Theta Omega/s, z = T_nn Omega/K^2 - l/3, c_+- = T(C_+-,C_+-)Omega/s, a = null part. I_i = T(Z,D_i)Omega/s. Squared norms: 9 d rho_0, (2/3) d rho_2, d rho_2, kappa delta_0, (1/2) d rho_2.
- Rows L_z, L_i, L_ij, pi_+-: the adjoints, with values in L^2(d rho_2). pi_2: projection on all five spin-two components. L_0,...,L_4: the rows in (1614), line 27955. L_4 pi_2 = pi_+, L_2 pi_2 = 3 L_z.
- F: even wave filter of duration R, F(M) = int_{|t|<=R} cos(tM) dF^. (1369), line 23913.
- d_c: exterior data of the column c. 1_{lambda>R} F(M)c = F(0) d_c on lambda > R, (1595), line 27651. d_z + d_l/3 + a = 0 on lambda > 0. d without index is d_z.
- tau(f) = <d, omega(f) d>, (1645), line 28441. sigma_c: norm measure of d_c in the variable lambda.
- Kcal h(m) = m^2 int u K_0(mu) h(u) du, (1882), line 32684.
- h_g(m) = 6 m^4 int r K_0(mr) g(r) dr = 6 S Kcal g, for radial g, (1839), line 31762. Phi(g) = h_g z. Examples: g = r^2/24 gives 1, g = r^4/384 gives 1/m^2.
- theta: increasing plateau, 0 below 1 and 1 above 2 (line 28478). H(x) = 6 int u^3 K_0(u) theta(u/x) du, H(0) = 24. A_L = H(m/L)/24.
- E: reflection of one transverse coordinate. It appears when the two null planes are exchanged, (1604) to (1615).
- B_z = (3/2) L_z lambda^2 z, B_I = sum L_i lambda^2 I_i, B_c = mean over sigma of pi_sigma lambda^2 c_sigma (line 38226). They are normalised second-moment forms on L^2(d rho_2).
- Z(g), I(g), T(g), J(g), G(g): rows of omega(g)d, omega(grad g)d, omega(second circular derivative of g)d (lines 38233 to 38237).
- Q(f,g) = <Phi(f), omega(g)d>, line 38500. Dcal(h) = ||h||^2 - ||lambda I m h||^2, (1945), line 33851.
- U_t^2 = t^{-2} int (1+m/t)^{-5/2} d rho_2, u(x) = U_{e^{-x}}^2, F_*(t) = t^2 U_t^2, D(v) = v^{-4} int_{m<=v} m^2 d rho_2. All are dimensionless "effective C_T at scale t". No operator is involved.
- u_t, f_t = Laplacian u_t, W_t = S h_{u_t} = h_{f_t}, F_t = 1 - W_t, q_tb = F_b - F_t: test profiles at mass scale t, (2367), line 42195. f_t = r^2/24 near zero. g_t: solves del_-^2 g_t = del_+^2 u_t, (2368).
- H_t = lambda(d - z F_t), line 42310. A_t = int_{0<lambda<=1/t} lambda^2 d sigma_z, line 42337.
- Tcal(t,p): the signed limit in (2372). Lcal(t), Rcal(t): line 42441. 72 Tcal(t,p) = Rcal(t) - Rcal(p), (2381).
- Limit objects (flat limit): Hscr_j = Hankel transform on L^2(2m dm), (2385). P_sigma = law of b = |y|/lambda on the circular column. L_sigma = signed cross term between circular and mixed column, (2388). dw = 4x dx/(1+x^2)^3, (2390). Dcal = law of log(x/b) minus its reflection, (2392).
- Pcal(u) = u^2 int s (s+u^2)^{-3} d rho_2, (1698), line 29510. Y_2, Z: positive stress pairs, (841), line 15559. F: signed Euclidean pair, (848). D_C: curl pair, (859), line 15811. d(v): norm of the vacuum curl through energy v, B(v): its relative log cost, (1796), line 31135.
- p_* (t), p_F(T): infinite-volume thermal pressure at inverse temperature t or T, used in (1881), line 32636. rho: conversion of units. w_k, i_k: Wilson ratios, (793), (851).

## 3. Imported statements that are really used

Decision words: PROVED = I re-derived it. READ = I followed the whole proof, no gap found. INPUT = a hypothesis.

| Import (line) | What it claims | Decision |
|---|---|---|
| (1254), (1255) (22048, 22076) | the norm of P_u T P_u is <= C (1+u)^{4+eps} | INPUT. The step from the cell bound to this is a standard chessboard and Schatten-norm argument. I read it and it is right. The cell bound itself is a statement of the Lean release (see section 1). |
| (813), (814) (15095, 15107) | common short-distance limit of stress products in all phases | READ. It applies the expansion of the release to every phase. I checked the constant: 8q/pi^4 is 2 C_T of q free Maxwell fields, and 3q/pi^4 is the free value for the trace. I did not check the dictionary to the Lean statements. |
| (1249) (21991, 22885) | positivity of A(g) | READ in full (lines 22081 to 22890), no gap found. It is the averaged null energy condition. The final constant (1295), pi/8 times int h^2 dq/q, was re-derived in another way (section 4.7). It rests on (1254), (1256) and the leading free short-distance coefficient. |
| (1256) (22088) | operator product expansion in norm, with exterior energies growing like r^{-b} | READ. It is the cell bound applied to a difference of insertions. |
| (1490), (1506) (26176, 26418) | the double commutator of A(f) with mass squared; unit speed | READ. It needs that the light-ray algebra closes. That is true at finite rank of the gauge group. It fails in the strict planar limit. |
| (1347) and the line after it (23616) | norm measure of T_nn Omega; rho_2([0,v^2]) <= C v^2 for v >= 1 | PROVED (kinematics), INPUT (growth) |
| (1532), (1521) (26786, 26632) | circular columns are never concentrated at one point: disk of radius b has weight <= C (Bb)^2 log | READ. The selection rule abs(j - j') <= 2 behind it was re-derived. Free Maxwell pairs saturate the order. |
| (1536) (26845) | X = int y dnu | READ |
| (1566), (1590) (27220, 27550) | waves of duration R have lambda <= R | READ |
| (1595), (1598) (27651, 27674) | exterior data; lambda has unit speed; absolutely continuous on lambda > 0 | PROVED from (1590), (1506) |
| (1597) (27664) | int_{lambda<1} lambda^2 d sigma < infinity | PROVED from the trace estimate. That estimate is H4. |
| (1614), (1603), (1839) (27955, 27770, 31770) | rows under exchange of null planes; Bessel transforms of the test functions | PROVED (also by the numerical tests) |
| (1645), (1646), (1648), (1649) (28441 to 28488) | the positive measure tau; 24 tau(f) = <d, lambda^2 Phi(f)>; wave estimates; high filter limit | PROVED. (1646) also tested numerically. |
| (1883) (32690) | angular exchange identity, orders 0 to 4 | PROVED, and tested numerically in full |
| (1891), (1893), (1895) (32868 to 32916) | P = 1_{lambda=0}; trace row with contact C(g); one weak limit | PROVED |
| (1945) (33851) | Dcal(h) in terms of the trace row | PROVED |
| (1576), (2149), (2148) (27367, 37791, 37782) | energy of a short wave at a fixed distance is small with a strict extra power; so the circular contact vanishes | READ twice, with its sources (1546) to (1561), lines 26975 to 27178. The strict power comes from (1551), line 27044, and that one from the second line of (1549). Only some positive power is needed. A conformal ultraviolet limit gives a full power, so there is a wide margin. Used one member at a time. |
| (2152) to (2154) (37853 to 37894) | as above; the circular trace row, no contact | READ; (2154) tested numerically |
| (2157), (2158) (37943, 37952) | the longitudinal contact is -4 L_z P h z | PROVED. I re-derived sign and size. (2158) tested numerically where P = 0. See section 7. |
| (2170), (2171), (2172), (2176) (38244 to 38263, 38338) | commutator form of the rows; Dcal(h) = 18 Re<h,G> - (3/2) norm(Phz)^2 - (3/2) norm(M lambda h z)^2 | PROVED. (2172) and the row after (2176) also tested numerically (Test E). |
| (2185), (2186) (38505, 38512) | exchange symmetry of Q; upper bound for Dcal | PROVED, tested numerically. The direction of (2186) is right. |
| (2193) to (2197) (38628 to 38669) | in the scale-free limit the three forms are the radial Laplacians of order 0, 1, 2 | PROVED |
| (2200), (2202) to (2218) (38728 to 38989) | earlier one-ring version; used here only for its limit technique | READ. The passages used in CCCXLVII and CCCLI were re-derived. |
| (2359), (2361) to (2365) (42048 to 42121) | quadratic identity; two-scale identity K(X) - K(Y) = 72 Re<...> | PROVED, tested numerically (1e-14 for scales up to 20, Test C) |
| (777) (14465) | a positive heat transform of the curl measure, log-convex | READ, correct. Used only for positivity, density and measurability. |
| (848), (849), (859) (15671, 15685, 15811) | signed Euclidean pair F with Y_2 <= F <= C Y_2(t/2); curl pair as an operator on it | PROVED by contraction of (840) |
| (1898), (1899) (32977, 32984) | auxiliary rows behind (1897) | READ. They enter only through (2154), which was tested numerically. |
| (837), (842) (15480, 15576) | the spin-two mass threshold is between Delta and 2 Delta | READ |
| (1685) to (1690), (1696), (1698), (1699) (29242 to 29530) | small Pcal(u) implies Delta >= u/4 | READ line by line, no gap |
| (1703) to (1708) (29613 to 29683) | comparison of time windows; lattice ratios | (1703) PROVED; the lattice limits are INPUT |
| (1709) to (1712), (1778) to (1781) (29704 to 29745, 30835 to 30886) | a local event that is very rare in the vacuum is rare in every state of bounded energy | PROVED (re-derived step by step) |
| (1787), (1796) to (1802), (2212) (30988, 31135 to 31237, 38903) | regular energy cuts; curl norm against D | PROVED (re-derived) |
| (1846) to (1867) (31943 to 32280) | local fields on the finite torus, their commutation, limits, uniform price per cell | READ line by line, no gap found. Depends on H6. |
| (1868) to (1881) (32316 to 32636) | a regular energy cut gives a lower bound for the pressure | PROVED from the rows above (section 4.6) |

## 4. Re-derivations

### 4.1 (2397)
1. Units t = 1. F = int (1+m)^{-5/2} d rho. J = int m(1+m)^{-7/2} d rho.
2. h = h_g with g = r^2 theta(r)/24. Then h(0) = 1, h > 0, h decays fast.
3. (2398): the norms of lambda I M h, I M h and (1+lambda^2) z S h are <= C sqrt(J). Subtract one wave V_0 with V_0(0) = 1. For it the radius is at most 1, exactly. The rest vanishes like m^2 at zero. On the band m ~ v it costs min(v^2, v^{-6}) max(v^{-1/2}, v^{5/4}). Both sums converge.
4. For h_B(m) = h(Bm) the same bounds hold with J_B. J_B -> 0 for B -> infinity by dominated convergence.
5. Put g^(B) = g(r) - r^2 theta(r/B)/24. It is compactly supported off zero. So (2185), (2186) apply to q = h - h_B. No convergence at infinity is needed.
6. The tests cost C lambda^2 and C min(lambda^2, lambda) <= C min(1,lambda^2)(1+lambda). So d enters only as min(1,lambda^2) d. Its norm is <= C sqrt(F). No single power of lambda sits on d near zero.
7. This gives (2399), then ||h||^2 <= C(J + sqrt(FJ)). On m <= 1, h is bounded below. On m > 1 the weight of F is at most twice that of J. So F <= C'(J + sqrt(FJ)), and J >= cF.
8. d log F_*/d log t = 5J/(2F). This is the claim.

All constants are properties of fixed profiles and of the wave estimate. So eta does not depend on the phase, on the theory or on the ultraviolet constants.
Step 5 uses the *sign* of the two dropped squares in (2171). The sign is right (section 7).

### 4.2 (2366) to (2375)
- (2367), (2368): the two vanishing moments int r u_1 = int r^3 u_1 = 0 are exactly the two constants that would spoil the compact support of g_t. Checked: they appear with factors 8 and 24.
- (2369): with Kcal h_* = q/6 and G_g = 2 Kcal h_*, the j = 4 term of (1883) equals the left side of (1883). It cancels exactly. The j = 2 term is 3 S L_z. The reflection E turns del_+^2 u into del_-^2 u. Checked.
- (2370): every exponent was recomputed. The strict conditions j > 1/4 (mixed column) and j > 5/4 (exterior difference) are needed. They hold wherever the estimate is used (1/2, 1 and 3/2, 2).
- (2372): j = 0, 1, 2 cost t^{j-2} t^{3-j} U_t (U_t/t + U_b/b). For b -> infinity this is C U_t^2. For j = 3 the split 1/2 + 3/2 is the only one that works, and it works.
- The k_{3,b} term. One must take the difference at t and p first. Then it tends to zero weakly, because the vector it meets is fixed. Checked.
- (2373), (2374): all bounds recomputed. The coefficient of the difference of squares is 3 + 36/24 > 0.
- (2375): the change of test from f_t to r^2 eta(tr)/24 costs C U_t^2. Checked.

Order of limits: L first, then b, then t. The text respects this everywhere. Constants that depend on t, b appear only before the L limit.

### 4.3 (2376)
- (2377), (2378): the weights exist if and only if growth is slower than every power. The averaged mass measure is scale free in the limit, hence C_0 ds, 0 < C_0 < infinity. No mass is lost at infinity: the missing tail beyond R is <= C R^{-1/2}.
- (2379): the ring integrals have a scale-free limit with a bound that does not depend on the outer radius. So they vanish. Mass may still pile up at lambda = 0. The text allows this and it only helps.
- (2380): needs both boundary conditions (2195). Without them there could be one more constant. The proof through (2204) to (2211) survives the averaging, because the four pairings (2206) are summed ring by ring with factors l^{3-j-1/16}, and for j = 3 after subtraction of the linear function.
- Lower bound (2382): 72 Tcal >= 3 (4J/3) + 2 * 2(1-J) = 4. So 3 Tcal >= 1/6. The value J cancels.
- Upper bound (2396): 3 Tcal = (1/3)(1/2 + E log b). E b^2 <= 1 gives E log b <= 0. The first moment of (2392) gives |Delta - 1/2|^2 <= 2 Delta with Delta = -E log b. So Delta >= (3 - sqrt 8)/2 = 0.0858 > 1/12. Hence 3 Tcal <= 5/36 < 1/6.
- (2385), (2386): the radius measurement is compared with a projection. One-sided order plus equal second moments gives equality. The second moment converges because the fourth moment is bounded. This is a correct argument.

The contradiction is real: at least 1/6 and at most 5/36. For a conformal theory the exact value is (1/6)(1 - a/c). The lower bound says a_t <= 0 when all earlier scales are negligible. The upper bound says a/c >= 1/6.

### 4.4 (2400)
- Failure for every C gives (2401). (2397) bounds the slope of log u by -1/2 and 2 - eta. So the interval length tends to infinity.
- (2402): uniform weights on the interval. The two ends cost C_t (u(X)+u(Y))/M_0 -> 0.
- (2403): v^{eta/2} below one, v^{5/4} above one. The tail beyond R is still <= C R^{-1/2}.
- (2379) again: each old radius is counted at most log(R/r) times, and lambda^2 d sigma is scale free. So (2366) bounds the average by C (u(X)+u(Y))/M_0. This is simpler than before and correct.
- The sums over rings now use l^{3-j-1/4} for small l and l^{-eta/2} for large l. Both converge because eta > 0. This is where (2397) is needed.
- (2404): the interior of lambda <= 1/p is subtracted, not estimated. The error is C U_p^2 + C p^{-1} U_p U_1. Its average is controlled by D_0 u(s_0)/M_0 -> 0. Correct.
- Uniformity. The limits L -> infinity and b -> infinity are taken in one member at a time. Only their results, with universal constants, are averaged. So C depends on nothing but fixed profiles and eta.

### 4.5 (2405), (2411), (2412)
- (2407): take the component of {u > 2CA}. The length term is absorbed by half the integral. Correct. A bounds u on x <= 0 and is the only ultraviolet constant.
- (2408): b is fixed by a universal kernel bound and by C'. epsilon is fixed by eta. Both quarters can be absorbed. Correct.
- (2409): Pcal(alpha v) <= alpha^{-4} D(v) + C' alpha^2 (1 + D(v)). Choose alpha, then c_0. (1698) gives Delta >= alpha v/4. Correct.
- (2411): Y_2(T) >= c T^{-8} D(1/T) by restriction to m <= 1/T, momentum ~ 1/T. Correct.
- (2412): the probability of a gap below c_1/(sqrt(10)(k+1)) is at most C k^8 r_k. The zero-gap event lies in all these events. So a liminf zero is enough. Correct.

### 4.6 (2410)
- From (2405) and (2212). Let a phase have gap below c_1 v/2. Then D(v/2) > c_0. The energy cut at v contains all masses up to v/2 with momentum v/4 to v/2, so d(v)^2 >= c v^10 D(v/2). Also d(bv)^2 <= C (bv)^10 (1 + D(v/2)). Hence d(bv)/d(v) <= C b^5 and B(v) <= B_0. One v at a time is enough. No maximising phase is needed. Correct.
- B(v) <= B_0 gives a local polynomial F of size C(B_0)/v whose vacuum vector has a fixed share of its norm at energy <= v, (1798). Correct.
- (1880). The part of F Omega at energy below d/t has norm <= C b d. Choose d small. The inverse R_1 almost fixes the normalised energy-bounded vector, by (1778). So V = sqrt(lambda) R_1 Fbar is a bounded local operator with a known signal in the band [d/t, a/t]. Correct.
- (1875). Two outcomes K_1 = sqrt(p) X, K_0 = (1 - p X*X)^{1/2} at each site. I recomputed q, d, g in (1878), then d/q <= C(p + 1/A^2), h(d) <= C' q, and the final numerator q(J + log L - C' - C t w). Correct. The constant C' is fixed before J.
- (1876). Entropy of the mixture >= entropy of the record - sum of h(error). This is the data-processing bound at each split of the tree. Correct.
- (1868) to (1874). The bound in one phase, with no weight of that phase. From c_P(A) >= |omega_chi(A)| (even powers, full support), a polynomial lower bound F <= D, and convexity of the tilted pressure. I recomputed (1871) to (1873). Correct.
- (1864) to (1867). Uniform price per cell. Reflection in space, then eight shifted classes of cells, then the mean value of log|f| on a circle. The number of cells enters only as an exponent. Read, correct.
- (1847) to (1849). Fields on the torus commute when they are spacelike in one coordinate. The proof continues the pair in imaginary time in the picture where that coordinate is time. It needs (695). Read, correct.

### 4.7 The sign of the null energy, (1249)
- Idea of the proof. Two probes O = T_12 with small transfer p out of K and large transfer z into L, with p z about Q^2. In one order of the probes the answer is a squared norm. In the other order the state would have to lose the large amount z of L. The contribution of that order is smaller than every inverse power of Q. So the liminf of the detector value is >= 0, (1263).
- The upper end z ~ M has weight Q^2 times a number of order one. It vanishes only because a probe with a very large boost decouples from the state up to the vacuum term, (1269) to (1274), and because of (1284). These are the delicate steps. I read them and found no gap.
- The lower end is Euclidean. Only the operator with boost weight two in the stress product survives, that is T_nn, (1297).
- Independent check of (1295). Take one photon in the free Maxwell theory with wave function psi(K,y). Then a(y) = int dK/(4 pi) |psi|^2. The probe turns a photon with (K, small L) into one with (K' -> 0, L' = z) with amplitude -(1/2) K z. Summing over final states gives the detector value (2 pi)^2 (1/(32 pi)) int h^2 dq/q int g^2 a. This is (pi/8) int h^2 dq/q int g^2 a, exactly (1295), with a plus sign.

### 4.8 The contact term (2157), with the numbers
- C(g) is the limit of L_z omega(g) s H(eps m) z for eps -> 0, (1892). Write H(eps m) = Q(s/Z), Z = eps^{-2}, Q(w) = int_0^infty d(x)/(x+w) dx, and int d(x) dx/x = Q(0) = 24.
- The source s Q z has two local representatives Y_+ and Y_-, one on each side of the null plane. The detector is cut at |s| about Z^{1-delta}. It commutes with Y_+ on one part and with Y_- on the other. Since A(f)Omega = 0, only (Y_+ - Y_-) A_+(f) Omega is left.
- Signs. The jump of Q gives 2 pi i d, the half line gives 1/(iK). With the other sign convention for translations both factors change sign. The product 2 pi d/K does not.
- (2163). For null l perpendicular to k: <p|T_ll|p'> = 2 h_l^2 mu/(2 pi)^3. The operator (k^2/beta^2) T_nn + Theta/3 is -T(N,N) + Theta/3 = -(2/3) times the circular mean of T_ll. So the factor is -4/(3 (2 pi)^3).
- With a h_l^2 = bD/4 and du/(2u) = dx/(2x) the total is 2 pi (-4)/(3 (2 pi)^3) (1/4)(1/2) = -1/(6 (2 pi)^2). Times 24 this is -4/(2 pi)^2.
- The rotated input column times D is |r|^2 - 5s + 6s^2/D. The polynomial part drops out, because f and G have separated supports. The rest, 6 s^2/(s+|r|^2), is the transform that defines h_g.
- For large x Z the reading mu tends strongly to P (bounded convergence of J_0). Hence C(g) = -4 L_z P h z. In (1893) this cancels the P in 4 L_z (1-P) h z, so (2158) contains no P.

## 5. Tests

Programs and outputs are `work/referee/refE_*`. Each run used one process and little memory.

Test A, one free massive real scalar with improved stress tensor (mass 1), radial tests r^6 exp(-r^2) and r^8 exp(-0.7 r^2):

| Identity | Left | Right |
|---|---|---|
| (2158) | -1.013913128 | -1.013913005 |
| (2154) | 2.441363953 | 2.441364002 |
| (1646), two tests | 0.27022057763, 0.07932704818 | 0.27022057761, 0.07932704685 |
| (2185) | 0.116047779 | 0.116047778 |
| (1883), all five orders | 87.6757341795 | 87.6757341795 |

The opposite sign of the first-derivative term would give 5.71 in (2158). So the sign is tested.

Test B, one free massive Dirac field: (2158) 18.0986578 / 18.0986575; (2154) 31.4873663 / 31.4873659; (1646) 2.598109491 / 2.598109487; (2185) 0.72353574 / 0.72353575; (1883) 829.585763 / 829.585763. The norm ratios 2/3 and 1/2 of the columns are also reproduced.

Test C, the two-scale identity (2364), masses squared 0.05, 0.5, 3, 20, 150, scalar and Dirac. All 20 differences agree to 1e-14 when both scales are <= 20, and to 1.1e-7 when 150 is used (quadrature error). K increases from 4(a/c)C_0 at low scale to 4C_0 at high scale: 0.0706 to 0.1925 for the scalar (limits 0.0698, 0.2094), 0.772 to 1.225 for Dirac (limits 0.768, 1.257).

Test D, the scale-free statements, for massless scalar, Weyl and Maxwell pairs (`refE_flat.py`):

| Field | E b^2 | E log b | -(a/c)/2 | int b dL | int b log b dL | Delta - 1/2 | 3 Tcal | (1 - a/c)/6 |
|---|---|---|---|---|---|---|---|---|
| scalar | 1 | -0.166667 | -0.166667 | 0 | -0.333333 | -0.333333 | 0.111111 | 0.111111 |
| Weyl | 1 | -0.305556 | -0.305556 | 0 | -0.194444 | -0.194444 | 0.064815 | 0.064815 |
| Maxwell | 1 | -0.861111 | -0.861111 | 0 | 0.361111 | 0.361111 | -0.120370 | -0.120370 |

(2392) was tested as an identity of characteristic functions at three frequencies for each field. It holds to 9 digits (6 for Maxwell, where the integrand is singular at the ends).

Test E, the double commutator identity (2172) and the row after (2176) (line 38346), one free massive scalar, g = r^8 exp(-0.8 r^2), output test s^2 exp(-s/3) (`refE_2172.c`):

| Identity | Left | Right | Right with the first-derivative terms reversed |
|---|---|---|---|
| (2172) | 278.5865078 | 278.5865079 | 1026.37 |
| after (2176) | 340.0411660 | 340.0411659 | 713.93 |

Closed forms by hand: int |y|^2 d tau reproduces the change of a: pi/45 for the scalar, 11 pi/45 for Dirac, on both sides. (2391) equals -1/2. For the Einstein-gravity shock profile (a = c) E log b = -1/2.

Sums of free fields with different masses: all identities are linear in the field content. So they hold for sums. Free massive vector fields: a Proca field with its canonical trace is outside the class, because (1597) fails. The massless vector is covered by Test D.

What the tests cannot see: P = 0 in every free theory. So the size of the contact term (2157) is not tested by numbers.

## 6. Counterexample attempts and known results

1. Sums of free fields, many species, any masses. The slope in (2397) lies between 2 and 5/2. No conflict.
2. One light isolated spin-two state, all else at mass Lambda. (2397) forbids Lambda/m to be large. I tried T = f m^2 h_{mu nu} + (bilinear) for a free massive spin-two field. The linear term gives an arbitrarily large isolated atom in rho_2. It does not contribute to A(g). Positivity then forces the bilinear part to be point-like, A(y)/K = delta(y - X), in the light-front helicity basis. For spin two this needs inverse powers of n.p. So there is no local stress tensor. This is the Weinberg-Witten mechanism. No counterexample.
3. The same for a scalar, T -> T + f (del del - eta box) phi, is consistent. It puts a large atom in rho_0. The chain makes no claim about rho_0. No conflict.
4. A light Kaluza-Klein graviton in a warped five-dimensional model with metric e^{2A(z)}(dx^2 + dz^2). The null energy condition in the bulk says that e^{-A} is convex. So the warp factor only decreases away from the boundary, and there is no light spin-two state. A large curvature term on the infrared brane could make one. But then the radion is a ghost and positivity fails. No counterexample.
5. Many species at one scale: large D(v) at one scale and small D below it. The a-theorem and a/c >= 1/3 give c_t <= 3 a_t <= 3 a_UV. So the size is limited by the ultraviolet theory. This agrees with (2405).
6. A conformal theory with a very small C_T. (2405) forbids C_T below c_0(A), because such a theory has no gap. This comes from the gap test (1698), not from the chain. The log gives no number for c_0, so I could not test it on a free field. I know no counterexample.

Comparison with known results. Komargodski and Schwimmer: a_UV > a_IR. Hartman and Mathys (arXiv 2309.14409, 2405.10137): sum rules for a and c from averaged null energy; (2366) and (2364) are close relatives. Hofman and Maldacena (0803.1467): 1/3 <= a/c <= 31/18; the chain needs only a/c > 0 and proves a/c >= 1/6 in its own way. Weinberg and Witten, and Afkhami-Jeddi, Kundu, Tajdini (1811.01952) on light higher-spin particles: same direction as (2397). I know no result that conflicts with the claims. For a flow with intermediate conformal regimes, (2400) and (2405) are weaker than what the a-theorem and the bound a/c >= 1/3 give together.

## 7. The weakest steps

1. The contact term (2157), line 37943: "\boxed{\displaystyle C(g)=-4L_z P h z.}". It is the critical import for (2397). If it were -c L_z P h z, the coefficient of ||P h z||^2 in (2171) would be -3/2 + (3/4)(4 - c). The proof of (2397) needs c >= 2. With c = 0, a point-like spin-two particle would satisfy the identity. I checked c = 4 in three ways.
   - I repeated the calculation in the crossed channel, with its sign and numerical factor (section 4.8).
   - Closure. For theories with P = 0 the identities (2158) and (2171) contain no P. Let states with lambda -> 0 build up a part with P = 1. Then (2158) must stay free of P, which forces c = 4. The term ||M lambda h z||^2 loses exactly ||P h z||^2 in this limit, which gives the -3/2.
   - A linear improvement term gives point-like scalar states. The formula gives zero contact for them, as it must, because the scalar part of (2167) is a polynomial.
2. The strict power (1576), line 27367, used through (2149) and (2148). Its source is (1551), line 27044: a central plateau of width Z^{-eps}, then doubling shells, each paired with the vacuum bound (1549). The total is Z^{-gamma + 2 eps}. The proof is intricate. I read all of it, lines 26975 to 27178 and 27291 to 27550, and found no gap. It is used only as a limit in one member. In any theory with an ultraviolet fixed point the statement has a wide margin.
3. The commutator rule (1490). The chain uses it as an equality in (1598). It fails in the strict planar limit. The conclusion (2397) needs only speed at most one.
4. The sign of the null energy (1249), lines 22081 to 22890. The proof is long. I read it once and found no gap. Its delicate part is the upper end of the detector, (1269) to (1290). A second reader should start there.
5. The external inputs H3 to H6 for Yang-Mills. They decide whether the theorem applies to Yang-Mills. They do not affect whether the chain is a theorem.

## 8. What I did not check

- I did not run the Lean replay of the release. I read its README, its logs, and the exact definitions of the cell bound. I did not audit whether its lattice family is the one that transfer.md describes in words.
- I read these parts once or twice, but did not redo them: (1256), the sign (1249) except its final constant, the detector framework (1299) to (1344), the commutator rule (1490), the strict power (1576) with its sources (1546) to (1561), the fields on the finite torus (1846) to (1867).
- I read (813), (814) and checked their constants. I did not check that the Lean statements cited there say what is claimed.
- I did not verify the finite-volume inputs in H6: (518), (520), (521), (626), (695), (713), (714), (776), (798). For (626), (776), (798) I read the statements only. For the others I read only the last part of the proof. (520) and (521) follow from (518) by a standard argument with traces of powers (lines 9665 to 9687). (695) follows from (684) by continuing the energy list in the rotation angle (lines 12890 to 13162). (713) and (714) follow from (711) (lines 13380 to 13425). I found no gap in these parts. What they rest on was not checked: (454), (483), (496), (514) for (518); (569), (579), (626), (654) to (680) and (684) for (695); (706) to (710) for (713). Some of that comes from the "SA" statements.
- I did not check the lattice limits (792), (793), (850), (851) used in (2412).
- I did not compute numbers for eta, C, c_0, c_1. The log does not give them either.
- The small Lean files in the log check arithmetic only. They do not support the analytic steps.

## 9. Small remarks (none changes a verdict)

- (2397) is stated for a theory with "the hypotheses of (2171), (2185)". These include (1597), because tau and d are defined with it. The sentence "We do not need a bound on any trace moment at infinity" is right, but (1597) at short distance is still assumed.
- (2376) is a special case of the method of (2400). In fact (2400) and (2407) give more than (2376). If u is unbounded, then u(y) -> infinity, and with Phi(Y) = int_X^Y u one gets Phi <= 2C (u(X) + Phi') for large X. So U_t^2 grows at least like the fixed power t^{-1/(2C)} for all small t.
- The title claim of (2405) is about the full gap of the phase, not only the gap in the stress sector. This is correct, by (837).
