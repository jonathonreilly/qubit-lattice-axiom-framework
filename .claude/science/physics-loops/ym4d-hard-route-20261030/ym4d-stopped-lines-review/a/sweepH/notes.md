# working notes (scratch, sweepH) -- G:=GOAL.md line, P:=parts/gap.md line, R2:=thread-readme2.txt line
Read so far (23 Dec): BRIEF, R2 all 504 lines, GOAL.md all, parts/gap.md lines 1-680 (State of attack), 1495-1694 (13 open obligations 1507-1591 + requests),
 check-r63-opus all 525 lines; check-tr42-fable lines 1-273 of 667 (rest TODO from 274).
KEY FACTS
- check-r63 (row 2487): MA63 repeats PH1/LG1 plateau (true for photons); CR62(2), FR62(7) open inputs "of gap strength"; massless control has G~(S/log S)^3 (delta=3) fails. OA60 range 0.72 below 0.816.
- check-tr42 (row 2479): TR42/RF42 chain HOLDS; log Z_{n/2}=O(1) is true for massless => no gap content; log Z_{2u} is separator.
ROUTES seen (ref):
 1 one-box P5/P6: G566, R2:473-479; replaced G564 (16 Dec "Prioritize physical-period estimate in GA30")
 2 stress/shear note 06 detect.md: R2:489,493 ("separately pursue the shear approach of Note 06")
 3 two-patch slab.md R2:490 ; 4 outside.md R2:491 ; 5 bridge.md R2:492
 6 passing-seed packet bounds (rounds 9-16) R2:412-457 ; J9.1 seed
 7 center/adjoint sign-code decoder rounds 17-29 (F20,S19,D19,TR28,MA29) R2:338-346,389-412 ; left at MA29.3 signed continuous term; R30 switch GA30
 8 anisotropic/Hamiltonian PB22 IS22 CT21 R2:386-396 : chi-square exp growth
 9 color erasure CP24 TL25 TG25 AG26 CB26 CP26 KB27 HJ27: cross-color angle R2:348-363
 10 reverse endpoint info LP25 L29 RQ26 RAD50 SEAM50: R2:121-122, 353,357 ; RAD50 reverse info extensive >= c(n/j)^3 at sqrt(beta)>=C j^4
 11 MC35 calibration + GA30 heat (GA30.5) R2:303,337; VH45 excludes C*|log zeta|<3-delta R2:200
 12 PH35/PH36 Fisher zeros signed R2:297,302 ; G562
 13 charged sector/twist ES36 GAS37 TW37 VT44 OT44 TH44 R2:219-220,288,291 ; G560,G490 "Revisit the trajectory approach if most planes can be read.."
 14 noisy crossing CE37/PA37 -> gapless (adverse calibration) G552-556
 15 LC43 neutral seed 1e-5; NT43/PW43/EH44 exclusion windows; G500,506
 16 EL45/EC45 stochastic localization abandoned G464
 17 PC46..PR49 two-level (H<=2+..) DP48 det, TS48 drift, NE49 integral, RD49
 18 PH49 retune  R2:133 ; G360
 19 SP48 macroscopic cells R2:158
 20 EX50/DY50/SC51 scalar readings; JD50; MAT50; CC50
 21 BP51/HS51/CR52/FC52/PO52/OS53/HC53 stationary component ineq; CR52 lambda_j<=alpha j alpha<1/3 ; LB51 obstruct
 22 AS53 slab redraw (ratio 20/31 vs 1/2) ; PS53 closes common power shortcut G266
 23 MA53/MA54 cone+swap law; AW54/SL54 constant 0.45806652 ; MW54 ; ST54 light-ray support; GS54
 24 TN54/RT54 forest removal, ND54 divergence; HD54 heat 1/44
 25 PB55/OF55 four-arc 1/sqrt2; SC55 LR55 DS56; RC55
 26 sparse walls SW56 WA56 ST56 OP56 BS56 FI56 EN57 (|log u/v|<=4/5 or 6/5); MT56 obstructs permutations
 27 CR58 force / OF58/CHC58 ; CR59 two tails; MA59 exchanges; CR60 (annulus retired G208)
 28 MA57 last crossing + rare-return (SW58, CR60(2), rounds 111i,114i,157i-165i)
 29 OA60-OA64 BX64 signed pressure complement; retire absolute winding sum G204; SG65; 99-111i: BS99 WP99 SP103i DP103i AP106 AR106 PW111i VS111i
 30 FR62/CI62 noise identity; 31 residual s_* at fixed coupling rounds 72-99,122i-132i (killed by UC129i: residual 0; UP132i n^-1/11 uniform in beta, space first)
 32 FL64/DE64 endpoint j(0) rounds 64-75,171i-182i ; rate ceilings beta^{-1/2-..} (short tuning)
 33 slow sectors/scans RU105 IC106 CF106 PF106 TC106 (P388-390 "Retire that scan infimum")
 34 common observation CG98 PR98 EH98 OC99 (P398-414)
 35 STEP117i AP118 ST134 DL133 crossing134 return135 SP136 (one neutral seed => rate)
 36 FP136/NP137/CR137/G4/SC138/FR138/FD138 signed forecast at AP138 crossing (P210-300)
 37 PU142/CP142/RW142/TH142/MP142/frontier142 (P184-206) : C_{2t}/C_t^2>=.50175 at n=64t
 38 November family 143i-150i: no preassigned constants (G82-86)
 39 145 (2) two uppers A,G ; 151i-156i erasure of cubes HX156i LD155i
 40 IM148i inverse plaquette moment 5/4
 41 132i small-power doubling continuation 0<p<1/11 : retired at strong coupling (G88 "Retire the 132i continuation ... as a universal test")
 42 heat power 2/15,5/36,29/208,.1395,.1485,.1833,.2119,.2151 (G22-56,P58-92,264)
 43 signed difference SD167i/SV168i/LF168i/OP169i
 44 grid/wall loss 178i-182i
 45 ER171i/MI171i/OL171i six faces, DM173i two-sign, OS176i PN177i TR177i covariance trace-norm power d^-1/28
13 OPEN OBLIGATIONS at P1507 endpoint-rate, 1515 pressure-complement, 1526 matched-edge, 1533 noisy-period, 1539 compact-test, 1545 force-rate, 1551 joint-heat, 1557 subcubic-heat, 1563 surface-loss, 1569 grid-loss, 1575 last-crossing, 1581 rare-return, 1587 thermal-tails
FA 274-667 read: FA:307-319 RF42 conditional; FA:387-404 build.md Thm 243/(603) prior consumer of ANY power saving (unverified); FA:438-446 S1a=>H-TR42 only for C_*>=(3-delta)/m; FA:463-498 no member separates H-TR42 from (2567);
FA:572-592 MC35 first crossing beta_m>=c m : off AF trajectory (beta~0.3715 log m); probe norm ->0 on AF trajectory; zero physical volume. RH41(3), MC35(11) upper end, existence of crossing not checked.
PRIOR round decision notes read (decision sections) 40-57, 72-93, 97, 99, 103,107,111i,114i,117i,122i,125i,129i,132i,138i,143i,146i-183i. path prior/roundN.md
 round111i:40 "The next decision is whether the joint difference can be summed over all displacements at fixed coupling before taking norms." -> round114i:11 "The first attempt at summing two separated boxes from PW111i (2) alone pays for all partner positions... No failure of signed summability follows from either loss."
 round87:9 "a bound uniform in spatial size on a finite interval deserves priority"
 round107:12-13 scan failure "leaves the physical loss open"
 round129i:14 "Even zero residual leaves the positive rate of the pressure difference."
 round132i:12 "A massless power or a slower subexponential surviving the proposed iteration defeats the implication."
 round138i:9 late doubling bound "A failure at small inverse coupling would invalidate a proof for every coupling. It leaves the physical large inverse couplings open."  <-- so 132i continuation NOT refuted at large beta
 round149i:9/round150i:9 OP149i tensor test left; round151i:10
 round152i:9 "A separate moment estimate suppressing their simultaneous alignment could reopen this attack."
 round153i:10 "Reopen with a cost on the same vectors before the absolute sum."
 round156i:7 odd difference; round162i:8 prioritises whole trace; round166i:7,9 "The competing route was to reveal the last angles.. Reopen with a bound on changes in the same reading under the conditional redraws"
 round167i:9 MA53 finite-cylinder reopen ; round168i:9 "A scalar estimate permitting a massless gas is insufficient"
 round174i:7 DM173i first test fails, switch to matched-edge ; round175i:7,9 two attempts fail "Neither attempt disproves contraction under the unrestricted Wilson law"; :13 move to identification
 round176i:9 mask contact test ; round177i:10 trace-norm covariance -> TR177i ; round178i:9 screening gauge rotations; round179i one-grid late shift ; round180i:9-10 rank/endvector ; round181i ; round182i ; round183i:9 test d_a(h)+d_b(h)<=C s^3 h/n^6 in the short-pressure window (running)
FRONTIER142 (F/frontier142.md): b_j = first crossing where U_j=Tr R^j-1 on (2j)^3 reaches d=delta/256; (2) lines 23-32 all l>=2j contraction e^{-q/j}, q>=log(1/delta)+2. line 57: b_infty=lim b_j, "allowing infinity"; [0,b_inf) is exactly first component of positive rate -> b_inf=infinity IS gap at every coupling (false for U(1) Coulomb phase). lines 76-77 two next steps: (i) beta_m^per <= b_{ceil(Km)} some K>4 ; (ii) positive fixed-window reflected return at b_j. "The ordinary first crossings provide a rigorous target for a local lower estimate, not evidence for its sign" line 85. Ising lines line 81-83 show saturation does not give local motion.
 My analysis: (ii) existence of a state at energy O(1/j) would follow from bounded thermal pressure at n=j/2 (input b): Tr'R^{j/2}<=C => E_1<=2log(C/d)/j. so needs input (b).
PU142 sect 5 line 114 "No such Wilson lower bound has been proved."; line 116 "The two-level comparison exhausts further threshold gains"
SOURCES142 lines 13-15 three targets: TP/TH142 decay m^3 v[p(v)-p(2v)] in log^2 m ; MP142 neutral trace upper on November family "Neither upper is established."
SOURCES111i:36 next test separated cubes D(P u Q)-D(P)-D(Q) "The hard unattempted step"; SOURCES114i:52 "requires summing the signed difference over every displacement... Neither calculation controls that sum."
SOURCES103i:50 next test: mixed differences of companion kernels, D partners. "This is a test proposal. Its success would still leave general temporal graphs"
SOURCES117i:22 next: excited sum of table; "The two spectral bounds themselves remain open."
IP103i (sources103i:19-26) pressure window: B=o(beta^{3/22}J^{-1/2}): B^3 a -> pi^2/15, B^3 h -> pi^2/8 (free photons value)
