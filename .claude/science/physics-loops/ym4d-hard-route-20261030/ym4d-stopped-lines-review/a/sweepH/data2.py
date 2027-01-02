from lib import q
E=[]
def e(key,title,aim,where,left,nxt,done,photon,reason): E.append(dict(key=key,title=title,aim=aim,where=where,left=left,nxt=nxt,done=done,photon=photon,reason=reason))

e("assign",
  "One sign per slab: assignment score and seam odds",
  "Read one binary assignment on two thermal circles. A fixed margin in its posterior gives the heat seed.",
  "Rounds 55-59. SW56, BS56, FI56, SC56, EN57, CP57, PE57, TT58, CHT58, CR58, CHC58, PE58.",
  q("G",218,"AN57 localizes the necessary estimate.")+" "+q("G",214,"Attack that cost or the CHC58 residual.")+" "+q("R2",48,"Even one oscillator defeats a bound on the number of exceptional directions alone."),
  q("G",212,"Try CR58 (6) on the actual paired-row predictions, and the exact information threshold and matching tests in the handoff."),
  "No bound at large beta. CO57 proves it only for 0 <= beta_W <= 0.42 ("+q("R2",52,"This fixed-coupling estimate gives no nontrivial continuum limit.")+"). The one-sign test returns as ST134 and FP136 (entries «fullseed», «dense»).",
  "Carries the gap: the massless oscillator fails it ("+q("R2",58,"The massless oscillator forces")+").",
  "Sound. Reformulation of the seed.")

e("ma57",
  "Last local crossing and rare returns (MA57, CR60)",
  "Choose the spacing by the last crossing of a local correlation. Then show that rare records do not persist after one fixed wait.",
  "Rounds 57-62, 111i, 114i, 157i-165i. match57.md, critic60.md, MF114i, PW157i, XC160i, SX161i, FE162i, BX163i, SH164i, EF164i, DP165i. Still listed open as last-crossing and rare-return (P:1575, 1581).",
  q("G",48,"A near-full count of angular combinations cannot certify the unrestricted return.")+"; round 166i leaves it: "+q("L/prior/round166i.md",9,"The finite density estimate with ordinary pins cannot be applied recursively to conditional sections after inversion."),
  q("G",48,"Attack the conditional dependence on the last angles and radial data with the actual grid readings retained.")+" "+q("L/prior/round166i.md",9,"Reopen with a bound on changes in the *same* reading under the conditional redraws."),
  "No. Rounds 166i-170i changed to heat powers, 171i-183i to the endpoint force.",
  "Rare return at a growing crossing is false for photons. But every range actually proved (m <= beta^(1/2-eta)) is photon-like.",
  "Sound as a method failure. The criterion also needs a crossing at a physical scale; its existence is open ("+q("R2",50,"Existence of a last crossing at each large coupling is open.")+").")

e("annulus",
  "Thin annulus exchange (MA59)",
  "Swap interiors of two copies through a thin annulus; bounded number of retries.",
  "Rounds 59, 60. match59.md, critic60.md.",
  q("G",208,"Retire the thin annulus implementation of MA59 on CR60")+" "+q("G",208,"It distinguishes the two assignments already at distances far below the proposed matching scale."),
  q("G",208,"Instead test CR60 (2)"),
  "CR60 (2) was worked on to round 165i (entry «ma57»), not proved. The exact two-record test is a different object ("+q("R2",44,"The exact two-record test is distinct.")+").",
  "Acceptance at fixed retries is false for photons at large distance.",
  "Sound and limited to that implementation. MA59 (3) itself stays in the list of open items (P:1588).")

e("surface",
  "Surface and gradient tests at one width",
  "TT60 score, PE60 (5), MA60 (5a), PE61 (5), MA61 (3), TT61 (8): one number on one or two circles below a fixed ceiling.",
  "Rounds 60, 61. tensor60.md, period60.md, match60.md, period61.md, match61.md. Still open as surface-loss and grid-loss (P:1563, 1569).",
  q("G",202,"Uniform local predictors fail on particular displays.")+" Then "+q("G",200,"Prioritize CR62 (1) at fixed coupling."),
  q("P",1564,"obtain MA61 (3) at one width uniformly over each bounded support class"),
  "MA60 (5a) was tried again in rounds 160i-164i for short scales only. The other numbers were not bounded.",
  "Carries the gap.",
  "Sound. Numbers without a method.")

e("noise",
  "Noise identity and endpoint force (FR62, CI62, FL64, DE64)",
  "Exact formula: the doubling defect D_B is an integral of a force difference over a Gaussian noise time. Exponential decay in the period gives the gap (FR62 (7)); by DE64 the clean endpoint force j(0) is enough.",
  "Rounds 62-75, 80-101, 113-129, 171i-183i. force62.md (FR62), circle62.md (CI62), detect64.md (DE64), flow64.md (FL64). Main live line (P:1507, 1533, 1545).",
  "Not left; it is what the thread still runs. Within it many tests were left, see entries «shifted», «residual», «seams», «endpoint».",
  q("P",1546,"The force difference has to be small across the whole intermediate noise interval in integrated mean."),
  "Only powers or powers of logarithms in the period were obtained (UC129i, UP132i, SH170i, OS176i, TR177i).",
  "Carries the gap (exponential rate at fixed coupling). All proved bounds are photon-true.",
  "Sound. The identity is a reformulation (OP:442-464).")

e("signed",
  "Signed pressure expansion in cubes and winding corridors",
  "Expand the pressure change between periods in local and winding pieces. Keep signs, bound the rest with one volume factor.",
  "Rounds 60-66, 99-117i. outside60.md, outside64.md, boxes64.md, sources103i.md, remainder111i.md (RM111i), sources114i.md, cubes115.md (DC115), sources116-slow.md (SC116). Open as pressure-complement (P:1515).",
  q("G",204,"Retire absolute summation of OA60 §5's individual winding monomials at large coupling.")+"; "+q("L/prior/round114i.md",11,"The first attempt at summing two separated boxes from PW111i (2) alone pays for all partner positions.")+" Round 117i then changed to a joint table of labels.",
  q("G",104,"Next test two separated cubes with both single-cube subtractions before summing displacements.")+" Also the signed partner sum in DP103i (F/sources103i.md:50).",
  "Partly. Round 114i did not do it: "+q("F/sources114i.md",52,"Neither calculation controls that sum.")+" DC115 then did it for the restricted graphs: rate c/L for each pair at separation at least C L, and the sum becomes a signed difference of susceptibilities of the three-dimensional row law. "+q("F/cubes115.md",36,"Uniform control of these quantities as $s\\to\\infty$ at fixed $\\beta$ remains open.")+" The next test named there is the sign of chi(A_B)-chi(A_2B) for identical cubes (P:2155, S:150). SC116 did it for elementary squares only, with an error that grows with the volume (F/sources116-slow.md:36).",
  "At fixed coupling a bound with rate in the period carries the gap. The local pieces that were removed are photon-true.",
  "Sound, and correctly limited: "+q("L/prior/round114i.md",11,"No failure of signed summability follows from either loss.")+" But RM111i shows that what is left after the removals has the full rate of the pressure ("+q("P",344,"RM111i shows that the late remainder has the same exponential rate as the full pressure")+"). So the open sum of the local pieces cannot by itself give the rate.")

e("shifted",
  "Shifted bridges and release of the end pins",
  "Compare a bridge with its shifted copy and contract the difference over blocks of physical length.",
  "Rounds 66-71. CU66, VA67, CU68, MV70, RE71.",
  q("G",172,"A fixed contraction through blocks of length $O(L)$ along the whole shifted comparison fails even on the true pin averages."),
  "Contraction at longer lengths (m/L to infinity). Named again at MW133.",
  "No.",
  "The obstruction is a statement in the photon-like window L = beta^(2/5)/log. Contraction at physical length is false for photons.",
  "Sound at the lengths stated. It says nothing at physical length, and the thread says so.")

e("residual",
  "Zero residual at fixed coupling",
  "Show that lim of log Z_n(s)/s^3 (space first) goes to zero in n at each fixed beta.",
  "Rounds 67-104, 117i-129i. Settled by uniform129i.md (UC129i). The attempts with a shared noisy field are entry «noisefield».",
  q("P",306,"hence a zero residual")+"; "+q("L/prior/round129i.md",14,"Even zero residual leaves the positive rate of the pressure difference."),
  "The rate (entry «noise»).",
  "Yes, settled by UC129i. Later made a power (entry «power»).",
  "True for photons (their density goes like n^-3).",
  "Sound. Input later supplied. About 60 rounds went into a photon-true statement; the thread knew this ("+q("L/prior/round78.md",7,"Even zero residual at fixed coupling would leave the rate open.")+").")

e("seams",
  "Covariance of two seams, low-degree continuation in the seam strength",
  "Write the heat as an integral of a two-seam covariance over the seam strength t from 0 to beta and bound it at full strength.",
  "Rounds 97-99. capture97c.md (CP97c), tiles97c.md (LC97c), common97c.md (CM97c), mixed97c.md (MS97c), and CG98, PR98, DG98, SB98, OL98, BR98, EH98, OC99, NL99. Listed open as connected-seams, local-seams, signed-seams, retained-exchange (S:772-787).",
  q("P",416,"Retire continuation by low total representation order.")+"; "+q("P",414,"Retire separate absolute estimates of the two reads."),
  q("P",406,"bound the integral of the two-seam conditional-mean covariance on $\\epsilon\\beta\\le u\\le(1-\\epsilon)\\beta$ under the square-root tilt, before bounding either mean separately")+". Also "+q("P",400,"Bound $\\mathsf I(G;Z\\mid G_u)/s^3$ as space then $B$ grow, on a sequence of arbitrarily small fixed $u>0$."),
  "No for the first. The second (fixed u, zero residual) was made unnecessary by UC129i.",
  "The first is false for photons at logarithmic period ("+q("P",406,"Massless Bose heat still fits the present upper allowances.")+").",
  "Sound. SB98 shows low orders carry an exponentially small share at full coupling. The covariance integral is a reformulation.")

e("tubes",
  "Tubes and winding products",
  "Center-flip averages over many separated winding tubes, and the gain in prediction from long products.",
  "Round 106. TC106, PF106, AF106.",
  q("P",386,"The algebraic sign average need not be small, and normalization after a long wait can expose tiny residuals."),
  q("P",386,"Test the surviving tube-even data, especially joint functions of relative transverse shapes in two different corridors."),
  "Not in this form. DR/neutral folding of round 138 removed the charged part another way (NF138).",
  "TC106 bounds tube-odd readings for b=o(beta^(1/11)), a short scale. It does not touch neutral states.",
  "Sound. It only removes charged data.")

e("walls",
  "Slow-sector tests on wall records",
  "Bound log heat by the information between a row and records on a thin grid of walls (NW124, TW123, RK125, ET126, WT126, decoy tests 127-128).",
  "Rounds 112-131; earlier forms in round 56 (SW56, OP56, WA56, WT56; L/history/gap-through-ar60.md:976-996). Results in S:1-390.",
  q("S",36,"Retire that universal demand there.")+"; "+q("S",60,"Retire the gated and ungated single-tree marks for logarithmic calibration.")+"; "+q("S",254,"Reject the route through an $O(S^{-4/5})$ two-direction residual."),
  q("S",34,"Test $\\limsup I(X_0;A)<(\\log 2)/3$ on a moving calibration")+"; "+q("S",8,"Prove a relative comparison on adjoint collars or estimate rare adjoint returns."),
  "No. Rounds 132-138 moved to seeds on cubes. Walls came back in 178i-182i for the force (entry «endpoint»).",
  "I(X_0;A) below a constant at period C log S is false for photons (it would grow like the heat).",
  "Sound. Each retirement is about one test function or one schedule and is stated that way.")

e("power",
  "Power of decay of the heat density",
  "Bound a_beta(n) = lim log Z_n(s)/s^3 by n^-p uniformly in beta.",
  "Rounds 129i-170i. UC129i, UP132i (1/11), RP132, TC136 (2/15), UF137 (5/36), CP166i, DC167i, ES168i, MT169i, SH170i (0.2151...).",
  q("L/prior/round168i.md",7,"A scalar estimate permitting a massless gas is insufficient.")+" "+q("G",38,"yet GF shows that even faster summable decay allows a massless spectrum."),
  q("G",38,"Test conditional centering on disjoint Wilson patches and contraction of the two physical bridge predictions."),
  "The power was improved six times. The better power 3 (photon value) was not reached.",
  "Photon-true up to p=3.",
  "Sound. By itself no power gives the gap. But see entry «doubling»: a power above 3/2 would be the entry fee of a corrected doubling argument.")

e("doubling",
  "Late doubling inequality",
  "a(2n) <= K n^p a(n)^2 for late n at fixed coupling, after the spatial limit. With one late period n where 2^p K n^p a(n) < 1 it iterates to an exponential (DB130 (6), F/doubling130.md:80-88).",
  "Rounds 129i-138i. Named in F/sources129i.md:28 with 0 < p < 3. Narrowed to p < 1/11 in F/sources132i.md:34 and P:302, because the entry was proved for these p. Shown false for p < 3/2 at small beta in F/dispersion138i.md:3-16 and F/sources138i.md:5-12. See also F/entropy133.md:112 (free massive scalar).",
  q("P",302,"Prove or refute the late inequality $a_\\beta(2n)\\le K_\\beta n^p a_\\beta(n)^2$ itself")+"; "+q("G",88,"Retire the 132i continuation with $0<p<1/11$ as a universal test."),
  q("F/sources129i.md",28,"A target is $K_\\beta n^p$ with $0<p<3$ and one actual entry period with $2^p K_\\beta n^p a_\\beta(n)<1$.")+" After the refutation: "+q("L/prior/round138i.md",11,"A test with the wrong power can fail even if an exponential holds."),
  "I found no attempt with 3/2 <= p < 3 at large beta. The thread replaced the test by a delayed doubling on finite cubes (DL133, entry «fullseed»).",
  "With p < 3/2 it is false for every gapped theory with an ordinary particle, since the ratio a(2n)/a(n)^2 then grows like n^(3/2). With 3/2 <= p < 3 it is false for photons (their ratio grows like n^3) and allowed for a gapped theory. So the corrected form carries the gap.",
  "The retirement is sound for the narrowed power: "+q("F/dispersion138i.md",16,"In this regime DB130 (6) works with $r=3/2$, and every smaller power fails.")+" The narrowing itself was the mistake: a wrong power, not a wrong idea. The thread corrected it, but did not go back to the wider range of round 129i. See section 3, point c.")

e("fullseed",
  "Full seeds on cubes: delayed doubling, one-period sign test, returns of single links",
  "DL133: six delayed doublings x_(j+1) <= K m^(1/32) x_j^2 + K m^-4. ST134: a clipped sum of sign discriminations at most 1/550 at one physical period. GS135, LC135: the same number bounded by returns of single links (1/1100, 1/600).",
  "Rounds 133-135. delay133.md (DL133), stopped134.md (ST134), signed135.md (GS135), local135.md (LC135). Decisions in L/parts/gap--separated133.md, gap--crossing134.md, gap--return135.md.",
  q("L/parts/gap--separated133.md",8,"shows that on the RE71 and OS40 inputs every delayed comparison below fails on ordinary Wilson SU(2) when $m\\le C L$")+"; "+q("L/parts/gap--crossing134.md",12,"Neither the required mean bound nor integration of a conditioned Wilson law at low cost follows.")+" "+q("L/parts/gap--return135.md",28,"Deprioritize improving sign counts."),
  q("P",290,"Test the last one first.")+" "+q("L/parts/gap--return135.md",28,"Attack the covariances of the retained modes by (1) across several strides and test (3) directly where updates freeze."),
  "No. Round 136 shows the full seed needs beta = O(sqrt(m) log^(7/2) m) ("+q("P",296,"would therefore require $\\beta_m=O(\\sqrt m\\log^{7/2}m)$")+"), then neutral seeds replace it.",
  "Carries the gap: "+q("L/parts/gap--separated133.md",16,"A massive free oscillator gas passes with sufficient delay, whereas even one collapsing binary mode precludes the conclusion."),
  "Sound. The refutations are for short scales (m <= C L) and are stated so. No method for the numbers.")

e("dense",
  "Dense forecast sum on one circle",
  "Add up the squared changes of the forecasts link by link; the part from separated boxes and windings is small; the dense rest must be below 1/3000 (later 1/1700, 1/48).",
  "Rounds 136, 137. FP136, BR136, CB136, UR136, NP137, SH137, CG137.",
  q("P",270,"Small mean cost per link does not suffice.")+" "+q("P",270,"Once both private paths are used up the two-color estimate no longer applies."),
  q("P",262,"Bound the sum in NP137 (6) after SH137 by integrating each gate against the two different posteriors in CG137 (11), including flags, before squaring."),
  "No. Round 138 replaced the records by finite labels (entry «labels»).",
  "The remaining sum below a constant is false for photons (it contains the heat).",
  "Sound. UR136 shows that squaring too early drives the test to one; this is a failure of that order of steps only.")

e("labels",
  "Finite labels and a determinant sign",
  "Replace all continuous records by one noisy label per coarse edge; the seed becomes the sign of a determinant.",
  "Round 138. RR137, FR138, CN138, FD138, DS138, DF138, ST138.",
  q("P",254,"Retire a uniform absolute-action comparison at this lag.")+" "+q("P",250,"Neither estimate, a matched construction nor a physical lower edge has been obtained."),
  q("P",238,"Prove the strict sign in FD138 (1)"),
  "No.",
  "Carries the gap (the sign fails for photons).",
  "Sound. The reduction to finite tables is exact up to small errors, but the sign is the seed again.")

e("purity",
  "Neutral purity at the first moving crossing",
  "One lower bound C_2t/C_t^2 >= .50175 at n=64t (neutral trace on one cube) gives the seed.",
  "Rounds 138-144. G6, G4, SC138, CP142, CR142, RW142, PU142. purity142.md:114-116.",
  q("P",1767,"On RB143i and GL143i retire the gated .50175 lower.")+" Reason: \"This puts that calibration in a weak regime at **every fixed multiple** of its chosen physical spacing scale\" (F/sources144.md:7). Before that: \"No such Wilson lower bound has been proved.\" (F/purity142.md:114).",
  "\"Reopen the claim if the interval producer, the prolonged stage or the normalized Gaussian comparison fails.\" (F/sources144.md:7). On another calibration the number itself is untouched.",
  "Yes, in the negative for that crossing: WP144 gives C_2v/C_v^2 < .00003 there.",
  "Carries the gap (purity goes to 0 for photons on large cubes).",
  "Sound for the gated crossing, given the unverified November input RB143i. The purity number at a truly physical scale was not refuted; it is the box test again.")

e("bj",
  "First ordinary heat crossings b_j",
  "Let b_j be the first beta where the heat U_j on the cube (2j)^3 reaches a small constant. For every beta <= b_j all cubes of side >= 2j contract at rate about 1/j ((1)-(2), F/frontier142.md:13-32).",
  "Round 142. frontier142.md.",
  "\"The ordinary first crossings provide a rigorous target for a local lower estimate, not evidence for its sign\" (F/frontier142.md:85).",
  q("P",202,"Independently try to prove $\\beta_m^{\\rm per}\\le b_{\\lceil K m\\rceil}$ on a subsequence at one fixed $K>4$, or obtain a positive stationary centered local return at $b_j$ with uniformly bounded raw second norm."),
  "No. Round 143i turned to the stopped block integrals and did not return to it.",
  "b_j to infinity is the gap at every coupling (F/frontier142.md:57). It is false for compact U(1), which has a Coulomb phase. The second step (a surviving local signal) is photon-true.",
  "Not refuted. It was dropped without a stated reason. It is a clean reformulation (gap for free at b_j; missing: b_j unbounded and a surviving signal). See section 3.")

e("tp142",
  "Pressure and trace uppers at log-squared times (TP142, TH142, MP142)",
  "Decay of m^3 v [p(v)-p(2v)] like exp(-a log^2 m) at v about m log^2 m, or a polynomial bound for the neutral trace on the November family.",
  "Rounds 142-144. tensor142.md, pressure142.md, match142.md.",
  "\"Neither upper is established.\" (F/sources142.md:14-15). At the AP138 crossing HV144 and WP144 then contradict it.",
  q("P",184,"Seek $r(v)\\le1/108$ together with $P_m\\le\\exp-(a+o(1))\\log^2m$ for some fixed $a>0$."),
  "For the AP138 crossing: refuted on RB143i inputs. For the November family: continued as entry «ratios».",
  "Carries the gap.",
  "Sound.")

e("ratios",
  "Two raw ratios on one November run",
  "Two ratios of ordinary partition functions, A (thermal) and G (shape). If log A <= D log L and log G <= L^a with a<1, every phase on that run has edge at least 3(1-a)/C (F/sources145.md:9-24).",
  "Rounds 145-156i. sources145.md, ten145.md, rect145.md, AR146i, SL146i, OP149i, CW148i.",
  q("G",86,"some single issued run defeats the two bounds in 145 (2) together")+" (if the constants are fixed first). Attempts on A stop at "+q("L/prior/round152i.md",9,"Applying OP149i (6) to many lists simultaneously still moves only one time coordinate.")+" and "+q("L/prior/round153i.md",10,"Expanding the two cyclic boundary vectors across pairs costs the product of their Schmidt coefficient sums."),
  q("G",84,"Fix the run first.")+" "+q("L/prior/round152i.md",9,"A separate moment estimate suppressing their simultaneous alignment could reopen this attack.")+" "+q("L/prior/round153i.md",10,"Reopen with a cost on the same vectors before the absolute sum."),
  "No. From round 157i the thread works on other lines. Both uppers remain open.",
  "The bound on G is photon-true (log G stays bounded in the weak window, "+q("G",84,"$\\log G$ stays bounded")+"). The bound on A is false for photons (log A is of order (s/B)^3).",
  "Sound. The two reopen conditions name obstacles, not methods.")

e("stopped",
  "Block integrations stopped at weak coupling (RB143i)",
  "Push the Wilson law through n block steps of the November construction while the running coupling is still weak: scales r with (kappa+eta) log r <= beta, kappa=11/(3 pi^2) (F/blocking143i.md:5-21).",
  "Rounds 143i-148i, 172i. blocking143i.md, gaussian143i.md, signal143i.md (MS143i), LT143i, HT143i, WP144, LY148i, RT172i.",
  "Used as an exclusion, not left. "+q("P",182,"Test the gated first crossing directly by stopping the Wilson block integrals before strong coupling."),
  "\"The proof does not assert convergence for the tuned November family at its own physical scale. In that regime (1) has no fixed margin.\" (F/blocking143i.md:21)",
  "Used later in LY148i and RT172i. No step to the physical scale was tried.",
  "All consequences are photon-like: lower bounds for the heat, upper bounds for the rate.",
  "Sound. This is the only place in the thread where the running coupling enters. See section 5 (f).")

e("inverse",
  "Inverse steps of the transfer",
  "Move a plaquette mark back in time through the inverse transfer, to bound the thermal ratio A from above.",
  "Rounds 147i-151i. HF147i, OR147i, IV148i, IM148i, HT149i, VG149i, UV149i, RC150i, LC150i, RI151i.",
  q("L/prior/round149i.md",19,"the unrestricted long inverse fails even on the stationary input")+"; threshold 5/4: "+q("P",156,"fails at every finite $K$, even at fixed volume and coupling"),
  q("G",80,"Restrict the outgoing energy before attempting a longer move."),
  "Yes. LC150i bounds one full move after an energy cut, RI151i a fixed number of moves. The length stays of order one lattice step.",
  "The estimates are local and photon-true.",
  "Sound. Input for a move of physical length is missing and no method is named.")

e("holes",
  "Erasing holes and what the rest of a row knows",
  "Erase many separated cubes from a row and show that slow states lose little; then price the retained part.",
  "First in rounds 107-109: bulk107.md (BG107), hole108.md (RH108), growing108.md (RH108a), array109.md (AD109), exterior109.md (AD109a), bochner109.md (BP109). Again in rounds 154i-157i: OE154i, LD155i, HC155i, HX156i, SD157i.",
  q("S",350,"A slow collective direction can survive deleting every individual cube.")+" "+q("G",68,"A free scalar shows why the retained prediction must itself be priced."),
  q("G",66,"The full heat on the retained coordinates and the physical shape upper of 145 remain open on a fixed interacting run."),
  "No.",
  "Erasing with small loss is photon-true. A price for the retained part is false for photons.",
  "Sound. The erasure results do not touch slow states carried by the retained links.")

e("polar",
  "Polar loops, counts of neutral levels",
  "Transverse averages of long loops: law, energies, number of levels, share of the heat they see.",
  "Rounds 152i-154i. LR152i, LA152i, TU153i-TR153i, TH153i, MC154i.",
  q("G",72,"gives a family where the positive fraction of neutral heat seen by these loops vanishes at every wait"),
  q("G",72,"Control of the retained data and the full pressure is open."),
  "No.",
  "All results are in the short window (beta >= J^2 or similar) and photon-like.",
  "Sound.")

e("packet2",
  "Two-packet states and an isolated mass",
  "If a bounded mark had an isolated positive mass, the two-particle continuum would follow; test whether the calibrated motion has such a mass.",
  "Rounds 135-137. DP135, SS136, EA137.",
  q("P",288,"Neither those inputs nor totality on rare sectors or interacting identification is established.")+" "+q("P",272,"A separate massless factor can leave all the selected returns unchanged."),
  q("P",272,"Test whether $Q_\\infty>0$ for the calibrated mark and whether the near-diagonal remainder has that moment."),
  "No.",
  "An isolated positive mass is false for photons, but the test permits an extra massless sector.",
  "Sound. It assumes the mass it would need to prove.")

e("endpoint",
  "Endpoint force: fixed pins, walls, grids, partial reveals",
  "Contraction of the force difference over one physical block, with the common part of the two pins cancelled.",
  "Rounds 171i-183i. OL171i, MI171i, ST172i, LY172i, BG172i, DM173i, OS176i, CT176i, TR177i, SC178i, VS178i, GW178i, DL179i, RE180i, FL181i, LS182i.",
  q("G",24,"A uniform relative bound at the same fixed pins fails on the ordinary law.")+" "+q("L/prior/round174i.md",7,"No counterexample to contraction on the ordinary law follows.")+" "+q("L/prior/round175i.md",9,"Neither attempt disproves contraction under the unrestricted Wilson law.")+" "+q("G",18,"The absolute estimates still allow a massless power law."),
  q("G",24,"test loss of the latter over a physical block after averaging the pins")+"; "+q("G",26,"Keep their nonlinear prediction errors paired in OS (5) and isolate the large eigenvalues before judging contraction.")+"; "+q("G",14,"Test the remaining two-tip divergence at adjacent lengths."),
  "In part, only at short lengths (up to beta^(9/17)), where the result is a vanishing loss, as for photons. Round 183i was running.",
  "Contraction over a physical block is false for photons.",
  "Sound. The narrow versions (fixed pins, narrow strips, partial reveals) are refuted and the text says that the wide version is untouched.")

e("strong",
  "Extending strong coupling",
  "Direct influence bounds, two-line integration, polymer sums.",
  "Rounds 1, 55-60, 72, 103. strong.md, ST55 (beta < 50/243), CO57 (0.42), OA60 (0.72), HC72, tensor103.md (TL103, beta <= 4/5).",
  q("G",220,"The private-neighbor obstruction excludes its direct extension to growing coupling.")+"; "+q("R2",42,"Its absolute winding sum fails for"),
  q("G",220,"Try the full thermal propagation estimate or CP57 (8) on every stationary direction."),
  "The last step reached beta <= 0.8 for all states and all waits (TL103 (1)-(2), F/tensor103.md:5-19). "+q("S",506,"A perfect enumeration with the scalar charges of TL103 §6 still fails by $\\beta=0.813$.")+" The record holds a slightly larger range (0.816).",
  "Fixed small beta. Says nothing about the continuum.",
  "Sound. Known limits of absolute expansions.")

e("cells",
  "Persistent cells and several phases",
  "Test whether macroscopic cells with different action persist, and retune the coupling at a pressure cusp to get a simple vacuum.",
  "Rounds 46-49. PC46, TN47, SP48, PH49.",
  q("G",360,"The local scalar pressure does not distinguish all cells.")+" "+q("R2",133,"These tests do not give uniqueness at the original crossing."),
  q("G",340,"Retain PH49 at the original crossing and the separate fixed-size matching test."),
  "Made unnecessary for the vacuum by MA63.",
  "Photon-true (one phase, simple vacuum).",
  "Sound. Input later supplied.")

e("aniso",
  "Anisotropic (Hamiltonian) comparison",
  "Compare the isotropic Wilson law with a strongly anisotropic one where a plaquette Hamiltonian gap is known.",
  "Rounds 21, 22. PB22, IS22, CT21.",
  q("R2",389,"spatially homogeneous isotropy remains outside the interval"),
  "None beyond that.",
  "No.",
  "The Hamiltonian gap used (at least 1/28 per plaquette at any stiffness) is for a different, partly disordered reference. The chi-square cost grows exponentially.",
  "Sound. The two laws are exponentially far apart.")

e("numth",
  "Methods taken from number theory papers",
  "Tensor powers, iterated lifts, common periods, p-adic moments as templates for heat bounds.",
  "Rounds 24-62, side readings. AL28, AR28, TK45, TC45 and reading files.",
  q("R2",344,"separates strong congruences from real spectral control"),
  "None of its own.",
  "They fed the replication steps of entries «assign» and «fullseed».",
  "Neutral.",
  "Sound. No estimate depends on them ("+q("G",562,"No number-theory assertion is a premise.")+").")
