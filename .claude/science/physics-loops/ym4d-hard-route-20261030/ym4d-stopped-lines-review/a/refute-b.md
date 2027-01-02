# refute-b: hostile referee report on "close line P"
(started; this file grows as I read. Status words: VERIFIED = re-derived by me; WRONG = found an error; NOT VERIFIED = read but not re-derived or not read.)

## Notes 1: what line P, its check and the plan state (read in full)
- P (plan-2569-P-astra63.md) read in full; its check (carbon, row 2578) read in full; next-plan-2569 read in full.
- Object of P: defining SU(2) "publishedRun" of the November release (N = OpenAI-YM-20261104/lean/YangMills), its matchedRun, any fixed strictly increasing periods, ONE selected character T.selected = F.alpha.atPoint, its own stress. (P:16-24)
- y(t) = t^5 sqrt(c(2t)), c(2t) = <D(-t,0)D(t,0)>, D = i(d2 T^E_03 - d3 T^E_02) (P:26-30). l(t) = inf_r t^5 liminf_n d_n^{1/4n}.
- P:393: "if y is bounded on a late tail, M is bounded there and (7.1) gives the requested uniform implication". P:605 "first unproved step ... when the earlier measured maximum is unbounded relative to a shallow dip".
- Plan (23) line 525: F & gap <=> E & P <=> inf l = 0. (1): y <= l, and l(t)<kappa => m_phys >= eta/t.
- The check (carbon) states itself: "On publishedRun, (E & P), (E & y bounded), (8.8), inf l = 0, and m_phys>0 are all logically equivalent" (check, section 1 item 5 and 3.1). So B3's statement "if y is bounded then gap <=> liminf y = 0" is ALREADY in the check of P. (novelty note)

## Notes 2: transfer.md, what (2446), (2405), (2411), (1698) say (read: 29232-29605, 42029-43925)
- U_t^2 = t^-2 int (1+m/t)^(-5/2) d rho_2 (42166); D(v) = v^-4 int_{m<=v} m^2 d rho_2 (42864). (2446): sup over phases and t of U^2 finite. So (2446) <=> rho_2(0,s] <= C s.
- (2405): sup_{b>=1} D(bv) <= C(1+D(v)); and D(v) <= c_0 => gap >= c_1 v. This ALONE is already the statement "one small reading => gap" (2411: T^10 D_C(T) <= c_2 at one T => gap >= c_1/T). It does not need line P at all. (2446) is only needed to say y is bounded without a dip.
- (1696)+(1698) (29422-29541) are the same mechanism as P's (5.1)-(5.2), (6.1): band norm <= envelope of vacuum norms at higher energies. (2400) is the extra input: no big earlier peak before a small reading.
- CHECK I did by hand (exact fractions): in the flat (conformal) case the invariant Delta = -int log b dP of (2396) for two free partons with spin-2, helicity-2 law P(x): scalar 30x^2(1-x)^2 -> 1/6; Weyl 10x(1-x)(x^2+(1-x)^2) -> 11/36; vector (5/2)(x^4+(1-x)^4) -> 31/36. These are exactly a/(2c) for the three free fields (a/c = 1/3, 11/18, 31/18). So the flat-limit algebra behind (2392)/(2396)/(2382) reproduces the known a- and c-anomalies: strong evidence that the exchange identity and signs are right at fixed points. (2396) is then the bound a/c >= 1/6, weaker than the Hofman-Maldacena bound 1/3.

## Notes 3: checks done by hand on transfer.md (given = its named inputs, which I treat separately)
- VERIFIED given (2400),(2397),(1698),(842),(814)/(1347): (2407),(2408),(2409); both lines of (2405); (2411) via T^10 D_C(T) >= c D(1/T).
- VERIFIED as algebra/analysis given items 1-5 of CCCLXI.2 (43665-43679), the exchange row (1899), (2449)/(1532), (2451), support (1566)/(1590) and that omega is a genuine probability (null-energy positivity): choice of weights and (2447)-(2448); (2454) (Gaussian pairings); (2455) (norm A_d^2 R^{-2d}/(2d)); moment in (2453); product form (2456) and strict Jensen (2457); in CCCLXIII a_{h_N} = -N^{-2} h_N + O(N^{-3}) and the contradiction (1/2)sqrt(2/3) < 1. Uniformity paragraph 43834 follows from (2407).
- Consistency: (2381)+(2396) give int |y|^2 dtau = (16/9)(Delta_UV c_UV - Delta_IR c_IR), an a_UV - a_IR sum rule; the constant 16 c_0/27 in (2460) = (16/9)(1/6)(2 c_0). PASS.
- Tests of the STATEMENT (2446) on known theories: free scalar, Maxwell, large central charge (constant depends on UV value through (814)), Goldstone bosons (trace -(1/2) box phi^2, no exterior data, no log divergence), narrow spin-two resonance, RG flows: no counterexample found.

## Notes 4: the join B3
- With "y bounded on a late tail": HOLDS. M(t) bounded for t >= t_* (small v weighted by (v/t)^{d-5}); (7.1) bounds the full operator norm on the stress-word space (excited-to-excited terms included; constants depend only on d; rho, L_0 fixed numbers), so y(t_k) -> 0 => l(t_k, rho t_k) -> 0 => gap by plan (1). Converse trivial. "inf" vs "liminf" harmless.
- With only y = o(t^eps) (B2's input): DOES NOT FOLLOW from P's inequalities. M(t) may be t^{o(1)} -> infinity and (7.1)/(8.1) then need log(1/y) >> sqrt(1+log^+ M). A shallow dip y -> 0 is not enough. P's own scalar example 9.1 (P:515-541) shows its inequalities do not exclude this.
- The join is not needed for the conclusion: (2405)/(2411) already say "one small reading => gap" without line P.

## Notes 5: build.md (row 2467) chain for FO.1, first half (read in full: A, AM, AU, BE, BF, BG, BH, BI, BJ = lines 7-62, 3576-3678, 4184-4274, 4890-5618)
- Setting (lines 11-25): ONE pure phase with inputs 1-3 (Wightman tower, unique vacuum, O(4) covariant, symmetric tensor with translation Ward identity). It cites the NOVEMBER release tree (`ym-nov/lean/YangMills`), the same release as line P. So for FO.1 no October->November transfer is needed (unlike (2446)).
- Extra inputs used: polynomial energy corners (J.1), compact boost Ward action (VacuumReconstruction.lean:50-87), UV bound (BH.3) mu[0,L] <= C(1+L) from ScalingLimits.lean:94-121; external: Bisognano-Wichmann, half-sided modular inclusions (Araki-Zsido, Borchers), and the "September scale-symmetry paper" (openai/math) Props 2.4, 2.5, 2.8.
- AM.1/AM.2 (interpolation with exp bump; L D = D): VERIFIED by me (commutator identity (AM.3), Cauchy-Schwarz, absorption, weak limit).
- AU.1-AU.2: VERIFIED (spectral form, 00,00 density, G(t) at zero momentum). AU.3 (t^5 G -> 0 or rho_2(0,z]=o(z) equivalent to gap) rests on AT.3 (not read yet).
- BI.2: K = b(|Y|^2+h) from invariance under null rotations and transverse translations: VERIFIED by me on the level of the algebra (N(alpha)=exp(i alpha b Y) maps cut f to f+alpha.y). h>=0 because K>=0 and Y has full spectrum. In a free theory h = x(1-x)|dy|^2, the same lambda^2 as in transfer.md.
- BE.2 support theorem (BE.1): proof read; mechanism (strip analyticity + polynomially bounded auxiliary evolution, dividing by the least exponential on the band) is sound; density-in-stronger-norm part read, not re-derived line by line.
- BG.1-BG.3, BH.2-BH.5, BI.3, BJ.1: read; dimensional counting of each error term checked in part (BH.6, BH.8, BH.11 squares); NOT re-derived completely.

## Notes 6: build.md second half of FO.1's chain (read in full: DH, DI, DJ, DK, DL, DN, DP, FH, FI, FJ, FK, FL, FM, FN, FO = 9282-9598, 9669-9735, 9795-9868, 13428-13897)
- NUMERICAL TEST BY ME (pure Python, Gauss x trapezoid quadrature): the key identity (FJ.1) U_Q f_R = U_R f_Q with U_Q = E22 + (X/Q)E12 + (X^2/(sqrt6 Q^2))E02 holds to 1e-14..1e-16 on two-parton states of a free massless scalar, a free Weyl fermion and free Maxwell, both helicity signs, three choices of (Q,R,t). So the locality/dispersion identity (FH.2)->(FI.1)->(FJ.1), its three coefficients and its angular bookkeeping are correct on the three known theories.
- VERIFIED by me (given FJ.1, the joint realization DN/FK.1-FK.5): (FK.6)-(FK.8) (Bessel-Mellin constant 2^{a-1}Gamma(a/2)/(Gamma(1-a/2) prod(2l-a)), Laplace parameter k-D, B(a)=2^a/Gamma(1-a/2)^2); FL ((FL.2) and the entire-function contradiction); FN completely: holomorphy regions, tube theorem step, vanishing of the k=1,2 terms on D=-gamma by the Gamma zeros, (FN.4) with B(-2gamma) b(gamma)^2 = 1, Jensen + maximum principle, double zero against simple zero.
- FO.1: VERIFIED given FN's inputs with constants independent of the theory: convex mixture with weights 2^{-j}, componentwise operators, polynomial growth (1+t)^N, exponent of the mixture <= alpha < 1. C_{N,alpha} is universal.
- DIRECTION of FO.1: it bounds LATER readings by EARLIER ones (infrared mass by a measurement at a higher scale u), with a loss (t/t')^eps. P needs the opposite direction (no large EARLIER peak before a dip). (2405) first line of transfer.md is the opposite direction and is what P needs.
- NOT re-derived by me: FH.1 (dispersion argument, distributional details), FI.1's bounds (FI.2)-(FI.7), DH.2-DH.3 details, DL.2 constants, DJ.3 extraction. Read; no error found.

## Notes 7: FO.1 and "gapless => reading bounded below" (build.md FP-FT read)
- FS.1 (14143-14158) says: in a gapless phase inf_u c(u) > 0 with c(u) = int (N-1)(1+s)^{-N} dmu_u. This c(u) weights ALL higher masses (earlier times) with a power, so it is P's M(t), not P's y(t). "c small at one scale => gap" is the easy half; it does not give "y small at one scale => gap".
- So FO.1 (and FM, FS) never bounds an EARLIER peak by a later small reading. In build.md nothing plays the role of (2400)/(2405).
- What FO.1 + P (8.1) really gives: log(1/y) must beat C'' sqrt(1+log M) with M <= C_eps t^eps. So "y(t_k) <= exp(-c sqrt(log t_k)) along a sequence, for one fixed c > 0" would imply the gap. "inf y = 0" would not.

## Notes 8: second numerical check (mine), relevant to BOTH (2446) and FO.1
- The exchange row (1899) of transfer.md (32980-32990) is the same identity as (FJ.1) of build.md: with h=J_0(Q|y|), K h = m^2/(m^2+Q^2) = f_Q and D_h = U_Q. Two notebooks, two releases, same identity.
- Test on a MASSIVE free scalar (threshold s=4M^2, no scale invariance): the two sides agree to 1e-17..1e-19 at four (Q,R,t); with 1/sqrt6 replaced by 1/2 they disagree at 1e-6. So the identity is right also away from fixed points.

## Notes 9: a-anomaly sum rule of transfer.md tested by hand on MASSIVE free theories (flows from a CFT to a gap)
- Claim behind (2381)/(2396)/(2460): int |y|^2 dtau = (16/9)(Delta_UV c_UV - Delta_IR c_IR), c = d rho_2/ds. I computed both sides exactly with light-front two-body wave functions (d_z = exterior data of the traceless ZZ column):
  massive scalar: left N^2 pi/405, right (16/9)(1/6)(N^2 pi/120) = N^2 pi/405. EQUAL.
  massive Dirac: left N^2 pi (4/81+2/405) = 22 N^2 pi/405, right (16/9)(11/36)(N^2 pi/10) = 22 N^2 pi/405. EQUAL.
- So the exterior-data construction (1595), the centre identity, and the normalisations 2/3, 1/2, 16/9 are right on two theories with a real infrared scale.

## Notes 10: (2359)-(2405) re-read a second time, step by step
- VERIFIED by me given the pairings/exchange rows: (2381)+(2396) => (9/2)A = 8(Delta_UV c_UV - Delta_IR c_IR) (this is the sum rule tested in Notes 9); (2366) as interval bound; averaging and (2379) (overlap count log(R/r)); (2404) (square on lambda<=1/p, cross term with two radii on d); (2376) logic: a slowly growing c forces A = -(16/9) Delta c < 0 with Delta >= 1/12, contradiction; (2400) is the same argument with uniform weights on [X,Y]; (2397) upper bound; (2403) tail; (2407)-(2409).
- Physical reading: (2400)/(2446) = "a decreases along the flow" + "a/c bounded below" => effective c at any scale bounded by the UV value. No step uses a gap, clustering at a rate, or an IR fixed point.
- Extra test of the STATEMENT: warped (RS-type) holographic model with a large Einstein term on the infrared brane gives a light composite spin-2 with f^2/M^2 >> c, i.e. would violate (2446); from memory (not looked up) exactly that range makes the radion a ghost, i.e. violates positivity of the trace. No counterexample.

## Notes 11: third numerical check (mine): the longitudinal identities with trace, in the MASSIVE free scalar
- Setup: light-front two-body states, columns c, I, z with norms 1, 1/2, 2/3, exterior trace data d_z = x xb M^2 K_0(M|b|)/(6 pi), test a = s e^{-beta s}, g = r^8 e^{-0.6 r^2} (also r^6), pure Python quadrature.
- (2170) first line: 8.74128844563 vs 8.74128844515. (2170) second line: 13.2602136548 vs 13.2602136544. (2172): 32.773708764 vs 32.773708766. All HOLD, with one common orientation of the Z axis (the other sign fails: 1.65 and 148.8), consistent with the sign in (1899).
- This also covers (1839), the contact evaluation (2148)/(2157) in the case P=0, and (2176). NOT covered: contact terms when some state has lambda=0 (P not 0), and all estimates/limits in interacting theories.

## Notes 12: the light-ray integrals (transfer.md 21818-22900)
- Existence and total, (1241)-(1247), lines 21824-21962: VERIFIED by me given polynomial energy bounds (1159), heat bound (858), spectral form (840), Euclidean Ward identity (772). Checked: spatial density argument for (1242) (both orders of the commutator, factor E), the damping split at d>=8, scaling of (E,kappa) giving r^(-1/2-j) d^(-5/2+j-alpha), harmonic majorant for (1245) (value 0.039 at (8,0)), integrability in (1246), flux R^(-7/20)+R^(-1/2). No gap, no clustering rate used. The integrals exist on words with heat, not claimed on all bounded-energy vectors.
- Exchange of limits "null plane integral = K" (1243): done by a flux estimate, not assumed. OK.
- SIGN (1249), lines 22020-22900. I re-derived: phase and support of the absorption term (positive), the factor -i/contour signs, (1280), (1292), (1293), the Wick coefficient (1296)-(1297) -z^2/(2 pi^2 rho^6) on T_nn, the transverse integral, the Fourier transform (-pi e^{2 i phi}) and c_h = (pi/8) int h^2 dq/q > 0. All correct, and the sign is the right one. The author's own correction of (1259) is right (extra Q^2 wrong).
- SIGN, NOT verified line by line (read, no error found): (1260)-(1263) constants, (1269)-(1274) thin-probe factorisation, (1277) prescription at the tip, (1281)-(1288) upper endpoint, the passage from W to V in CLXXXVI.3. These need the uniform ultraviolet operator power (1254) and the operator expansion (1256) of the October release. The statement itself (averaged null energy >= 0) is the known theorem in unitary theories with a conformal ultraviolet limit, so I do not doubt the statement; its derivation for this construction is unreviewed.

## Notes 13: NOVELTY and the November object (new, decisive)
- Row 2453 notebook `record/ym4d-fresh-attack-astra63/build.md` works on the SAME November object as line P (publishedRun with matchedRun, 8416). There the wanted bound is written down as a named quantity and is NOT proved:
  - 53201-53215, eq. (3504): B_* = sup_b b^-2 rho_2((0,b^2]) < infinity is a HYPOTHESIS ("The hypothesis is a bound on every scale"); 52682-52705 (Theorem 1642, (3470),(3472)): rho_2((0,a^2]) = O(a^2) only IF limsup Pi(t) = limsup t^4 p_1(t) < infinity; 55155-55161 (Corollary 1732): same condition, "the upper pressure assumption in this corollary is unproved"; 48666-48675 (Cor. 1498): unbounded Z(a)/a^6 is an open alternative; 55163-56196 (sections 1055-1078): an attempt to bound it without pressure that stops unfinished ("No all-resolution bound yet", "Seek a positive combination ... to control the unbounded-shear alternative", CHECKPOINT.md last page).
  - So on line P's own object the "missing input" was, before plan 2569, an explicitly OPEN item of the record.
- It was also already judged for VALUE: `record/committee-Y/carbon/report.md`:51-52 and `record/library/check-november-pressure-carbon.md`:317-374 (row 2480, 2026-12-17): even a completed proof of B_* < infinity holds in gapless Banks-Zaks theories and "cannot by itself exclude m = 0".
- Row 2453 also already has a "small stress reading => gap" theorem on the November object without any bound on y: Theorem 1048/1049, 34608-34690, (2224)-(2229): in a gapless phase t^6 int_{s<=t^-2} s^2 d rho_2 >= c_eta on a set of lower log density >= 1-eta, so o(t^-8) for the T11-T22 pair on a set of positive upper log density gives the gap (common constants).
- `record/library/next-plan-2579-astra63.md`:212-262, (5.3) (check row 2580: HOLD): m=0 => 1 <= C(2^{-4j} + sum_i 2^{-4|i-j|} S_i) for every j, "without assuming a bounded maximum". So after P the team had already gone round the unbounded-peak problem.
- The dip as consumer: `plan-2524-D-astra63.md`:8, 37 (eq. (2)), 176-182 (eqs. (10),(11)) already proposes isolated late dips E in place of D, but only together with a three-point premise I_1; :50-58 gives a positive two-point measure where E holds and D fails for all d (its peaks are exactly unbounded earlier readings). [line numbers corrected and checked with grep]
- P itself (393) and its check (`plan-2569-P-carbon-check.md`:17, section 1 item 5) state "bounded y + E <=> gap"; the check's section 8.2 (:265-266) refuses "changing the obligation to bounded y(t)" as a repair.
- FINISH.md rows 2441-2590: no row cites (2446), (2405), (2411), (FO.1); row 2456's transfer.md and row 2467's build.md are cited in no plan 2498-2583 (searched by substring).

## Notes 14: (1698) re-derived from the base hypotheses (transfer.md)
- (1685) (29232-29335), a bounded local letter A differs from its vacuum value by C(rw)^(7/12) on energies <= w: VERIFIED by me completely: (1686) (Plancherel, angular average 1/|p|, grid l^(1/3)); segment identity (1688); positions of the shells (ratio 16); tree estimate and the gain (r/R)^(1/6) in (1689); both signs of t in the positive form, (1690), choice t = (rw)^(5/12)/r, inversion of the spatial average.
- (1691)-(1695) (29340-29418), inverse of 1 + time average of F*F: VERIFIED ((1693) with h(t) <= C(h(t-x)+|x|^N), interpolation (1694), absorption, 1-1/Q <= Q-1).
- (1696)-(1697) (29422-29491), operator band norm <= envelope of vacuum norms: VERIFIED (near-maximal scale, Poisson/Jensen at i, order of the choices b, then L, then lambda).
- (862)-(870) (15785-16030), local charge identity and iteration a(v) <= C(q/d)^d [a(v+d)^2 + 2^-q]: VERIFIED, now including the locality-of-the-jump step (863)-(865) (tilted cut: 0.208 r > |z|) and (864).
- (837) lower half, Delta >= m_K/2 (15470-15515 with 14541-14583): VERIFIED (domain strip + two half planes, comparison function sqrt(L^2+z^2), loss sqrt(R^2+RL) sublinear, factor 2 from separation 2T); (834)-(835) VERIFIED.
- Hence (1698), "P(u) <= eps_* at one momentum u => Delta >= u/4", is VERIFIED end to end GIVEN the base hypotheses of the October phase: Ward identities (772) and rotation law, slab bounds = polynomial energy bounds (858)/(1159), locality, spectral form (840) with cone, unique vacuum. It does not use the averaged null energy, nor asymptotic freedom beyond those bounds. The author says the same (591-598).
- Caution on wording: P(u) = u^2 int s/(s+u^2)^3 d rho_2 = (1/6) int_0^inf t^4 G(t,u) dt is ONE MOMENTUM but ALL times 0<t<infinity. It weights earlier times too, so an unbounded earlier peak spoils it. It is not "one late reading". The one-separation statement is (2405)/(2411), and that one does need the null-plane chain.

## Notes 15: one level down in the null-plane chain (read this session: 22902-23447, 23719-23938, 26166-27752, 28431-28580)
- VERIFIED by me (algebra and logic, given the estimates named): no third commutator (1357) and (1358); heat inequality (1359); finite speed (1366)-(1368) incl. the moment/Cauchy-transform step; passage (1365) -> (1370); speed of a cylinder for M^2 (1506); domain argument (1538),(1544),(1545) => X = int y d nu (1536); support argument (1591)-(1592) => (1590) given (1587); second primitive => exterior data (1595); (1655).
- NEW NUMERICAL TEST (mine): (1646), 24 tau(f) = <d, lambda^2 Phi(f)>, on the MASSIVE free scalar, three choices of mass and test function: relative differences -1.2e-8, -4.7e-9, -2.1e-8 (quadrature level). So the trace transform (1645)-(1646) is right on a flow with a scale.
- Tests by hand on free Fock states: (1305)/(1490) [A(f),[L,A(g)]] = 2A(grad f.grad g) exact; (1513) is the finite speed in x(1-x)b^2, exact; (1521) (Weinberg-Witten type bound m^2/q^2) is saturated by two photons and would exclude a massless graviton, as it must; (1537) R^-2 (free massless: R^-4).
- READ, NOT re-derived line by line: (1301)-(1303), (1306), (1308)-(1326), (1361)-(1362), (1491)-(1505), (1546)-(1561), (1569)-(1586). These rest on (1254),(1256),(1269) = uniform ultraviolet operator power and operator expansion of the October release. No error found.
- No retraction or correction of (2446) in the rest of transfer.md; it is used later at 43943, 43975, 43995, 48273, 50840, 51295.
- The author already drew the consequences of (2446): (2462) 43899-43907: P(1/R) comparable to 1/(1+(Delta R)^2) with common constants, "arbitrarily small positive differences at even isolated radii cannot occur in a gapless phase"; summary 230-245: gap <=> A = A_UV, one disk or one frequency suffices, "I have no lower bound attaining the required threshold for the Wilson theory"; "The remaining possibility of a flat, gapless limit is the hard part on this route".

## Notes 16: B3, three derivations and the two failures
- (i) P's own route: y <= B on a late tail => M(t) bounded => (7.1) => l(t_k) -> 0 => gap by plan (1). Directions, rho, L_0 (fixed numbers), t_* (initial part weighted by (v/t)^(d-5)), full operator norm (excited-to-excited terms included): all fine. HOLDS.
- (ii) From next-plan-2579 (5.3) (:234): m=0 => 1 <= C(2^-4j + sum_i 2^-4|i-j| S_i) for every j. If S_i <= B and y(t_j)^2 = e, bins within k octaves before j cost C exp(2*2^(k+2)) e, bins further away 2B 2^-4k: choose k, then e. One small late reading => gap, without (7.1) or (8.1).
- (iii) October only, from (1698): masses below K/t cost C_K y(t)^2, masses above cost 4B/K^2, so P(1/t) <= C_K y(t)^2 + 4B/K^2 <= eps_* once K, then y, are chosen: Delta >= 1/(4t). Three lines, no line P.
- FAILURE 1 (FO.1 in place of boundedness): FO.1 bounds later readings by earlier ones. The join needs the peaks BEFORE the dip bounded. With y(t) <= C_e t^e a dip y(t_k) -> 0 is compatible with an earlier peak d octaves before of height about 2^(2d), d >= log2 log(1/y). P + FO.1 give only: y(t_k) <= exp(-c sqrt(log t_k)) along a sequence => gap. P section 9.1 (515-541) shows that P's inequalities do not exclude the shallow dip. build.md:13897 says itself that FO.1 allows |log s| growth. So "with either input" is false.
- FAILURE 2 (scope): only lines D and I^D (2524), E and P (2569) speak about the size of the curl reading. R, T, S+ (2514), I and U (2524), J, M, H (2533), V, K, S (2545), A, B (2553), I, J (2558), S (2564), L, U (2579), R, X, H (2583) are statements about other quantities (signed three-point readings, trace weight, UV germs, ratios of consecutive readings, trace insertions, level speeds of finite Wilson boxes). They are not "reduced"; at most some become unnecessary if the dip E is proved, and E is exactly as strong as the gap.

## Notes 17: hypotheses, side by side
| | (1698) | (2405),(2411),(2446) | FO.1 | line P |
|---|---|---|---|---|
| place | transfer.md 29499-29541 | 42862-42946, 43616-43862 (2nd derivation 43862-43900) | row 2467 build.md 13869-13899 | plan-2569-P 16-36 |
| construction | OCTOBER release OpenAI-YM-20261028 | OCTOBER | NOVEMBER release OpenAI-YM-20261104 | NOVEMBER, publishedRun + matchedRun |
| group | arbitrary simple G | arbitrary simple G | general axiomatic setting (11-25) | defining SU(2) only |
| phases | each pure phase (character) of CXII.4, CXIV.1; unique vacuum in each; constants common to all | same, constants common to all phases; mixtures = phase by phase, then averaged | one pure phase; mixtures handled inside the proof with universal constant | ONE selected character, fixed period sequence |
| energy bounds | polynomial, from slabs (858),(1159) | same | J.1 energy corners | slab cap (2.1)-(2.2) |
| ultraviolet | only what gives those bounds and (814) for the normalisation | free ultraviolet limit (906),(909),(814),(1347), operator power (1254), operator expansion (1256), trace decay (1469) | mu[0,L] <= C(1+L) (BH.3) | none beyond the release |
| null plane | not used | light-ray integrals exist (derived), total = K, sign >= 0 derived from (1254),(1256) | not a sign of null energy; boosts, modular inclusions, K = b(|Y|^2+h) >= 0 | not used |
| gap/clustering assumed | no | no | no | no |
- Same reading? Yes: y(t)^2 = t^10 c(2t), T^10 D_C(T) = 2^10 y(T/2)^2, same operator (centred curl of the time-space stress), same power. y bounded late <=> rho_2(0,s] <= C s at small s.
- Same object? NO for (2446),(2405),(2411),(1698) against line P. Needed: a written re-derivation of the inputs (906),(909),(1254),(1256),(1469) and of the chain CXCII-CCCLXIV on the November object. The record has November versions of some inputs (row 2453: UV bound (3126) 47741-47756, null energy sections 859-873, second moments (3163), exchange (3508)) but not of (2381)+(2396)+(2400), and it treats the two releases as different constructions ("No declaration links the two families").

## Notes 18: value
- Gained if everything holds: on October nothing new (statements (1698),(2405),(2411),(2412),(2462) already say it). On November, after a transfer is written: P becomes a theorem and "gap <=> liminf y = 0" for one selected SU(2) phase. That is another equivalent form of the gap.
- What stays missing: the dip itself, liminf t^5 sqrt(c(2t)) = 0, an actual infrared estimate on the Wilson measure at weak coupling. Line E (row 2575) stopped exactly there. Nothing in (2446), FO.1, P or the join uses a property that a gapless theory lacks: boundedness holds in free Maxwell theory, in Banks-Zaks theories and in every unitary conformal theory, where y tends to a positive constant. The record said this already (row 2480).
- Recommendation: no long run on this step. If anything, one short job: (a) write (1698) for the November object (its proof needs only base hypotheses, and I verified it), which gives "gap <=> liminf_{u->0} P(u) = 0" with no bound on y; (b) an independent check of (1254),(1256),(1269) if (2446) is ever to be cited.

## Notes 19: the test theories named in the task (by reasoning; numerical or hand checks are in Notes 2, 8, 9, 11)
- Free massless scalar (improved), Weyl, Maxwell: rho_2(0,s] = c s, y = positive constant, P(u) = c int x(1+x)^-3 dx = c/2 at every u. No gap, no small reading. (2446), (1698), (2405), (2411), FO.1, P all consistent.
- Unimproved scalar / Goldstone bosons with a scale f: the extra part of the stress is (d_a d_b - delta_ab box) sigma. The curl D = d2 T_03 - d3 T_02 gives d2 d0 d3 sigma - d3 d0 d2 sigma = 0, so y and rho_2 do not see it. Interactions add O(s^2/f^2) to rho_2(0,s] = c s. y is bounded with positive limit, no gap. All consistent.
- Generalized free tensor with rho_2(0,s] = s log(1/s): positive, conserved, polynomially bounded two-point function, and y is unbounded. Not a counterexample: its commutators are c-numbers, so the translation identity (772)/(A.1) and the exchange identity (1899) fail. It shows that no argument from the two-point function alone can give (2446). The proof in transfer.md does use (1899); P and FO.1 use the Ward identity.
- Conformal theory with large c: rho_2 = c s. The constant in (2446) is proportional to c_UV, through (814). "One constant" means one constant for all phases of ONE theory, not a number.
- Infinitely many light species: with infinite c_UV the input (814)/(1347) fails. Species that appear only in the infrared are excluded on the October object by the sum rule (2381)+(2396) (a_IR <= a_UV and a/c >= 1/6). On the November object nothing written excludes them (row 2453 build.md 55155-55161). This is exactly the open step of B1 for line P.
- Mixture of phases: (2446) has one constant, so it survives averaging. A small AVERAGED reading gives only Prob{gap < c_1/T} <= reading/c_2 (Markov); (2412) gets an almost sure gap from a sequence. FO.1 is proved for mixtures of wave data. Line P concerns one selected character; its data must not be mixed.
- Banks-Zaks theory (arbitrary matter, conformal infrared limit): y tends to a positive constant. Every statement in B1-B3 is true there and there is no gap. So nothing in the package uses a property special to pure Yang-Mills theory.

## Notes 20: correction to Notes 18, and what a transfer of (2446) would add on the November object
- CORRECTION. In Notes 18 I proposed a short job: write (1698) for the November object. It is already there. next-plan-2579-astra63.md:234 (5.3): m = 0 => 1 <= C(2^-4j + sum_i 2^-4|i-j| S_i) for every j. Its check says HOLD (next-plan-2579-astra63-check.md:94-98, 529). I re-derived it from P (6.3) with D = 2 and plan (1): VERIFIED given those two. (Weights: shell i >= h costs 2^{4h} 4^-i rho(I_i) ~ 2^-4(i-h) S_i; shell i < h costs 2^{4(h-i)} exp(-2^{h-i}); then the triangle inequality.)
- Since P(u_j) >= c sum_i 2^-4|i-j| S_i, (5.3) says: P(u) small at ONE late scale => gap, on the November object, with no bound on y. The converse is immediate. So on both constructions the record already has "gap <=> the polynomially weighted curl reading is small at one late scale".
- What (2446), once transferred, would add for line P is only this: the polynomial weight may be replaced by the exponential weight inside y. That is a change of the test function, not progress on the infrared estimate.
- What FO.1 adds on the November object (my own deduction, not in the proposal, not found in the record): S_i <= C_e 4^(e i) for every e > 0. (a) The sparse peaks S_i = 4^i/k^2 at i = floor(2.5^k), kept as an allowed scenario at next-plan-2579-astra63-check.md:117, are excluded. (b) In a gapless phase every window |i-j| <= e j + K(e) contains a shell with S_i >= delta, delta independent of e. (c) The floor (8.2) improves from exp(-C sqrt(log t)) to exp(-o(sqrt(log t))). None of these gives a gap.

## Notes 21: the sign of the light-ray integral, second pass (transfer.md 22042-22900). This REPLACES the "SIGN, NOT verified" item of Notes 12
Given = (1159) smeared bounds and locality, (858), (917)/(918)/(921) calibrated expansion, (909)/(1111) free leading term, and the October tile cost `O/CellsPacking` 68-79, `O/LogFees` 53-69 (cited there, not replayed by me).
- (1254): VERIFIED from the tile cost. Tr(A*A)^(l/2)/Z <= B_m^l gives a Schatten bound; Hoelder on the circle; <W,(X_t* X_t)^n W> <= C_W B_m^(2n) on a dense set gives ||X_t|| <= B_m; t/a_m <= C(1+log 1/t). (1255) follows. The transfer of the product bound to the limit (deck argument (1071), `O/CardsPressure`) is taken from the text.
- (1256): bookkeeping VERIFIED (choose d with (d+1/16)(1-b) large; retained blocks cost (r/t)^i). The microscopic price (1257) is an October input, NOT VERIFIED.
- (1260): VERIFIED. Counting bound sup<B_V> <= C(1+w+D)^a + (same with K lowered by eta); zero for K < eta; radial and angular Sobolev on the vector rotated back, so no factor |r|.
- (1261)-(1263): VERIFIED. Two decreasing arms give S * S^-2; crossed order needs exterior energy >= cD; Taylor error D^-2 (D^-3/4)^(2J+2); sum over packets o(Q^-2).
- (1264)-(1268): VERIFIED. Two real descriptions by contour shift in the boost; spectral cap (aR)^(1/2); K^4 weight gives a^(5/2); S * S^(-5/2) = S^(-3/2).
- Passage from the vectors W to V (CLXXXVI.3): VERIFIED as an argument (three lines on |Im w| < pi/2 with a favourable real edge on each side; signed approximate identity; two-constants bound; positivity of jets propagated by Taylor series).
- (1269): VERIFIED (near part M^((-1+delta+4eta)/2) r^-6, far part r^-6 M^(-4eta+eps), the high positive transfer commuted out at spacelike separation). (1270), (1271) (two constants + Hahn-Banach), (1272), (1273), (1274) (telescoping shells, loss (d/d_j)^(1/2)): VERIFIED.
- (1275): VERIFIED given (1256) at m = 3 and "no invariant label of degree 1 to 3". (1277) orientation signs, odd tests, (1278), (1279), (1280): VERIFIED. Covariance of the tip prescription under boosts (CLXXXVIII.3): argument followed, no error, not redone in full.
- (1281)-(1282): VERIFIED (Q^2 d^2 Z^eps (d Z^eta)^(i-4), d = Z^-lambda). (1283): VERIFIED. (1284)-(1286): VERIFIED (S * S^-1/2 * (h/Z) * r_h^-6 * sqrt(h/(SZ)) = Z^(3/2) h^(-3/2)). (1287)-(1291): VERIFIED power by power, including (1290) and the choice Z = S^theta.
- (1292)-(1295): VERIFIED (again).
RESULT: "integrated null energy >= 0 on Euclidean words" is a correct deduction from the listed October inputs, as far as I can tell. The remaining risk sits in those inputs, not in the light-ray argument.

## Notes 22: null-plane sum rule, second pass (transfer.md 22905-23460)
Given = Notes 21 and (975) (infrared use of the engineering bound, not re-derived).
- (1299), (1300): VERIFIED (shell bound S^-3/2 against graph norms; form commutes with K; norm <= k ||g||).
- (1301)-(1303): VERIFIED (S b_*^-2 r^-3 = Z^(1/2) S^(-3/2); doubling sums R^-1/2 with M = R^2). (1304): VERIFIED (spacelike since 4|ds dv| <= C R^-1/2; total = K by (1243)).
- (1306): VERIFIED (multiplier D times D^(-5/2) times D^(-1/2) per transverse point; area T^2).
- (1308)-(1312): powers and logic VERIFIED; the line S >= Lambda of (1309) uses (975), not re-derived.
- (1313): VERIFIED by algebra. (1314)-(1318): VERIFIED as powers and logic.
- (1319)-(1321): VERIFIED entry by entry. (1320) needs the connected o(1) of (1272) at fixed S and dominated convergence in S: fine.
- (1322)-(1326): VERIFIED (fourth-power test, 24 v v v v f^2, factor 48). (1327): VERIFIED as powers.
- (1328)-(1331): VERIFIED (bent charge surface, errors C Z/R and C (Z/R)^(3/2) against R^-1/2, alpha >= 99/100). (1332), (1333), (1305): VERIFIED. (1335): VERIFIED by algebra (L K = M^2 + P_perp^2).
- (975) (boost chosen per transfer patch, commutator count, u^2 min(1, u delta^-3/2)): VERIFIED. So (1309) has no open input except (1255), (1159).
- (1347)-(1356) (excess infrared mass gives a spacelike reading >= c u^4): read, powers of (1351)-(1353) VERIFIED.
- (1357)-(1365): VERIFIED, including (1361)/(1362): Z^-4 Z^2 Z^(3-g) = Z^(1-g), (1363) S^-1 (1+sqrt(B/S)), total Z^(-g+2 eta').
- (1491)-(1505): VERIFIED. First line of (1491): connected comparison at fixed plateau S, vacuum arm O(S^-1/2). (1492): W^-1/8. (1493)-(1496): prices sqrt(Lambda)/M, S^-1/2. (1498): o(|q|^2) forces order at most one. (1500)-(1504): the null rotation y_j d_s + 2 v d_j is a Killing field of -4 ds dv + dy^2; edge prices sqrt(Z) R^-3/2 and 1/R against o(sqrt Z). Hence (1490) [A(f),[L,A(g)]] = 2A(grad f . grad g) holds given Notes 21.
- (1539)-(1545): VERIFIED (cap powers 5/2, 2, 3/2, 1; prices R^3 S^-2 and R^2 S^-3/2 at S = R^(2-d)).
- (1546)-(1566): VERIFIED. Balanced price Z^-2 Z^(1/2) Z^(3/2) = 1; (1551) Z^(-g+2e); finite list of arms compared with tensor products (1559), telescoping to one outer plateau of vacuum norm C/D; energy identity (1560) from (1490) and the iteration with B_j = (1+n) e^(D0 (j+1)). (1562) t^-2, so j >= 3.
- (1569)-(1588): VERIFIED. (1570): the plane point must have v between v_U and v_Y, so the double commutator has bounded range, zero if v_Y < 0 < v_U. (1571) algebra. (1574), (1577), (1580): powers. (1581), (1585): finite speed. (1582)-(1586): o(Z^-1/2), then norm multiplier Z^(3/2). (1588) t^-3, so j = 4.
RESULT: the null-plane block CLXXXI-CCXXVI (1241)-(1595), as used for (1595), (1655) and later, is a correct deduction from the October ultraviolet inputs, as far as I can tell. Not read in it: 23462-23590 (CXCVII) and the parts of 23939-26165 not needed for (1490)-(1505).

## Notes 23: the trace identities with contact terms (transfer.md 37769-38372; first read this session)
- (2148)-(2153): VERIFIED given (1532), (1576), (1648), (1590). (2151) recomputed; balance r^2 e^(-2+2g) + e/r at r = e^(1-eta).
- (2154)-(2156): VERIFIED by algebra from (1897), (1839), (1649), (1895), (2148).
- (2157) C(g) = -4 L_z P h z: VERIFIED in constant and sign by my own computation: (2159) with d(x) = -6 pi x^2 F^(sqrt x), int d dx/x = 24; jump (2160); half-line factor W(RK)/(iK) in the convention T(s) Omega = e^(-isK) T(0) Omega; matrix rule (2163) = -(2/3) times 2 h^2 mu/(2 pi)^3; column (2167) (|r|^2 - 5s + 6 s^2/D); prefactor -1/(6 (2 pi)^2); limit J_0 -> P. The cutoff estimates (2165)-(2168) were followed, no error, not redone in full. So "contact terms with P != 0" leaves my list of unchecked steps.
- (2173): VERIFIED (both sides (8i/3) m h L_1 P I_1). (2170), (2175), (2176), (2172): VERIFIED by algebra.
- (2193)-(2198) (no trace error => B_j = -d_m^2 - (1/m) d_m + j^2/m^2 and rho_2 = c ds exactly): VERIFIED by algebra.
- (2200)-(2212) (bounded ring price => doubling bound): VERIFIED. (2205) uses 24 tau(g) = <d, lambda^2 Phi(g)> (my numerical check of (1646)). (2208)-(2211) recomputed. Contradiction a_0 + c/2 = 1 against 16 a_0 + c/2 <= 1/2: correct. (2213)-(2218): logic followed, no error found.

## Notes 24: the exchange identity (transfer.md 27753-27900, 27986-28210; first read this session)
- (1603), (1607): VERIFIED by algebra. Direction of the second null vector in the first frame: d_z = (|r|^2-m^2)/D, d_i = -2 m r_i/D, |d| = 1; the three columns (3 d_z^2 - 1)/2, 2 d_z d_i, d_i d_j give exactly the displayed coefficients and the displayed large-mass subtraction.
- (1606), (1608), (1609), (1604): VERIFIED as an argument. The two integrated directions meet at one doubly spacelike point (k^2 = -|q|^2, (p-k)^2 = -|r|^2); the remainder of each splitting has opposite half-line supports, so it is a polynomial; a scalar output needs no rotation matrix; test functions vanishing near 0 kill both polynomials. The distribution technique (smoothness on the doubly spacelike set, restriction to the null plane by rotating the frame) was followed, no error, not redone in full.
- (1610) with a massless scalar pole in the output: argument followed (cocycle of the splitting is polynomial in the null rotation; a quotient by |w|^(2N) that is smooth at w = 0 is polynomial). No error found.
- (1613), (1616), (1617) (spin-two output, opposite angular orders): VERIFIED by algebra (Phi(f o E) = -c_+ h_A and G_R recomputed from the Bessel transform; first column of the frame change recomputed). (1628)-(1630): VERIFIED. Neither is needed for (2446).

## Notes 25: the remaining named inputs of (2446) (transfer.md 29605-29860, 30790-31275, 33700-34041; first read this session)
- Large-annulus estimate, end of CCXLIV.3: ||E_w (M'_R - a) E_w|| <= C (w/t + (tr + (tr)^2)(r/R)^(1/2)): VERIFIED. (1711) from min(1, l^2 P^2)/P <= l; (1712) exact by the two commuting displaced copies; energy >= 0 for both signs of t.
- (1778)-(1781) (local events at bounded energy): VERIFIED. The six null maps send the upper half-plane to itself and i to A_j + iY; Poisson probability of the interval >= c b/y; Jensen; choice of lambda; then the large-annulus estimate.
- (1796)-(1802) (gapless => weighted geometric mean of v^5/d(v) bounded): VERIFIED given (859), (861)-(862), (1159). (1801) recomputed: sum (j+1) 2^-j = 4, B = 1 + 20 log 2 + 2 (z(v) - Z_*(2v)). The last step (d(v) = o(v^5) => gap) I get directly from (1698), without (870): P(u) <= C sum over dyadic v >= u of (u/v)^2 times I_2(v)/v^4 -> 0.
- (1938)-(1942), (1949), (1950): VERIFIED by algebra (K(x,x) = J_1(x)^2 from the Bessel equation; limits c_M and 2 c_M). (1943), (1944): VERIFIED.
- (1948) (sign of the kernel): argument followed; numerical test below if run. (1951)-(1953): VERIFIED (cross term gives the integral of min(R, 1/m), at most C (1 + sqrt M), absorbed).
- (1954): VERIFIED (cosine transform of K_0, 6 s times the integral of r K_0 times Delta g_R equals (s+R^-2)^(-1/2) - (s+1)^(-1/2)).
- Items 1-5 of CCCLXI.2 (lines 43665-43679): re-read. Tightness from fourth moments of lambda, centered first moment given lambda, second moment only as an inequality, disk bound (2449), waves by norm limits: VERIFIED as arguments given (2203), (2403), (1532). This removes "compactness / extraction of limits" from the unverified list.
- (1882)-(1885): VERIFIED by algebra (A_0 = half the difference of the inverses of D+2 and D+4; the K_2 integrals leave exactly 2 K_0, so the incoming coefficient is 2 Kh; Hankel integral 1/(s+x)). (1880), (1881) are not used for (2446); read only.
- NUMERICAL CHECK (mine, pure Python, step 0.002): K(x,y) = J_1(x)^2 + x J_1'(x)[H(y)-H(x)] has minimum +3e-12 over x <= 100, y >= x (zero only at zeros of J_1), K(x,inf) >= 0.36 min(x, 1/x), and H(x)^2 - int 2w (H(x)-H(w))^2 dw = J_1(x)^2 to 1e-11 at x = 1, 3.8, 7.3, 20. So (1938) and the sign in (1948) PASS.
- (2218)-(2220): now read to the end; logic followed, no error found.
- (1597) (trace tail with a squared logarithm): VERIFIED given (1469). (1598) (speed exactly one): VERIFIED as an argument.
- (1521)-(1529), (1532) (size obstruction for light spin two, transfer.md 26612-26790): VERIFIED. Frame algebra (1526), (1527) recomputed (alpha^2 + u^2 = 1; the leading parts of the two polarizations have opposite weights); weight rule |j-j'| <= 2 leaves (2-j)+(2+j') >= 2 powers of m/|q|; Fourier-series multipliers give the operator norm; disk bound z^2 (1 + log 1/z). The statement that the rotation of the common plane acts on the distribution was followed, not redone.
- (2177)-(2183): VERIFIED (Y'' = 8E against |Y'|^2 <= 16 (E - Delta^2 N) Y).

## Notes 26: an explicit profile showing that FO.1 does not close the join (mine; positive spin-two spectral measure only, not a quantum field theory)
- Shells i >= 0 at mass 2^-i, S_i = 4^i rho_2(shell i). S climbs slowly (power of i, the kind of growth build.md:13897 allows), reaches a peak H_k, is zero for d_k = 2 ceil(log2 ln H_k) + 2 octaves, restarts at height 1, climbs again, for ever. No gap.
- Checked numerically with the true weights (1+s/u^2)^-N, peaks 2^80 and 2^88, dips of 14 octaves:
  - FO.1 holds for every tested N = 1.5 ... 256 and 1-alpha = 0.5, 0.2, 0.05 with finite constants. For large N the constant needed is about 2^N times a moderate factor (N=16: 65536; N=64: 1.8e19); a factor 2^N is forced anyway by gapped free theories.
  - (5.3) of next-plan-2579 holds with constant 1 (min over j of sum 2^-4|i-j| S_i = 1.07).
  - y in the middle of the dips is 4e-6, above exp(-3 sqrt(log M)), so P's (8.1)/(8.2) are respected. As H_k -> infinity, y -> 0 along the dips.
- So FO.1 for all N and all alpha < 1, together with (5.3) and (8.2), is compatible with "liminf y = 0 and no gap". Caveat: the constants are mine; the universal constants of FO.1 are existence results and are not computed in the record, so I compare forms of inequalities, not numbers.
- Reason in words: FO.1 limits climbs, not falls; a high value just before the dip pays for (5.3). (2405) forbids the high value itself. build.md itself says (end of FN, just before 13869) that finiteness for every exponent below one cannot be iterated into the endpoint.

## Notes 27: what a transfer of (2446) to line P's object would consist of
- Present in row 2453's notebook `record/ym4d-fresh-attack-astra63/build.md` on the November object (I read the statements, I did NOT check the proofs): ultraviolet bound (3126) 47742; centred positive transverse measure and second moment (3148) 48157, (3163) 48489; no mass at zero radius (3186) 48883; wave support (3193) 49016 and exterior data (3196) 49047; trace gain at small radius (3199) 49068; exchange with all spin outputs (3508)-(3510) 53246-53297; the a-type integral bounded by B_* (3504) 53208, i.e. only AFTER the wanted bound is assumed.
- Absent there: the closing argument, i.e. transfer.md (2359)-(2400) (slow growth excluded by the sign of the a-sum) and (2446)-(2459) (power growth excluded). The notebook's last words on it: "No all-resolution bound yet", "Seek a positive combination ... to control the unbounded-shear alternative" (CHECKPOINT.md, end).
- I see no obstruction to such a transfer, and I did not do it. Until it is written, "y is bounded" is not available for line P.

## Notes 28: line P's own proofs, sections 3-8 (plan-2569-P-astra63.md 77-512; re-derived this session).
- (3.4): VERIFIED (volume count (delta/a)^2; energy ladder of 1 + B/(ca) steps). (3.7): powers VERIFIED (b^2 * delta * b * a^-1/2 = b^4 sqrt a). (3.1) is not needed for the bounded case.
- (5.5): VERIFIED ([C,[K,C]] <= C r^2 R^-3; positivity of K_+- for both signs gives slope C sqrt(E) r R^-3/2; integral from 1/E gives C E r). (5.2): VERIFIED (inverse of 1 + lambda S, density of time tests, lambda S - (1-R) = (Q-1) R (Q-1) >= 0).
- (6.1), (6.2), (6.3): VERIFIED given (2.2) and (4.1).
- (7.3)-(7.6), (7.1): VERIFIED given (4.1) (k = Lambda^(1/3), r = eps/k, r^2 Lambda = eps^2 k; polynomial factors in Lambda are absorbed).
- (8.3)-(8.7), (8.1), (8.2): VERIFIED given (4.1) and plan (1) (boundary map with height c_mu(|theta|-mu)^2 s; S_j - S_(j+1) = (1-q)D_j; Z_j <= C(1+D_j)^2, so sqrt S_j drops by a fixed amount per octave).
- Plan next-plan-2569-astra63.md, section 5 (352-520 and 196-352): (2), (6): VERIFIED (time and space reflection Schwarz, log-convexity of ||A^j v||). (12): VERIFIED (contour shift i lambda sqrt(1+tau^2); exponent (w-k)H + ck/H + time density gives at least sqrt((1+w)(1+(w-k)_+))). (13): VERIFIED given (11), (12) (boost b = sqrt(h/D_0), band C sqrt(h D_0), 2C' delta < c_2). (16): VERIFIED (B_0 = 4^5, R_j = 4^(j+1), N = 20, z_(j+1) <= K B_0 (z_j^2 + eps^2)). So (3), (4) and (1) hold given the full-space comparison m_phys >= m_W/2, which I checked only in its October form (837).
- (17)-(22): VERIFIED as an argument (identity U = (1-m)U + mV + m(U-V); error-function tail exp(-c h); kernel (20) off zero; block sum). (23): VERIFIED, all directions.
- Followed without redoing in full: the distribution details of plan 5.3-5.5 and 5.10.3-5.10.4, and the rotation identity (11).
- RESULT: the bounded case of B3 (y bounded late and liminf y = 0 => gap) is now re-derived from the laws of the release as P and the plan quote them, not only from the inequalities (6.3), (7.1), (8.1), (23).

## Notes 29: closure scan of citations, and the next level down (this session)
- Method: every equation number and section name cited in the blocks of (2405), (2411), (2446) was followed recursively through transfer.md (about 360 sections), and the cited places that I had not read were listed. I read the ones that carry weight and ran the scan again until only side branches were left. NO verdict changes.
- (936), (937) 17151-17200 (the stress words are generated by the momentum densities): VERIFIED given the two-letter slab with its continuity at equal times. The off-diagonal block of J_00 commutes with H, then with each M_i at a different point, kills the vacuum, so kills every word.
- (941), (942), (944) 17232-17300 (boosts): VERIFIED. (939), (945)-(948): VERIFIED with constants. (954), (955) 17395-17460 (locality at long spacelike separation): VERIFIED; numerically the branch point is exact to 1e-15 and the edge margins are inside the claimed 7 and 36.
- (969)-(977) 17635-17760: powers VERIFIED. (978)-(985) 17772-17960, the second route to (1698): (983) VERIFIED (by hand and numerically), (985) VERIFIED, span argument for (980) followed.
- (843), (844), (847), (903) VERIFIED. (903) already says on the October object: b(v)=O(v^5) if and only if rho_2((0,y])=O(y).
- (920) 16873, (1103), the expansion of V at y=-2se, (1109), (1110): VERIFIED. (907)-(919), (921)-(925), (1070), (1071), (1072)-(1112), (1254): read, logic followed, no error seen. They rest on named lines of the October release. The release files are NOT in this folder (only oct-choices.tsv and oct-source-objects.tsv), so no quotation of a release line could be compared with its source.
- (1062) 18969-19004 (grid interpolation: every node weight at most 1, error (C N h)^(2N) with N about T and h about T^-8): VERIFIED. (1054)-(1061): read; they rest on release lines (`O/LensesMantle`, `O/LogFees`, `O/LogPricePlot`).
- (1811), first two comparisons of CCLIX.1 (31337-31371): VERIFIED. (1812), (1813), (1372)-(1380), (1639)-(1644), (926)-(935): read, not redone.
- (1172), (1191)-(1192): VERIFIED. (1228), (1335)-(1344): read, not redone.
- What the last scan still lists as cited but unread: lattice measurement tests (CXVII-CXIX, CXXIX-CXXXII, LIII), the three-point branch (CLXIX-CLXXVIII), the finer trace asymptotics (CCXI-CCXIII), pressure tests (CCLVII, CCLXI, CCLXVI.2, CCLXX) and the flat-case number (CCCLIV-CCCLVI, CCCLIX). From the lines that cite them I judge that none carries the proof of (2446). This is a judgement from citations, not a proof.
- Consistency test of the ultraviolet input (mine): (814), (909), (1469) say that log(1/r) r^4 Theta tends to -F^2/4 and that the trace pair times r^8 T^2 tends to 3q/pi^4. Asymptotic freedom gives beta/(2g) = -1/(4T) and <F^2 F^2> = 48q/(pi^4 x^8), hence 3q/(pi^4 T^2 x^8), whatever the beta coefficient. PASS.
- Consistency test of the end result (mine, from general knowledge, not looked up): if the infrared is a conformal theory, a_IR <= a_UV and the collider bound c <= 3a give c_IR <= (31/6) c_UV. That is the constant printed below (2431) (limsup D <= 31 c_UV/12, with 2D the density). PASS. So the bound itself is what one expects; row 2456 claims it without assuming an infrared fixed point.

# FINAL VERDICTS
(Conditional everywhere on the two unrefereed OpenAI releases. The hand proofs of rows 2456 and 2467 have no check in the record; P and the plans of rows 2569 and 2579 were checked in rows 2578, 2571 and 2580. "October" = OpenAI-YM-20261028, "November" = OpenAI-YM-20261104.)

**B1. HOLDS as far as checked for the October construction. UNDECIDED for line P's own object, because of a named step: the transfer to the November construction is not written.**
- The statements are where the proposal says: transfer.md (1698) 29499-29512, (2405) 42862-42880, (2411) 42929-42945, (2446) 43616-43862, second derivation 43862-43900. Same operator, same normalisation, same power of t as y (T^10 D_C(T) = 2^10 y(T/2)^2). They are stated phase by phase with common constants, for any simple group, October release. Row 2456 was STOPPED, not DONE; the author marks all of it "unreviewed".
- I found no wrong step. (1698) is re-derived from its base hypotheses. The chain of (2405), (2411), (2446) is followed down to the October ultraviolet inputs, which I did not verify. Four checks on free fields pass, each including a massive case: the exchange row, the trace transform and the longitudinal identities (numerically), the a-type sum rule (exactly, by hand).
- Correction to the proposal: (1698) is one momentum but an integral over ALL times. It is not a reading at one late time.
- Line P concerns the November SU(2) witness and one selected character. On that object the bound sup_b b^-2 rho_2((0,b^2]) < infinity is written down as an unproved hypothesis: row 2453 build.md 53201-53215 and 55155-55159.

**B2. HOLDS as far as checked as a theorem of row 2467 (build.md 13869-13899), on the November side, one pure phase. It is NOT a usable substitute for "y is bounded".**
- FO.1 bounds LATER readings by the present one. The join needs the peaks BEFORE a dip to be bounded.

**B3. HOLDS if y is bounded on a late tail. BROKEN with FO.1 in its place, at plan-2569-P-astra63.md:393 and :403 (M(t) may grow) and build.md:13897. BROKEN as to "the whole family of rows 2514 to 2583".**
- Bounded case: directions, rho, L_0, t_* and the excited-to-excited terms are in order. P (5.1)-(8.1) and plan (1), (17), (23) are re-derived (Notes 28). Two other short derivations give the same.
- FO.1 case: explicit profile in Notes 26. What FO.1 really gives with (8.1): y(t_k) <= exp(-c sqrt(log t_k)) along a sequence implies a gap.
- Scope: only D (and I with D) of row 2524 and E, P of row 2569 speak about the size of the curl reading.

**Novelty. BROKEN.** The join is already in the record; only the pointer to row 2456 is new.
- "bounded y closes P" and "E with y bounded late <=> gap": plan-2569-P-astra63.md:393; plan-2569-P-carbon-check.md:17, :78, :225. The same check, :265-266, refuses to change the obligation to "y is bounded".
- One small late reading implies a gap: transfer.md itself (29510, 42870, 42934, 43907, summary 215-262).
- A one-scale criterion on the November object with no bound on y: next-plan-2579-astra63.md:234 (5.3), check HOLD at next-plan-2579-astra63-check.md:94-98 and :529.
- Value of the missing bound already judged: row 2480, library/check-november-pressure-carbon.md:317-374.
- No log row 2441-2590 and no plan 2498-2583 cites (2446), (2405), (2411) or FO.1 (substring search).

**Value. Low. No long run.**
- Gain if everything holds: line P becomes a theorem on the November witness and "gap <=> liminf y = 0" holds there. That is one more equivalent form of the gap; both objects already have such a form with a polynomial weight.
- Nothing in the package distinguishes Yang-Mills from a gapless theory: every statement is also true in free Maxwell theory and in Banks-Zaks theories, where y stays away from zero.
- Missing for a mass gap: the dip itself, liminf t^5 sqrt(c(2t)) = 0, an infrared estimate on the actual Wilson measure. That is line E, stopped at K4 after two rounds (test-registry.md:56).
- If (2446) is ever to be cited: have its October ultraviolet inputs checked first, and write the transfer of Notes 27. A bounded job, for bookkeeping, not progress on the gap.

## Steps not verified
- Every line of the October release on which transfer.md rests: the files are not in this folder. The inputs that carry weight are the energy bounds (858), (1159), the ultraviolet limits (814), (906), (909), the tile cost `O/CellsPacking` 68-79 behind (1254), `O/CardsPressure` behind (1071), and the renormalisation-group lines behind (1072)-(1085) (`O/LogFees`, `O/SouthMerman` and others). No Lean file of either release was replayed.
- Hand steps of transfer.md that I read and followed without redoing them in full: (907)-(919), (921)-(925), (926)-(935), (1054)-(1061), (1071)-(1112), (1254), (1257), (1335)-(1344), (1372)-(1380), (1469)-(1474), (1639)-(1644), (1812)-(1813); cutoff estimates (2165)-(2168); covariance at the tip CLXXXVIII.3; distribution technique of CCXX.2 and CCXXVIII.2, .4, .5; (2213)-(2220).
- build.md of row 2467: BE.2 density argument, BG, BH, BI.3, BJ estimates, DH.2-DH.3, constants of DL.2, extraction DJ.3, FH.1 in detail, (FI.2)-(FI.7), J.1, AT.3, AP.5.
- Line P and the plans (Notes 28): the source chain for (2.1)-(2.2) (release files named at P:36-60, not opened), the full-space comparison m_phys >= m_W/2 on the November object (cited there), the distribution details of plan 5.3-5.5 and 5.10.3-5.10.4, the rotation identity (11). The rest of P sections 3-8 and of plan section 5 is re-derived.
- Row 2453 build.md: no proof checked, statements only.

## Not read
- transfer.md (54255 lines): almost everything before 14329; 14691-15054, 15124-15399, 16076-16399, 17481-17599, 17961-18886, 19005-19059, 19801-20494, 20603-20724, 20801-21059, 21106-21498, 21523-21599, 21701-21817; most of 24114-26079; 28587-29231, 29861-30774, 31012-31085, 31276-31336, 31401-31699, 31861-32559, 33021-33669, 34176-37768, 39126-42028, 44046-54255; a few named places inside these ranges were read. An earlier version of this list forgot the gaps between 14691 and 21817. A word search found no later retraction of (2446).
- build.md of row 2467: everything outside the sections named in Notes 5-7.
- build.md of row 2453: only the places named above.
- FINISH rows 2441-2590: by substring search, about 25 of them read in short form.

## Housekeeping
- In an earlier session I wrote one temporary outline file outside this folder (/private/tmp) and deleted it at once. No other file than this one was written. Nothing under record/ was changed, nothing was sent anywhere.
