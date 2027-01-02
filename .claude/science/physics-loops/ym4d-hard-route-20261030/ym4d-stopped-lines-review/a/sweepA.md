# Sweep A: what was live when rows 2453, 2456, 2463 stopped (working notes)

Status: in progress, started 2026-12-23. Short names: FA = record/ym4d-fresh-attack-astra63, MT = record/ym4d-method-transfer-astra63, MT14 = record/ym4d-method-transfer-1214-astra63.

## Reading log
- FA/CHECKPOINT.md (655 lines), FA/plan.md (1163 lines): read completely.
- FA/build.md (56198 lines, 7.5 MB): all 1274 headings, all 786 ARGUED + 2 GUESSED paragraphs, reading guide (lines 1-130), end (lines 55796-56198), a phrase scan of the remaining lines (158 hits), and the exact statements listed below. The PROVED proofs were NOT checked and mostly not read.
- MT/CHECKPOINT.md, MT14/CHECKPOINT.md: read completely. Rest of MT and MT14: pending.

## FA: exact statements read (file FA/build.md)
- (1596) Thm 752, lines 25197-25229: liminf liminf E_Q e(y) < eps_Q => full gap. "This is the version of the local calculation I would try first ... Neither (1596) nor the table test with (1597) has been shown to pass."
- (1362) Thm 649, lines 21641-21675: I_{1+3g*}(P0) < eps_* for the two level-j bands at one fixed P => full gap. "It does not prove the input of (1362)."
- (1466) Thm 689, lines 23152-23191: escape >= delta for all invariant events of probability <= p0 under one noisy redraw on one infinite law => gap. "The unproved input is now (1466)".
- (1282) Cor. 614, lines 20631-20660: shells; "Open step on this route".
- (1667)-(1668) Thm 785, lines 26367-26392: d(T,L) = F(T/2)+F(T)-2F(3T/4); limsup (log L) d(aL,L) < const => gap. "Smallness at the specified times is unproved."
- (2288) Thm 1078, lines 35620-35682: near log-concavity in beta of R_L = log Z(L/2)^2/Z(L), loss C_B < loglog B. "I have no bound of the required size on (2290)."
- (2239) Thm 1053, lines 34792-34851 ("I have not proved (2239)"); (3020) Thm 1405, lines 46122-46165 (precision n^-4 needed).
- (3615) Thm 1731, lines 55119-55159: one low pressure value t^4 p_1(t) <= eps plus a sparse past bound => gap; "the upper pressure assumption ... is unproved".
- (2229) Thm 1049, lines 34652-34686: one sublogarithmic infrared integral of the shear correlator => gap; "I do not have such an estimate".
- (937) Thm 436, lines 15446-15512: t E_2 >= K_* log t on boxes of aspect <= 2; "I have not proved (937)".
- (1943) Thm 933, lines 30312-30318, 30925-30944: limsup E_2(X;X,X) > 0 => a gapped theory.
- (3659)-(3678), lines 55796-56196: last angular step; file ends at Prop. 1762 (3678) without a positive combination.

## MT: reading log and first notes (file MT/transfer.md, 54256 lines, 7.3 MB)
- Read completely: CHECKPOINT.md, asymptotic-plan.md, NormRoute.md, FlipRoute.md, modes-plan.md, crossing-plan.md, null-order.md, null-moment-notes.md, null-sum-derivation.md, all 2029 headings of transfer.md, its reading guide lines 1-900.
- Own answer, line 15: "I have no proof of the mass gap."
- Table "Which estimates are still worth attacking", lines 333-345: every row is a sufficient test with its missing step.
- Preferred last variant, line 39: midpoint cut; one periodic box (time t, side 2t); if the mean squared change of one link-sum estimate, integrated in precision 0..beta, is <= 0.064/(24 t^3), the box passes (2036). "I cannot prove the integral is that small."
- (2044) line 169-175: one integer n>=12 with 2 log Z(n;(2n)^3) - log Z(2n;(2n)^3) <= 0.064 at bounded physical length. "I do not have that bound."
- (2412)/(2405): liminf T^3 p_F(T) = 0 or liminf k^8 w_k = 0. "Neither smallness estimate is established".
- (2074) line 83-99: exterior weight of m+1 different labels <= eta_m. "I have no bound on the indicated exterior weight".
- (2846)-(2848) line 61-79: tail of the zero-momentum neutral list; "I have no estimate of the required smallness".
- (2460), line 233-244: A = A_UV iff gap; gapless phase falls short by a fixed amount.
- (2467)-(2469), line 246-257, 347: three equally spaced stress insertions; limit 1 - A/A_UV.
- (1007), line 713-720: ordinary partition functions at logarithmically short time.
- Unconditional at strong coupling: beta <= 17/20 for the tr/2 weight (line 143-153); mixed couplings |beta_p| <= 0.8245 (line 306-318).
- Infrared results claimed for the matched family (lines 783-813): (742) E >= c exp(-C r^3); (716) E >= c/r^3 at nonzero momentum; (548) gap positive on compact shape ranges; (713) R <= C r^2; (746) twist cost <= C r^2; (761) with growing cutoff.

## MT transfer.md: ARGUED/GUESSED paragraphs after line 900 (654 paragraphs, 316k chars) read completely
Statements of what is open (author's words, line = transfer.md):
- 3917 "even further from a lower bound on E1/a uniform in r as r->infinity"; 4145 "No inequality of the form (195) has been established"; 5195 "Their proofs do not yet supply decay for any of the three" (tests 1-3); 6388 exact remaining task (338); 9956 no order between mean plaquette deficits on rectangles; 13291/13429 area law of the log mass is not a gap; 14316 (761) far from 1/100;
- 14935 "I have no proof of it at large distances in Yang-Mills" (normalized stress triple); 15744 "I have not proved an exponential estimate for either one";
- 17888/18223/18347/18524/18743: (991),(1007), exponential smallness of the spatial thermodynamic pressure = "first open step" (18743), later weakened to liminf T^3 p_F(T)=0 (CCCLII);
- 28139 "first missing step": exponential tail of (1611) without assuming m_T>0;
- 29571 "Any proof that the required smallness holds for pure four-dimensional Yang-Mills must use information beyond this abstract detection argument." (key sentence for question B)
- 33418 no estimate proving (1925); 34056 first obstacle (1951): upper estimate on a real part incl. signed term (1892);
- 35628/35526: strong-coupling gap at beta<=17/20 "supplies no passage to the required running couplings";
- 36823 "I have no estimate achieving the small constant in the middle" ((2081)); 36916 "I have no proof of the required shift bounds on a physical sequence"; 37298 "I have no proof of this middle-interval estimate"; 37544 "unproved on the physical family"; 50547; 51968 "I do not have it" (short-message law); 52324 "I have no proof of the required decay"; 53704 "I do not have (3052)";
- 53910 "It would be a mistake to conclude from the small price of a fixed weak link observation that the unobserved theory is already massive. Even for a massless theory it is possible..." ; 54128 obstruction = sensitivity of a posterior mean to a very distant midpoint, "It has not bounded that cost on the rest of the path"; 54244 "ARGUED, cost not yet paid": U/beta -> 0; still to disclose higher precision and the missing relative frames. LAST LINE 54255: "Missing control of the final precision and relative frames. No Clay solution."

## MT14 (row 2463): CHECKPOINT.md and all 25 short notes read completely (all except reading.md, transfer.md)
The short notes are thinking logs (time stamps 2026-12-15 .. 12-16) for theorems T1-T69 later written in transfer.md.
- ir-bootstrap.md 1-6: "b feedback missing"; sufficient: connected four-point tree bound C4conn <= K R^8 x^3 + one scale where A small => gap; 73, 100-130: explicit counterexample to one-missing-band shortcut (written as "obstruction" in transfer.md 3368-3432).
- velocity-idea.md 21:32: needs "different input before improving log m"; metaplectic-outline 6-9: open attempts at sharper momentum bound (UV/kinematics, no gap).
- neutral-domain.md 24-47: search for explicit W0 (EV-STEP at aspect 2): "Want need quantitative propagation"; 41: "Wanted gamma<=1+c delta quantitative or larger gap forced"; 44: "If U_G>=.5U_Q-.70 delta for delta<=.005 prove aspect-two" -> T61 at transfer.md; NOT finished.
- entropy-ray.md 26-40: aspect-1 (cube) version of rank test FAILS for abstract integer trace models (explicit obstruction, T56).
- uv-momentum.md 3-13 -> T53-T55 written. sa-weak.md 11 -> T67 written: "Next: remove all power losses via SA conditional law on short box, centered cumulants, and get full ratio (527) for arbitrary cubes."
- ultra.md -> T63-T66 written (short distance only).
- ir-divisible.md: idea to rule out a scale-invariant stress sector by infinite divisibility: "Need prove impossibility for stress." NOT carried out (check transfer.md).

## MT14 transfer.md (9044 lines): theorem notes (all headings, all 136 ARGUED + 1 GUESSED paragraphs, all other open-phrase hits read)
- T36 4707-4719 (306): S(T;(2T)^3) <= 1/36, or last fold <= 1/18, for T large => Phi <= 1/100 at a fixed dyadic multiple. Finite cutoff, group independent; an implication only.
- T48/T61 6380-6402, 7899-8011: neutral entrance. Target W0 = 8 th0 + 4 th1 + 2 th2 + th3 <= 50/9801 NOT reached ("I did not get this particular constant", 7903). Proved: th3 <= 2^-80 and th2 <= 1 (520). "nothing here selects the confining branch over the other one" (7926). 8011: the losses preclude 50/9801 by this estimate.
- T54 7041-7084: at fixed physical size no neutral defect can tend to 0 with the cutoff; an entrance level must be a quantitative nonzero number, or the size must grow.
- T56 7174-7185 (469): rectangular counting alone gives no cube (aspect one) threshold; explicit counter-models with 16 log Z(s^4) - log Z((2s)^4) -> infinity.
- T51 6667-6672 (437): given SA, 0 <= p_D - p <= C/N^4 for every box with sides >= cN, no upper bound on lengths.
- T58/T59 7329-7364, 7528-7543: one-block spectral condition + heat bound => gap; "the needed gap of that block remains unproved" (7521).
- T67 8708-8728 (575), 8863-8869 (587): weak-coupling pair bound with power losses; ratio (527) open; "does not justify using (587) on a physical-scale V* pair".
- T69 8989-9042: one fixed quadratic label suffices for the sign test (27); the matrix bound "would suffice", not shown.
- T8/T9 1003-1040, 1147-1199: connected fourth-moment criterion (62)-(63), (68)-(69). 1199 "I do not know (69) ... The eighth inverse moment also remains open."
- T13 1740-1768 (111): one spacing L with L^4 C(L) <= c_* => gap; 1828 not implied by asymptotic freedom.
- ir-divisible.md (exclude a scale-invariant stress sector by infinite divisibility): no theorem in transfer.md uses it; NOT carried out; tools are positivity/locality/clustering only.

## Cross-check with the later log (FINISH.md, file lines), because "new" is judged against the whole record
- (2567) cube test of FA: tried in rows 2466, 2468, 2473, 2475, 2476 (lines 2574, 2576, 2580, 2582, 2583); equivalent form (65); hypothesis never proved; free photons, conformal oscillators, compact U(1) fail it. Rows 2470 and 2474 on it also STOPPED unfinished (lines 2584, 2581).
- (3615) low pressure: criterion checked in row 2480 (line 2588): HOLDS conditionally; hypothesis open; "no equation ... in the 4D stress-dispersion chain (sections 872-905, 1006-1049, 1055-1058, 1071-1078) separates pure N_f = 0 Yang-Mills from gapless 4D perturbative Banks-Zaks gauge theory". Both halves (sparse past, low point) sent as questions A and B in rows 2500-2503 (lines 2608-2611): "I did not prove (A)", "I did not prove B".
- Noisy-row overlap (near relative of MT's cut, not the same object): rows 2504-2505, 2508-2509, 2512-2513 (lines 2612-2613, 2616-2617, 2620-2621): open; F "is neither necessary nor sufficient for a gap" on comparators.
- Not taken up by any later row I could find (search for equation numbers and topics): MT (3070)-(3072), MT14 T61 constant, FA (1596), (1466), (1281), (1362), (2288), (3020), wall stiffness restart, MT14 (69), and MT's strong-coupling claim to beta = 17/20.

## C. Infrared estimates claimed PROVED (author's word), checked statement lines
Without any cited construction (fixed lattice, strong coupling, lattice units):
- MT 35484-35493 (2016): weight exp(beta tr U_p/2), 0 <= beta <= 17/20, all periods >= 3: ||P_B - Pi_B|| <= e^{-1/6}, log Tr P_B^t <= (e^{-t/6}/10) prod max(1,4L_i/t). 35566-35571 (2018): clustering e^{-d/6}, unique periodic limit. Proof chain 34126-35530; finite arithmetic in Lean, reductions by hand, unreviewed.
  My own two-line consequence (not in the file): Phi(D) is a sum of 8,4,2,1 folds, each <= 2 log Tr P^D; (2016) gives Phi(D) <= 409.6 e^{-D/6} <= 1/100 for all D >= 64. Compare the recorded endpoint 0.8165, even D >= 10^9 (FINISH.md line 2604).
- MT 306-318: independent real |beta_p| <= 0.8245 (uses the team's earlier tables). FA 11443-11461, 11521-11527: all |b_P| <= 0.51, transfer mass >= log 1.07 (weaker).
Given only the cited, unrefereed constructions, no other hypothesis:
- Pressure: FA 26662-26700 (1689)-(1691): t^2 p_1(t) nonincreasing, p_1 <= C/t^2, so t^4 p_1 <= C t^2; MT 13396-13406 (712)-(713): p_F(t) <= C/t. "I have not established that this limit is zero" (FA 26700).
- Log count on a cube of side r at time r <= C r^2: FA 26702-26711 (1692); MT 13405 (713).
- Finite boxes: MT 13825-13832 (742) E >= c exp(-C r^3), every excitation, uniform in cutoff; MT 13436-13441 (715) and FA 29634-29640 (1894) E >= c/r^3 at nonzero momentum; MT 10283-10287 (548) and FA 13020-13024 (794) positive gap at fixed physical size.
- FA 29553-29557 (1889): |k| <= C T (E + kappa). MT 13885-13891 (746): any centre twist costs <= C r^2.
- MT14 6667-6672 (437): 0 <= p_D - p <= C/N^4 for all sides >= cN.
- Compactified: FA 45026-45040 (2933): two equal small periods a (selected a -> 0), both long directions open: unique vacuum and gap (2+o(1)) M(a). FA 51004-51016 (3339): one small circle, odd sector only. "it says nothing about the number of these particles surviving as the spectator periods are increased" (55794); "it is not the mass gap in the question" (51016).
All of these hold in, or say nothing against, a theory with massless modes at large size.
Quantitative distance: best bound t^4 p_1 <= C t^2; a massless gas gives a constant; the criterion (3615) needs <= epsilon at one t.

## A and B. Ten live steps (final selection). FA = build.md, MT and MT14 = the two transfer.md files, LOG = FINISH.md file lines
General finding: I searched each equation number to the end of its file; later uses only restate the criterion. Only step 3 was partly carried out.
1. Positive angular combination. Named next: FA CHECKPOINT.md:652. Bottleneck FA:55384; ends FA:56178-56185. Combine (3659), (3663), (3665), (3670)-(3672), (3675)-(3678) with positive coefficients to bound 2L - K in (3627) at every resolution. Gives: conformal stress limit of every gapless phase without (3532). Missing: exclusion of that limit. B: true in gapless theories, cannot separate (LOG:2588; library/check-november-pressure-carbon.md:317-356).
2. One low-pressure scale. Named first missing step: FA CHECKPOINT.md:654; FA:55128-55159 (3615); MT:19-29, 42862-42981 (2405)-(2412). Gives full gap. B: false for photons and conformal limits, so a proof would separate; no pure-gauge input offered. Later: rows 2500-2503 (LOG:2608-2611), neither half proved.
3. Midpoint cut. Named next: MT CHECKPOINT.md:11; MT:54006-54055 (3070)-(3072). Partly done MT:54194-54200 (3081). Unpaid: precision from beta^{1-o(1)} to beta, relative frames (MT:54244, 54255). Physical-length step needs extra comparison inputs (MT:43). B: identity holds for massless theories too (warning MT:53910); bound false there; no input offered.
4. Neutral threshold 50/9801. Named next: MT14 CHECKPOINT.md:9; MT14:7899-7903, 7922-7926, 8011; idea neutral-domain.md:44. Implication only. B: centre of order two, shared with SU(2)+adjoint Higgs.
5. Short-distance matching. Named next: MT14 CHECKPOINT.md:9; MT14:8708-8728, 8863-8869, 9042; sa-weak.md:11. UV only. B: asymptotic freedom, shared with Banks-Zaks.
6. Local resampling deficit. FA:24074-24082 (1513), 25199-25229 (1596). Same family: (1466) FA:23154-23191; (1281) FA:20589-20660; (1362) FA:21641-21675. B: false in gapless theories by its own theorem; no SU(2) input; tolerance not computed.
7. Three couplings, two shapes. FA:35613-35618 (2287), 35640-35682 (2288)-(2290). B: uses nonabelian weak-box count (2283) FA:35557-35568 and running; spans all scales; false at an IR fixed point; no method.
8. Plaquette difference between time periods n and 2n. FA:46103-46116 (W_k = mean plaquette sum up to C beta rho^k), 46151-46165 (3020); earlier (2239) FA:34792-34851. My reading: a strictly positive thermal trace anomaly until the pressure is small. B: false at a fixed point and for photons; leading Gaussian order cannot settle the sign (46165); no method.
9. Restart of wall stiffness. FA:6882-6905 (418), 8021-8040 (490); MT:883, 5726. Proved gain of order log beta at heights beta^theta against initial stiffness of order beta. B: only step with a truly nonabelian input (running coefficient); separates from U(1); from a fixed point only if carried to the end; needs control of the non-Gaussian effective law; no method.
10. Connected fourth moment of stress. MT14:1031-1038 (62)-(63), 1160-1166 (69), 1199. B: scale-invariant bound, compatible with a conformal limit; the second input (small R^8 F at one scale, or finite eighth inverse moment) carries the gap.
Also open, same kind: (1668)/(2567) FA:26369-26392, 39816-39840 (since tried, LOG:2574-2583); (2044) MT:169-175; second named FA step (low-band consequences at small compact periods) stays in the compactified theory.
Author's own statements on B: MT:29571; FA plan.md:549, 1103, 1135; FA:49772; MT14:820-822.

## D
None worth a long run. 2, 3, 6, 7, 8 are the gap in another form; 1, 4, 5 are blind to it; 10 shifts it into its second input; 9 is the known open control of the flow, with no idea recorded for the restart. Bounded jobs only: independent check of the beta <= 17/20 chain (MT:34126-35530); the finite constant in step 4. Neither bears on the crux at physical scale.

## E. Not read
Proof bodies of the three big files (none verified); reading.md in MT and MT14 beyond headings and phrase hits; scripts, Lean files, logs; cited library/ and construction sources; _astra-thread/, _releases/. Later log rows were only searched, not read in full.
Status: complete, 2026-12-23.

## Addendum 2026-12-23: the 17/20 claim in MT (own small check, no file created)
- Same convention as the crux endpoint: plaquette exponent beta tr(U_p)/2 (MT:35291; library/cmtey-crux-astra63-mini.md:95 uses exp(z cos theta), z = 0.8165).
- Structure: seed S(2;3^3) < 0.00813 at beta = 17/20 (MT:35289-35366, (2008), (2012)); folding inequality (1957)-(1958) (MT:34134-34149); interval 0 <= beta <= 17/20 (MT:35414-35420); all boxes with periods >= 3, rate 1/6 per step (MT:35484-35493); limit state and decay (MT:35566-35571).
- (1957) re-derived by me from symmetry of Z in its four lengths, power norms and the excited trace: HOLDS. Floating-point rerun of the caps: S(16;32^3) <= 0.00481, fold <= 0.0096, S(32;64^3) <= 0.00034, asymptotic rate about 0.185 > 1/6. So everything beyond the seed is fine at this level; interval extension and box clipping not checked by me.
- Margin: the flow still works from seeds up to about 0.0086-0.0087, so the claimed 0.00813 has about 6 percent room. Leading strong-coupling size of the seed is about 0.0024 (guide only).
- Phi(D) <= 409.6 exp(-D/6) from (2016) with weights 8,4,2,1: D = 63 gives 0.01128, D = 64 gives 0.00955. My own deduction.
- The log never mentions the claim: no hit for 17/20 in FINISH.md after file line 2556; also absent from MT's CHECKPOINT.md. Earlier rows aimed at 17/20 and stopped short: LOG:2265-2277 (walk method, reached 0.816009490) and LOG:2543-2556 (slice method, open).
- Strong coupling only; no bearing on the crux at physical size.
- Correction to step 3: the near relative tried later is line F, LOG:2612-2621; LOG:2621 records that free Maxwell passes F's test. LOG:2583 belongs to the cube test, not to step 3.
- Addition to step 2: MT:19-24 also names the twin test liminf k^8 w_k = 0 (w_k = ratio of plaquette differences at k times the reference separation). It gives a field gap in almost every phase and fails for any conformal limit.
