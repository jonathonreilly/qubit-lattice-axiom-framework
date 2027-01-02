from lib import q
E=[]
def e(key,title,aim,where,left,nxt,done,photon,reason): E.append(dict(key=key,title=title,aim=aim,where=where,left=left,nxt=nxt,done=done,photon=photon,reason=reason))

e("onebox",
  "One-box test on ordinary partition functions",
  "Bound two integrals of connected plaquette correlations in one periodic box: H = Z_2^2/Z_4 bounded, and its defect D small or tending to zero (T/parts/one-box.md:66-73, (P4)-(P6) at 97-122).",
  "Round 1 (15 Dec). T/parts/one-box.md, T/README.md:964-972.",
  q("R2",472,"No estimate satisfying the new criterion on the physical trajectory is known here.")+". Left by a change of priority on 16 Dec: "+q("G",564,"Prioritize the physical-period estimate in GA30 or a discriminating improvement"),
  q("G",566,"Start with the two separated layer correlations (P6)"),
  "No. Not in the thread. The same kind of target (one box, one small number) is the main open number of the record.",
  "Carries the gap: the second input (D to 0 on growing boxes) is false for free photons.",
  "No obstruction was found. It was left because no method was at hand. Sound as a choice, but it is not a refutation.")

e("shear",
  "Shear test on the stress tensor",
  "With f(t)=t^8 C_X(t), X=T11-T22: if f is bounded and gets close to zero along any sequence, the gap follows ((A), T/parts/detect.md:3-8). A link to the pressure is in T/parts/bridge.md:3-9.",
  "Round 1. T/parts/detect.md, F/detect.md, T/parts/bridge.md.",
  q("R2",493,"We would prioritize (P6) and separately pursue the shear approach of Note 06"),
  "\"The Yang–Mills input is open\" (T/parts/detect.md:8): bound f and find one sequence with f to 0.",
  "Not in the thread. The implication itself (one low reading gives the gap) was completed outside it, in rows 2456 and 2474 of the record. The low reading is still missing.",
  "The bound on f is also true for photons. The dip f to 0 is false for photons.",
  "Left for priority only. The implication was later supplied outside. What is missing is the dip, and no method for it is named.")

e("patch",
  "Two-patch contraction and quasi-local entropy bound",
  "A power saving in the correlation of two small patches (T/parts/slab.md:3), or a pressure rate from rare local energy transfers (T/parts/outside.md).",
  "Round 1. T/parts/slab.md, T/parts/outside.md.",
  q("R2",490,"The strict critical-ratio saving for calibrated bounded marks is open.")+"; "+q("R2",491,"A rate alone does not exclude extra vacua."),
  "The strict saving. No method named; "+"\"I cannot prove either saving for that model\" (T/parts/slab.md:3).",
  "No.",
  "The strict saving is false for photons.",
  "Sound. The saving is the goal in another form.")

e("label",
  "Sign or label record on one circle",
  "A binary label read on two opposite slices, with nearly equal weights and rare disagreement, controls the full trace.",
  "Rounds 2-8. rare.md, harmonic.md, winding7.md, pair7.md, aligned7.md, blocks8.md, center8.md (F/).",
  q("R2",470,"The required Wilson bound remains open.")+"; "+q("R2",465,"Both estimates remain open.")+"; "+q("R2",464,"The required lower bound for that law is open."),
  "A lower bound on the shifted affinity, or on the probability of a stable prediction on physical tori.",
  "Taken up again in other words at rounds 55-58 (entry «assign») and 134-135 (entry «fullseed»). Not proved.",
  "Carries the gap: the massless Gaussian has total cost of order (L/u)^3 ("+q("R2",463,"the massless Gaussian control")+").",
  "Sound. Only a bound without a method was left.")

e("j9",
  "One neutral seed (J9 and its later shapes)",
  "One cube with neutral excess at most 1/4 at small u/n gives the gap on all larger cubes at that coupling.",
  "Rounds 9, 117i, 118, 136-138. joint9.md, plateau9.md; later forms on four shapes (SP136, CR137, G6, G4, SC138).",
  q("R2",457,"No such physical seed or matched construction has been obtained."),
  "The seed on one physical box.",
  "Never obtained. At round 144 the place where it was sought (the gated first crossing) was found to be a short scale, see entry «purity».",
  "Carries the gap (false for photons at every size).",
  "Sound. This is the box test again, with neutral states only.")

e("packets",
  "Counts of light packets on seeds that pass",
  "Use Ward identities and packet counts to restrict which couplings can pass the seed, e.g. beta <= C n^(16/7+eps).",
  "Rounds 10-17. match17.md, heat17.md and neighbours; R2:411-449.",
  q("G",564,"Reopen packet counts when they give an exclusion or a nontrivial calibration."),
  "None beyond that sentence.",
  "The exclusion of short scales was later done much better by RB143i/MS143i (entry «stopped»).",
  "A statement about the photon-like window. It holds for free photons too, so it cannot give the gap.",
  "Sound: "+q("G",564,"A conditional test that a massless theory passes does not supply the missing estimate."))

e("adjoint",
  "Comparison with the adjoint (centre-blind) theory and a gas of centre defects",
  "Transfer a heat bound from the adjoint model to the Wilson model by an expansion in centre defects.",
  "Rounds 17-30. adjoint17.md, eta25.md (CT25), decoded26.md (DC26), marks29.md (MA29), thermo30.md (TH30).",
  q("R2",342,"Next estimate the signed continuous term in MA29.3 at inverse spacetime volume accuracy, or rule out slow extended modes directly.")+". The route stops when round 30 turns to the period test ("+q("G",564,"Prioritize the physical-period estimate in GA30")+").",
  q("R2",338,"target o(log L) total continuous-record cost along the path and a subcubic adjoint heat estimate at logarithmic physical time"),
  "No. MA29.3 is not taken up again after round 30 in the index.",
  "The comparison is neutral. The second input (subcubic adjoint heat) carries the gap and has no method.",
  "Left for priority. Nothing was refuted. But even if the comparison worked, a gap estimate for the adjoint theory would still be needed, so the step alone does not bring the gap closer.")

e("colour",
  "Colour-by-colour projections and scans of links",
  "Erase or update one independent colour of links at a time and bound the loss of a slow state in each step.",
  "Rounds 25-27, 52, 104-109. timeline25.md, offset104.md (OS104), tensor104.md (OW104), row105.md (RE105), wrap105.md (RU105), tensor106.md (IC106), critic106.md (CF106).",
  q("S",390,"Retire the short common-history IC106 scan margin in the presence of a surviving physical state.")+"; "+q("P",390,"Retire that scan infimum for these schedules."),
  q("P",354,"In two successive full-column colors, control the relative transverse data at the second placement after the first changes the actual staple fields.")+" Before that, in round 104: "+q("S",486,"bound the crossing probability for every cell union in OW104 (4) below by a fixed fraction of its smaller mass")+".",
  "The next step was tested and gave an obstruction: "+q("P",376,"gives an explicit open set of Wilson rows retained by every selective update at the same central bond")+".",
  "A positive scan margin at physical cost would be false for photons.",
  "Sound and correctly limited: "+q("L/prior/round107.md",12,"A scan failure leaves the physical loss open.")+" The method failed, not the goal.")

e("memory",
  "Effective actions with finite memory, kinetic smoothing",
  "Integrate out time slices and find a coercive (convex) effective action for the retained rows.",
  "Rounds 26-28. heat26.md, heat27.md (HJ27), kinetic27.md (KB27), kinetic28.md (KT28), bridge27.md (BR27).",
  q("R2",360,"The auxiliary retained Perron factors still need a collective coercivity estimate."),
  "That collective coercivity estimate.",
  "No. Dropped at round 30 with the others.",
  "Coercivity at physical scale is false for photons. Local coercivity is true for photons.",
  "Sound. No method for the collective estimate was named.")

e("reverse",
  "Reverse information between the two ends of a circle",
  "Uniform heat plus bounded reverse relative entropy at one period gives an edge (LP25). Then show the reverse cost is small.",
  "Rounds 25, 26, 29, 49, 50. lift25-phase.md (LP25), reverse26.md (RQ26), lift29.md (L29), seam50.md, hat50.md, radial50.md (RAD50).",
  q("G",320,"Do not carry this lower past its weak-field hypothesis. The long-bridge upper requires new dynamics.")+"; "+q("G",322,"Abandon a one-step comparison for that target if its reverse cost really is extensive."),
  "A bound on the reverse cost of a long bridge at physical period.",
  "No.",
  "RAD50 shows the cost is at least c(n/j)^3 in the weak window, as for photons ("+q("R2",121,"The physical period lies outside the hypothesis.")+"). A small cost at physical period is false for photons.",
  "Sound. The thread itself says the lower bound must not be extended.")

e("logheat",
  "Log-heat criterion at logarithmic period",
  "If log Tr R^(C log S) <= S^(delta+o(1)) with delta<3 on a cube of side S, a gap (3-delta)/C follows.",
  "Rounds 30, 35, 40-42, 46, 60, 62, 97. activation30.md (GA30), TR42, AR60, CR62. Round 97 added sampling tests for the same number: PE97a (3), TP97b (5) (F/parity97b.md), TG97b (F/thermal97b.md). Still listed open as subcubic-heat (P:1557) and as joint-heat, posterior-parity (S:801, 816).",
  q("G",200,"A collapsing rare sign shows why a single joint-limit heat estimate cannot settle the vacuum.")+" The bound itself is only asked for: "+q("P",1558,"Prove a strictly subcubic log heat bound on unbounded sides at each cutoff"),
  "The heat bound at one coupling (CR62 (1)).",
  "No. Later rounds only gave lower bounds and ceilings for it (171i-176i, LY148i).",
  "Carries the gap: free photons give (S/log S)^3, i.e. delta=3.",
  "Sound. The criterion is a reformulation. Both outside checks say so (OP:395-400, 483-495; FA:438-446).")

e("vacuum",
  "Uniqueness of the vacuum (zero sector) by heat and overlap tests",
  "Exclude a second invariant state in the limit, by resolvent, overlap or row-average tests.",
  "Rounds 43-54. CE43, QB42, RF42, CR47, SL47, LW47, VS47, CR50, JD50, CW51, TN51, LT52-54. Taken up again for other phases in rounds 107-112: mixtures107.md (MI107), phase109.md (PV109), neutral110full.md (NS110a), cylinder110.md (CY110), match111.md (RM111), critic111.md (CR111).",
  q("G",190,"This replaces MA62 (6) for simplicity where all six comparisons and cutoff ergodicity hold."),
  "None for the first version; the input was supplied by MA63 (F/match63.md:72-76). For the phases of rounds 107-112: "+q("S",300,"The ratio $2(1-e^{-d})/g_0$ still needs a strict margin with $md\\to0$."),
  "Yes, by round 63 (MA63), for the selected ergodic law. MA63 repeats a result of the record (OP:331-356). The margin of NS110a was not proved.",
  "Also true for free photons (unique vacuum, no gap).",
  "Sound. Input later supplied. It never was an estimate of the gap.")

e("zeros",
  "Zeros of the partition function in complex coupling",
  "Bound the pressure change between periods by the zeros near the real axis (Fisher zeros), keeping signs.",
  "Rounds 35, 36, and once more 132. physical35.md, physical36.md, outside132.md (FZ132).",
  q("R2",297,"Next control those signed contributions near the real path, including the tiny-overlap regime.")+"; then "+q("L/parts/gap--single132.md",11,"even a strip with width of order $\\beta/\\log\\beta$ must contain zeros at late periods"),
  q("L/parts/gap--single132.md",11,"Estimate the cancellation on harmonic tests, including the vicinity of the real coupling."),
  "The step after round 36 was taken once. FZ132 (2) bounds the heat by C n [beta^2 (r/beta)^(4n) + beta sqrt(D)], where D measures how far the zeros at periods n and 2n differ (F/outside132.md:19-24). The target (4) is D <= exp(-(2g/m) n) (F/outside132.md:63-66). It was not attacked. The record has a related negative result on another path: exact cancellation of the zeros of two periods fails (record/library/gap-newmath-astra62-max3-check-fable.md:159).",
  "The target is false for photons: a massless law needs D of order at least n^-8 (F/outside132.md:77). Counting zeros is not a test either way: "+q("L/parts/gap--single132.md",11,"Absolute zero counts can fail for gapped transfers."),
  "Sound for the absolute count. The signed cancellation is untried, but no method for it is named.")

e("twist",
  "Charged sectors and transport of a centre twist",
  "Show that turning on a centre flux costs little free energy, by moving the twist through a slab in local frames, and compare charged with neutral heat.",
  "Rounds 36, 37, 43, 44, 136, 178i-180i. sector36.md (ES36), gas37.md, twist37.md (TW37), neutral43.md (NT43), vortex44.md (VT44), outside44.md (OT44).",
  q("G",488,"The two-layer lower bound rules out an extension of NT43 through the same full-law closeness estimate in its stated class")+"; "+q("G",490,"The unresolved price is after the interior variables are eliminated."),
  q("G",490,"Revisit the trajectory approach if most planes can be read without losing control of the Jacobian.")+" and "+q("G",488,"A different marginal comparison or a compensated change of more link directions is needed."),
  "No. Best bound: twist ratio at least c exp(-C n^2 log(2 beta)) for n >= sqrt(beta) (VT44 (1), F/vortex44.md:7-18). That cost still grows with the box. Rounds 178i-180i return to flux but only show that projecting on flux does not change the heat density.",
  "Low twist cost at growing side is what confinement gives. In four-dimensional U(1) in the Coulomb phase the magnetic twist cost at fixed aspect stays of order beta. So an upper bound tending to zero would separate SU(2) from photons.",
  "Sound but narrow. The obstruction covers only changes of variables that leave whole planes unread: "+q("F/outside44.md",22,"In particular no bound is claimed for an unrestricted transport.")+" and "+q("F/outside44.md",20,"It does not bound the overlap **after marginalizing to endpoints**.")+" So the wide version was left untested, and no method for it is named.")

e("mc35",
  "Local calibrations (MC35, PA37, CE37) as a continuum tuning",
  "Fix the coupling by a crossing of a local packet correlation, then look for a gap on that tuning.",
  "Rounds 34-47. MC35, PA37, CE37, XC39, LC40, SF40, HT42, MW45-47.",
  q("G",552,"Keep this branch of the argument as a discriminating control.")+"; "+q("G",554,"This calibration violates every subcubic power bound on log neutral heat at C log L."),
  q("G",552,"seek a different nontrivial matched tuning"),
  "Partly. Round 142 (AP138, CQ111) tried another first crossing and it failed for the same reason (entry «purity»). The November family is used from round 142 on as an outside input.",
  "The calibration lies at short distance: beta_m >= c m, far off asymptotic freedom (FA:572-592). There the theory looks like free photons. Later cell calibrations (WC104, MC106) have the same defect (S:404-406, 460-462).",
  "Sound.")

e("local",
  "Stochastic localization and drift",
  "Add Gaussian noise to the rows, follow the posterior, and bound the operator drift uniformly in volume.",
  "Rounds 45-51. EL45, EC45, EX46, TS48, NE49, RD49, EX50, DY50, SC51.",
  q("G",464,"Abandon the projected operator budget as a uniform criterion on arbitrary volumes.")+"; "+q("R2",141,"There is no bound yet on the remaining interior integral."),
  q("G",464,"Keep the fixed-observable drift route distinct, and test it for both long waits and rare fields."),
  "The interior integral was not bounded. The noise idea returns in CI62/FR62 (entry «noise»).",
  "A bounded interior integral at physical period is false for photons.",
  "Sound. The operator form is refuted for large volumes (many large directions). The fixed-observable form was left open, without a method.")

e("swap",
  "Two- and three-circle swap tests",
  "Swap arcs between independent thermal circles and read the heat from the acceptance rate.",
  "Rounds 46-49. SP46, LT48, LC48, PM48, DP48, CP49.",
  q("R2",144,"Neither the Wilson comparison nor the purity floor is established."),
  q("G",366,"The current priority is the DP48 integral on three independent neutral circles."),
  "No estimate followed. Purity comes back at round 142 (entry «purity»).",
  "A purity floor at small aspect is false for photons.",
  "Sound. Reformulation of the heat bound.")

e("hyper",
  "Hypercontractive path between rows",
  "Bound the information loss along a tilted path by hypercontractivity, with a component inequality lambda_j <= alpha j, alpha < 1/3.",
  "Rounds 51-53. BP51, HS51, CR52, FC52, PO52, OS53, HC53, TN53.",
  q("R2",113,"The stationary inequalities are open.")+"; "+q("R2",103,"The required Wilson contraction, charge at the chosen running and matched continuum inputs are open."),
  q("G",288,"Test mesoscopic resampling or a direct collective loss."),
  "Partly: AS53 (entry «as53») is the mesoscopic resampling. The contraction was not proved.",
  "The contraction constant is false for photons.",
  "Sound. The local estimates do not control what the common exterior predicts ("+q("R2",106,"This does not control what the exterior already predicts.")+").")

e("overlap",
  "Stationary overlap, weak Poincare and first-return tests",
  "Small overlap of two stationary rows, or a weak Poincare inequality, gives a polynomial heat bound and a simple vacuum.",
  "Rounds 50-54. CR50, TN51, LT52, LT53, LT54.",
  q("R2",116,"Both estimates are open.")+"; "+q("R2",91,"A three-row chain defeats pricing it before pruning."),
  q("G",256,"Test the corresponding long overlap on the original slice, keeping the separate short heat and matching requirements."),
  "No. The use for the vacuum became unnecessary after MA63.",
  "The heat part is false for photons. The vacuum part is true for them.",
  "Sound for the vacuum part (input later supplied). The heat part is a bound without a method.")

e("as53",
  "Redrawing a whole time slab (AS53)",
  "A recurrence for the heat: the global overlap cost Q_j is at most a constant times the cost of redrawing one slab. If true at all periods up to T on one cube, the seed follows ((6)-(7), F/angular53.md:79-90).",
  "Round 53. angular53.md, powers53.md (PS53), sampling53.md (SP53).",
  "\"The lower in (6) is **not proved for Wilson**.\" (F/angular53.md:84); "+q("G",266,"PS53 closes the common-power shortcut left open in AS53."),
  q("G",266,"Use the Wilson interactions in (6) directly.")+" and \"prove or disprove AS53 (6) with theta=1/2\" (F/sources53.md:15, priority estimate).",
  "No. Round 54 moved to the relative loss constant (entry «aw54»). AS53 (6) is not taken up again in the index.",
  "Carries the gap. Massive gas passes for every allowed width; the massless gas fails with a fixed margin (F/angular53.md:134-158; ratio 20/31 against 1/2).",
  "Sound. PS53 only excludes proofs that use transfer positivity alone, and says so (F/powers53.md:9). The remaining step is the inequality itself; no Wilson-specific way is named.")

e("aw54",
  "Raising the relative loss constant (ST54, AW54, SL54)",
  "On the four-dimensional limit law the loss I-R^L is at least 0.45806652 times a boosted difference. Any strictly larger common constant gives a gap.",
  "Rounds 54, 55. strict54.md (ST54), angular54.md (AW54), slice54.md (SL54), modulated54.md (MW54), late55.md (LA55).",
  q("G",240,"The nonlinear strictness estimate survives waits but weakens for small loss or large support.")+"; \"Every proposed argument must beat the infinite free lattice scalar\" (F/sources54.md:10-12).",
  q("G",234,"The next step is a Wilson estimate on the loss-weighted measure at the nonzero axial saddle.")+" "+q("G",240,"Seek control uniform in both.")+" "+q("F/slice54.md",78,"For the Wilson law, control localization in direction 1 of a cut representative of a near-extremizing sequence, with error in the loss form.")+" MW54 (5) narrows it to one momentum component between 1/(4l) and (log 2)/l at one physical length l (F/modulated54.md:5, 61-66).",
  "Not done: "+q("F/modulated54.md",84,"In particular (5) remains an unproved Wilson estimate.")+" A strict saving was proved only for readings of one time slice in one strip (SL54 (2)). "+q("G",236,"Fixed support of the initial word fails to give the same slack after waiting in a gapless control."),
  "The constant is attained by massless fields. So a strict improvement carries the gap.",
  "Sound. A proof must see that low states with momentum near the light cone are absent. That is the gap.")

e("splits",
  "Gaussian displacement and positive splittings of the kernel, single-link divergence",
  "Split the crossing kernel into positive parts, or price the loss by a triangular divergence identity over single links.",
  "Round 54. GS54, RT54, TN54, ND54, PF54, PX54.",
  q("G",254,"TN54 (6a) excludes paying for just the one rank-one term over a large forest.")+"; "+q("G",248,"The single-link bounds leave the accumulated divergence cost of ND54 (2)."),
  q("G",254,"Try the whole positive expansion, or a different exact positive factorization of the Wilson kernel."),
  "No.",
  "The accumulated loss at physical time is false for photons ("+q("R2",87,"A Gaussian chain shows why the accumulated effect of the other links is essential.")+").",
  "Sound for the one-term version. The \"whole positive expansion\" was not tried, but it is only a representation, not an estimate.")

e("fourarc",
  "Four-arc bridge norm below 1/sqrt(2)",
  "On a circle of four arcs, a conditional correlation strictly below 1/sqrt(2) at one physical stride bounds the full transfer.",
  "Round 55-56. OF55, FR55, PB55, SC55, LR55, RC55, DS56.",
  q("R2",68,"The next estimate is a uniform margin below $1/\\sqrt2$ for the middle prediction on a four-arc Wilson bridge at a physical stride")+"; "+q("R2",77,"Their small energies are still uncontrolled."),
  q("G",230,"Try to bound the remaining prediction through the shared exterior on these bridges."),
  "Only for beta < 50/243 (ST55, "+q("R2",72,"at every stride and every side at least four for $0<\\beta<50/243$")+"). For large beta not done.",
  "Carries the gap (norm at a physical stride near 1 for photons in large volume).",
  "Sound. Local budgets (staples, low-action cubes) are proved, the collective part is not, and no method for it is named.")
