# Sweep H: stopped sub-lines inside the gpt-6.3-astra thread (row 2488)

Written 23 December 2026. All quotations below were compared with the source line by a small script (`work/sweepH/gen.py`); markdown links inside the quoted lines were removed.

Short names for files:

| Short | Path (all below `review-a/`) |
|---|---|
| G:n | `_astra-thread/.claude/science/physics-loops/ym4d-gap-20261215/GOAL.md`, line n |
| P:n | same folder, `parts/gap.md`, line n |
| S:n | same folder, `parts/gap--slow-sectors.md`, line n |
| L/... | same folder |
| R2:n | `work/thread-readme2.txt`, line n (short index of the thread) |
| T/... | `_astra-thread/research/mass-gap/ym4d-20261215/` |
| F/... | `T/followup/` |
| OP:n | `record/library/check-astra-thread-r63-opus.md`, line n |
| FA:n | `record/library/check-astra-thread-tr42-fable.md`, line n |

"Carries the gap" means: false for free photons, weakly coupled compact U(1) and a conformal theory. "Photon-true" means: also true for at least one of them, so it cannot give the gap by itself.

All results of the thread are working arguments by one author line. Nothing in it was checked formally. Where I use a result, I say so and do not vouch for it.

## 1. and 2. The sub-lines (60 of them)

The thread names 13 open estimates and works through many routes to them. The list below is at the level of routes. There are 60 entries, because the thread changed direction often. Rounds are numbered as in the thread; some numbers carry an "i".

First a short table. The full entries with the deciding sentences follow. "As strong as the goal, no method" means: the thread stopped because the number that was left would itself give the gap, and it named no way to bound it. That is a fair description of where the line stood. It is not a refutation.

What I found on the reasons:

- **A wrong constant:** one case, entry 36. Round 132i narrowed the test to a power that even a gapped theory misses. The thread noticed this and retired the test. It did not go back to the wider range named in round 129i.
- **An input supplied later:** entries 2 (the implication, outside the thread), 12, 19 (vacuum part), 31, 51.
- **An obstruction read more widely than proved:** no clear case in the texts I read. The thread states the scope of its obstructions carefully. The nearest case is entry 14: the obstruction covers one class of changes of variables, the text says so, and the whole route was still left.
- **A failure of one method taken for a failure of the goal:** no case in the texts I read. The texts say each time that the goal stays open.
- **No reason given:** entries 41 and 54. Both were simply not taken up again.
- **Rests on something unverified:** entries 40 and 42 (see section 6).


| No. | Sub-line | Rounds | Next step done later? | Photons | Why it was left |
|---|---|---|---|---|---|
| 1 | One-box test on ordinary partition functions | 1 | no | carries the gap | priority; nothing refuted |
| 2 | Shear test on the stress tensor | 1 | implication yes (record); dip no | dip carries the gap, bound does not | priority; part supplied later outside |
| 3 | Two-patch contraction and quasi-local entropy bound | 1 | no | carries the gap | as strong as the goal, no method |
| 4 | Sign or label record on one circle | 2-8 | no | carries the gap | as strong as the goal, no method |
| 5 | One neutral seed (J9 and its later shapes) | 9, 117i-138 | no | carries the gap | as strong as the goal, no method |
| 6 | Counts of light packets on seeds that pass | 10-17 | replaced by a better result | photon-true | sound |
| 7 | Comparison with the adjoint (centre-blind) theory and a gas of centre defects | 17-30 | no | comparison neutral, second input carries the gap | priority; nothing refuted |
| 8 | Colour-by-colour projections and scans of links | 25-27, 52, 104-109 | tested, fails | scan margin at physical cost carries the gap | sound (method failed, said so) |
| 9 | Effective actions with finite memory, kinetic smoothing | 26-28 | no | local part photon-true | priority; no method for the rest |
| 10 | Reverse information between the two ends of a circle | 25-29, 49, 50 | no | small cost at physical period carries the gap | sound |
| 11 | Log-heat criterion at logarithmic period | 30-62, 97 | no | carries the gap | as strong as the goal, no method |
| 12 | Uniqueness of the vacuum (zero sector) by heat and overlap tests | 43-54, 107-112 | yes (round 63) | photon-true | input supplied later |
| 13 | Zeros of the partition function in complex coupling | 35, 36, 132 | one step yes, target no | target carries the gap | sound for counts; rest without method |
| 14 | Charged sectors and transport of a centre twist | 36-44, 136, 178i-180i | no | carries the gap | sound but narrow; wide version untested |
| 15 | Local calibrations (MC35, PA37, CE37) as a continuum tuning | 34-47 | partly | photon-like scale | sound |
| 16 | Stochastic localization and drift | 45-51 | no | carries the gap | sound for the operator form; rest without method |
| 17 | Two- and three-circle swap tests | 46-49 | no | carries the gap | as strong as the goal, no method |
| 18 | Hypercontractive path between rows | 51-53 | partly | carries the gap | sound |
| 19 | Stationary overlap, weak Poincare and first-return tests | 50-54 | vacuum part yes | vacuum part photon-true | input supplied later (vacuum part) |
| 20 | Redrawing a whole time slab (AS53) | 53 | no | carries the gap | no method; not refuted |
| 21 | Raising the relative loss constant (ST54, AW54, SL54) | 54, 55 | no | carries the gap | as strong as the goal, no method |
| 22 | Gaussian displacement and positive splittings of the kernel, single-link divergence | 54 | no | carries the gap at physical time | sound for one term; whole expansion untried |
| 23 | Four-arc bridge norm below 1/sqrt(2) | 55, 56 | only small beta | carries the gap | as strong as the goal, no method |
| 24 | One sign per slab: assignment score and seam odds | 55-59 | no | carries the gap | as strong as the goal, no method |
| 25 | Last local crossing and rare returns (MA57, CR60) | 57-62, 111i-165i | no | range proved is photon-like | sound (method failed, said so) |
| 26 | Thin annulus exchange (MA59) | 59, 60 | replaced | carries the gap at large distance | sound |
| 27 | Surface and gradient tests at one width | 60, 61 | no | carries the gap | as strong as the goal, no method |
| 28 | Noise identity and endpoint force (FR62, CI62, FL64, DE64) | 62-183i | live | rate carries the gap, proved bounds do not | not left |
| 29 | Signed pressure expansion in cubes and winding corridors | 60-66, 99-117i | partly (DC115, SC116) | local pieces photon-true | sound |
| 30 | Shifted bridges and release of the end pins | 66-71 | no | physical length carries the gap | sound at short lengths |
| 31 | Zero residual at fixed coupling | 67-104, 117i-129i | yes (round 129i) | photon-true | input supplied later |
| 32 | Covariance of two seams, low-degree continuation in the seam strength | 97-99 | second step made unnecessary | first step carries the gap | sound |
| 33 | Tubes and winding products | 106 | in another form (round 138) | charged data only | sound |
| 34 | Slow-sector tests on wall records | 56, 112-131 | no | carries the gap | sound |
| 35 | Power of decay of the heat density | 129i-170i | improved, power 3 not reached | photon-true | sound |
| 36 | Late doubling inequality | 129i-138i | corrected power not tried | corrected form carries the gap | wrong constant in the test |
| 37 | Full seeds on cubes: delayed doubling, one-period sign test, returns of single links | 133-135 | no | carries the gap | sound at short scales; no method beyond |
| 38 | Dense forecast sum on one circle | 136, 137 | no | carries the gap | sound (order of steps) |
| 39 | Finite labels and a determinant sign | 138 | no | carries the gap | as strong as the goal, no method |
| 40 | Neutral purity at the first moving crossing | 138-144 | negative at that crossing | carries the gap | sound, on an unverified input |
| 41 | First ordinary heat crossings b_j | 142 | no | first step carries the gap, second does not | no reason given |
| 42 | Pressure and trace uppers at log-squared times (TP142, TH142, MP142) | 142-144 | negative at that crossing | carries the gap | sound, on an unverified input |
| 43 | Two raw ratios on one November run | 145-156i | no | bound on A carries the gap, on G does not | sound; no method |
| 44 | Block integrations stopped at weak coupling (RB143i) | 143i-148i, 172i | used as an exclusion | photon-like | not left |
| 45 | Inverse steps of the transfer | 147i-151i | partly | photon-true | sound |
| 46 | Erasing holes and what the rest of a row knows | 107-109, 154i-157i | no | photon-true | sound |
| 47 | Polar loops, counts of neutral levels | 152i-154i | no | photon-like scale | sound |
| 48 | Two-packet states and an isolated mass | 135-137 | no | assumes the mass | sound |
| 49 | Endpoint force: fixed pins, walls, grids, partial reveals | 171i-183i | only at short lengths | physical block carries the gap | sound for the narrow versions |
| 50 | Extending strong coupling | 1, 55-60, 72, 103 | larger range in the record | small beta only | sound |
| 51 | Persistent cells and several phases | 46-49 | made unnecessary | photon-true | input supplied later |
| 52 | Anisotropic (Hamiltonian) comparison | 21, 22 | no | another reference model | sound |
| 53 | Methods taken from number theory papers | 24-62 | not needed | neutral | sound |
| 54 | One inequality on a finite box, for all boundary values (OL97c) | 97 (57) | no | carries the gap | no reason given; I expect the test to be false |
| 55 | Slowest level: a finite list of periods plus a bound at the end | 97, 104, 105 | end bound yes, earlier periods no | earlier periods carry the gap | sound |
| 56 | Matching and nontriviality tests for the continuum limit | 97-106 | no | photon-true | sound |
| 57 | A noisy field shared by both arcs, with links or labels removed | 94-104 | fixed noise made unnecessary | fixed noise photon-true | sound |
| 58 | Two heat tests at one local crossing (an early and a late time) | 110-126 | no | early test carries the gap | sound; no method for the two bounds |
| 59 | Heat as a sum over angles and binary digits on one history | 107-121 | partly (fine digits) | the rest carries the gap | as strong as the goal, no method |
| 60 | Counting states at small energy density (DB130) | 130-132i | no | carries the gap | as strong as the goal, no method |

### 1. One-box test on ordinary partition functions

- **Aim.** Bound two integrals of connected plaquette correlations in one periodic box: H = Z_2^2/Z_4 bounded, and its defect D small or tending to zero (T/parts/one-box.md:66-73, (P4)-(P6) at 97-122).
- **Where.** Round 1 (15 Dec). T/parts/one-box.md, T/README.md:964-972.
- **Left.** "No estimate satisfying the new criterion on the physical trajectory is known here." (R2:472). Left by a change of priority on 16 Dec: "Prioritize the physical-period estimate in GA30 or a discriminating improvement" (G:564)
- **Next step named.** "Start with the two separated layer correlations (P6)" (G:566)
- **Done later?** No. Not in the thread. The same kind of target (one box, one small number) is the main open number of the record.
- **Photons?** Carries the gap: the second input (D to 0 on growing boxes) is false for free photons.
- **Reason for leaving.** No obstruction was found. It was left because no method was at hand. Sound as a choice, but it is not a refutation.

### 2. Shear test on the stress tensor

- **Aim.** With f(t)=t^8 C_X(t), X=T11-T22: if f is bounded and gets close to zero along any sequence, the gap follows ((A), T/parts/detect.md:3-8). A link to the pressure is in T/parts/bridge.md:3-9.
- **Where.** Round 1. T/parts/detect.md, F/detect.md, T/parts/bridge.md.
- **Left.** "We would prioritize (P6) and separately pursue the shear approach of Note 06" (R2:493)
- **Next step named.** "The Yang–Mills input is open" (T/parts/detect.md:8): bound f and find one sequence with f to 0.
- **Done later?** Not in the thread. The implication itself (one low reading gives the gap) was completed outside it, in rows 2456 and 2474 of the record. The low reading is still missing.
- **Photons?** The bound on f is also true for photons. The dip f to 0 is false for photons.
- **Reason for leaving.** Left for priority only. The implication was later supplied outside. What is missing is the dip, and no method for it is named.

### 3. Two-patch contraction and quasi-local entropy bound

- **Aim.** A power saving in the correlation of two small patches (T/parts/slab.md:3), or a pressure rate from rare local energy transfers (T/parts/outside.md).
- **Where.** Round 1. T/parts/slab.md, T/parts/outside.md.
- **Left.** "The strict critical-ratio saving for calibrated bounded marks is open." (R2:490); "A rate alone does not exclude extra vacua." (R2:491)
- **Next step named.** The strict saving. No method named; "I cannot prove either saving for that model" (T/parts/slab.md:3).
- **Done later?** No.
- **Photons?** The strict saving is false for photons.
- **Reason for leaving.** Sound. The saving is the goal in another form.

### 4. Sign or label record on one circle

- **Aim.** A binary label read on two opposite slices, with nearly equal weights and rare disagreement, controls the full trace.
- **Where.** Rounds 2-8. rare.md, harmonic.md, winding7.md, pair7.md, aligned7.md, blocks8.md, center8.md (F/).
- **Left.** "The required Wilson bound remains open." (R2:470); "Both estimates remain open." (R2:465); "The required lower bound for that law is open." (R2:464)
- **Next step named.** A lower bound on the shifted affinity, or on the probability of a stable prediction on physical tori.
- **Done later?** Taken up again in other words at rounds 55-58 (entry 24) and 134-135 (entry 37). Not proved.
- **Photons?** Carries the gap: the massless Gaussian has total cost of order (L/u)^3 ("the massless Gaussian control" (R2:463)).
- **Reason for leaving.** Sound. Only a bound without a method was left.

### 5. One neutral seed (J9 and its later shapes)

- **Aim.** One cube with neutral excess at most 1/4 at small u/n gives the gap on all larger cubes at that coupling.
- **Where.** Rounds 9, 117i, 118, 136-138. joint9.md, plateau9.md; later forms on four shapes (SP136, CR137, G6, G4, SC138).
- **Left.** "No such physical seed or matched construction has been obtained." (R2:457)
- **Next step named.** The seed on one physical box.
- **Done later?** Never obtained. At round 144 the place where it was sought (the gated first crossing) was found to be a short scale, see entry 40.
- **Photons?** Carries the gap (false for photons at every size).
- **Reason for leaving.** Sound. This is the box test again, with neutral states only.

### 6. Counts of light packets on seeds that pass

- **Aim.** Use Ward identities and packet counts to restrict which couplings can pass the seed, e.g. beta <= C n^(16/7+eps).
- **Where.** Rounds 10-17. match17.md, heat17.md and neighbours; R2:411-449.
- **Left.** "Reopen packet counts when they give an exclusion or a nontrivial calibration." (G:564)
- **Next step named.** None beyond that sentence.
- **Done later?** The exclusion of short scales was later done much better by RB143i/MS143i (entry 44).
- **Photons?** A statement about the photon-like window. It holds for free photons too, so it cannot give the gap.
- **Reason for leaving.** Sound: "A conditional test that a massless theory passes does not supply the missing estimate." (G:564)

### 7. Comparison with the adjoint (centre-blind) theory and a gas of centre defects

- **Aim.** Transfer a heat bound from the adjoint model to the Wilson model by an expansion in centre defects.
- **Where.** Rounds 17-30. adjoint17.md, eta25.md (CT25), decoded26.md (DC26), marks29.md (MA29), thermo30.md (TH30).
- **Left.** "Next estimate the signed continuous term in MA29.3 at inverse spacetime volume accuracy, or rule out slow extended modes directly." (R2:342). The route stops when round 30 turns to the period test ("Prioritize the physical-period estimate in GA30" (G:564)).
- **Next step named.** "target o(log L) total continuous-record cost along the path and a subcubic adjoint heat estimate at logarithmic physical time" (R2:338)
- **Done later?** No. MA29.3 is not taken up again after round 30 in the index.
- **Photons?** The comparison is neutral. The second input (subcubic adjoint heat) carries the gap and has no method.
- **Reason for leaving.** Left for priority. Nothing was refuted. But even if the comparison worked, a gap estimate for the adjoint theory would still be needed, so the step alone does not bring the gap closer.

### 8. Colour-by-colour projections and scans of links

- **Aim.** Erase or update one independent colour of links at a time and bound the loss of a slow state in each step.
- **Where.** Rounds 25-27, 52, 104-109. timeline25.md, offset104.md (OS104), tensor104.md (OW104), row105.md (RE105), wrap105.md (RU105), tensor106.md (IC106), critic106.md (CF106).
- **Left.** "Retire the short common-history IC106 scan margin in the presence of a surviving physical state." (S:390); "Retire that scan infimum for these schedules." (P:390)
- **Next step named.** "In two successive full-column colors, control the relative transverse data at the second placement after the first changes the actual staple fields." (P:354) Before that, in round 104: "bound the crossing probability for every cell union in OW104 (4) below by a fixed fraction of its smaller mass" (S:486).
- **Done later?** The next step was tested and gave an obstruction: "gives an explicit open set of Wilson rows retained by every selective update at the same central bond" (P:376).
- **Photons?** A positive scan margin at physical cost would be false for photons.
- **Reason for leaving.** Sound and correctly limited: "A scan failure leaves the physical loss open." (L/prior/round107.md:12) The method failed, not the goal.

### 9. Effective actions with finite memory, kinetic smoothing

- **Aim.** Integrate out time slices and find a coercive (convex) effective action for the retained rows.
- **Where.** Rounds 26-28. heat26.md, heat27.md (HJ27), kinetic27.md (KB27), kinetic28.md (KT28), bridge27.md (BR27).
- **Left.** "The auxiliary retained Perron factors still need a collective coercivity estimate." (R2:360)
- **Next step named.** That collective coercivity estimate.
- **Done later?** No. Dropped at round 30 with the others.
- **Photons?** Coercivity at physical scale is false for photons. Local coercivity is true for photons.
- **Reason for leaving.** Sound. No method for the collective estimate was named.

### 10. Reverse information between the two ends of a circle

- **Aim.** Uniform heat plus bounded reverse relative entropy at one period gives an edge (LP25). Then show the reverse cost is small.
- **Where.** Rounds 25, 26, 29, 49, 50. lift25-phase.md (LP25), reverse26.md (RQ26), lift29.md (L29), seam50.md, hat50.md, radial50.md (RAD50).
- **Left.** "Do not carry this lower past its weak-field hypothesis. The long-bridge upper requires new dynamics." (G:320); "Abandon a one-step comparison for that target if its reverse cost really is extensive." (G:322)
- **Next step named.** A bound on the reverse cost of a long bridge at physical period.
- **Done later?** No.
- **Photons?** RAD50 shows the cost is at least c(n/j)^3 in the weak window, as for photons ("The physical period lies outside the hypothesis." (R2:121)). A small cost at physical period is false for photons.
- **Reason for leaving.** Sound. The thread itself says the lower bound must not be extended.

### 11. Log-heat criterion at logarithmic period

- **Aim.** If log Tr R^(C log S) <= S^(delta+o(1)) with delta<3 on a cube of side S, a gap (3-delta)/C follows.
- **Where.** Rounds 30, 35, 40-42, 46, 60, 62, 97. activation30.md (GA30), TR42, AR60, CR62. Round 97 added sampling tests for the same number: PE97a (3), TP97b (5) (F/parity97b.md), TG97b (F/thermal97b.md). Still listed open as subcubic-heat (P:1557) and as joint-heat, posterior-parity (S:801, 816).
- **Left.** "A collapsing rare sign shows why a single joint-limit heat estimate cannot settle the vacuum." (G:200) The bound itself is only asked for: "Prove a strictly subcubic log heat bound on unbounded sides at each cutoff" (P:1558)
- **Next step named.** The heat bound at one coupling (CR62 (1)).
- **Done later?** No. Later rounds only gave lower bounds and ceilings for it (171i-176i, LY148i).
- **Photons?** Carries the gap: free photons give (S/log S)^3, i.e. delta=3.
- **Reason for leaving.** Sound. The criterion is a reformulation. Both outside checks say so (OP:395-400, 483-495; FA:438-446).

### 12. Uniqueness of the vacuum (zero sector) by heat and overlap tests

- **Aim.** Exclude a second invariant state in the limit, by resolvent, overlap or row-average tests.
- **Where.** Rounds 43-54. CE43, QB42, RF42, CR47, SL47, LW47, VS47, CR50, JD50, CW51, TN51, LT52-54. Taken up again for other phases in rounds 107-112: mixtures107.md (MI107), phase109.md (PV109), neutral110full.md (NS110a), cylinder110.md (CY110), match111.md (RM111), critic111.md (CR111).
- **Left.** "This replaces MA62 (6) for simplicity where all six comparisons and cutoff ergodicity hold." (G:190)
- **Next step named.** None for the first version; the input was supplied by MA63 (F/match63.md:72-76). For the phases of rounds 107-112: "The ratio $2(1-e^{-d})/g_0$ still needs a strict margin with $md\to0$." (S:300)
- **Done later?** Yes, by round 63 (MA63), for the selected ergodic law. MA63 repeats a result of the record (OP:331-356). The margin of NS110a was not proved.
- **Photons?** Also true for free photons (unique vacuum, no gap).
- **Reason for leaving.** Sound. Input later supplied. It never was an estimate of the gap.

### 13. Zeros of the partition function in complex coupling

- **Aim.** Bound the pressure change between periods by the zeros near the real axis (Fisher zeros), keeping signs.
- **Where.** Rounds 35, 36, and once more 132. physical35.md, physical36.md, outside132.md (FZ132).
- **Left.** "Next control those signed contributions near the real path, including the tiny-overlap regime." (R2:297); then "even a strip with width of order $\beta/\log\beta$ must contain zeros at late periods" (L/parts/gap--single132.md:11)
- **Next step named.** "Estimate the cancellation on harmonic tests, including the vicinity of the real coupling." (L/parts/gap--single132.md:11)
- **Done later?** The step after round 36 was taken once. FZ132 (2) bounds the heat by C n [beta^2 (r/beta)^(4n) + beta sqrt(D)], where D measures how far the zeros at periods n and 2n differ (F/outside132.md:19-24). The target (4) is D <= exp(-(2g/m) n) (F/outside132.md:63-66). It was not attacked. The record has a related negative result on another path: exact cancellation of the zeros of two periods fails (record/library/gap-newmath-astra62-max3-check-fable.md:159).
- **Photons?** The target is false for photons: a massless law needs D of order at least n^-8 (F/outside132.md:77). Counting zeros is not a test either way: "Absolute zero counts can fail for gapped transfers." (L/parts/gap--single132.md:11)
- **Reason for leaving.** Sound for the absolute count. The signed cancellation is untried, but no method for it is named.

### 14. Charged sectors and transport of a centre twist

- **Aim.** Show that turning on a centre flux costs little free energy, by moving the twist through a slab in local frames, and compare charged with neutral heat.
- **Where.** Rounds 36, 37, 43, 44, 136, 178i-180i. sector36.md (ES36), gas37.md, twist37.md (TW37), neutral43.md (NT43), vortex44.md (VT44), outside44.md (OT44).
- **Left.** "The two-layer lower bound rules out an extension of NT43 through the same full-law closeness estimate in its stated class" (G:488); "The unresolved price is after the interior variables are eliminated." (G:490)
- **Next step named.** "Revisit the trajectory approach if most planes can be read without losing control of the Jacobian." (G:490) and "A different marginal comparison or a compensated change of more link directions is needed." (G:488)
- **Done later?** No. Best bound: twist ratio at least c exp(-C n^2 log(2 beta)) for n >= sqrt(beta) (VT44 (1), F/vortex44.md:7-18). That cost still grows with the box. Rounds 178i-180i return to flux but only show that projecting on flux does not change the heat density.
- **Photons?** Low twist cost at growing side is what confinement gives. In four-dimensional U(1) in the Coulomb phase the magnetic twist cost at fixed aspect stays of order beta. So an upper bound tending to zero would separate SU(2) from photons.
- **Reason for leaving.** Sound but narrow. The obstruction covers only changes of variables that leave whole planes unread: "In particular no bound is claimed for an unrestricted transport." (F/outside44.md:22) and "It does not bound the overlap **after marginalizing to endpoints**." (F/outside44.md:20) So the wide version was left untested, and no method for it is named.

### 15. Local calibrations (MC35, PA37, CE37) as a continuum tuning

- **Aim.** Fix the coupling by a crossing of a local packet correlation, then look for a gap on that tuning.
- **Where.** Rounds 34-47. MC35, PA37, CE37, XC39, LC40, SF40, HT42, MW45-47.
- **Left.** "Keep this branch of the argument as a discriminating control." (G:552); "This calibration violates every subcubic power bound on log neutral heat at C log L." (G:554)
- **Next step named.** "seek a different nontrivial matched tuning" (G:552)
- **Done later?** Partly. Round 142 (AP138, CQ111) tried another first crossing and it failed for the same reason (entry 40). The November family is used from round 142 on as an outside input.
- **Photons?** The calibration lies at short distance: beta_m >= c m, far off asymptotic freedom (FA:572-592). There the theory looks like free photons. Later cell calibrations (WC104, MC106) have the same defect (S:404-406, 460-462).
- **Reason for leaving.** Sound.

### 16. Stochastic localization and drift

- **Aim.** Add Gaussian noise to the rows, follow the posterior, and bound the operator drift uniformly in volume.
- **Where.** Rounds 45-51. EL45, EC45, EX46, TS48, NE49, RD49, EX50, DY50, SC51.
- **Left.** "Abandon the projected operator budget as a uniform criterion on arbitrary volumes." (G:464); "There is no bound yet on the remaining interior integral." (R2:141)
- **Next step named.** "Keep the fixed-observable drift route distinct, and test it for both long waits and rare fields." (G:464)
- **Done later?** The interior integral was not bounded. The noise idea returns in CI62/FR62 (entry 28).
- **Photons?** A bounded interior integral at physical period is false for photons.
- **Reason for leaving.** Sound. The operator form is refuted for large volumes (many large directions). The fixed-observable form was left open, without a method.

### 17. Two- and three-circle swap tests

- **Aim.** Swap arcs between independent thermal circles and read the heat from the acceptance rate.
- **Where.** Rounds 46-49. SP46, LT48, LC48, PM48, DP48, CP49.
- **Left.** "Neither the Wilson comparison nor the purity floor is established." (R2:144)
- **Next step named.** "The current priority is the DP48 integral on three independent neutral circles." (G:366)
- **Done later?** No estimate followed. Purity comes back at round 142 (entry 40).
- **Photons?** A purity floor at small aspect is false for photons.
- **Reason for leaving.** Sound. Reformulation of the heat bound.

### 18. Hypercontractive path between rows

- **Aim.** Bound the information loss along a tilted path by hypercontractivity, with a component inequality lambda_j <= alpha j, alpha < 1/3.
- **Where.** Rounds 51-53. BP51, HS51, CR52, FC52, PO52, OS53, HC53, TN53.
- **Left.** "The stationary inequalities are open." (R2:113); "The required Wilson contraction, charge at the chosen running and matched continuum inputs are open." (R2:103)
- **Next step named.** "Test mesoscopic resampling or a direct collective loss." (G:288)
- **Done later?** Partly: AS53 (entry 20) is the mesoscopic resampling. The contraction was not proved.
- **Photons?** The contraction constant is false for photons.
- **Reason for leaving.** Sound. The local estimates do not control what the common exterior predicts ("This does not control what the exterior already predicts." (R2:106)).

### 19. Stationary overlap, weak Poincare and first-return tests

- **Aim.** Small overlap of two stationary rows, or a weak Poincare inequality, gives a polynomial heat bound and a simple vacuum.
- **Where.** Rounds 50-54. CR50, TN51, LT52, LT53, LT54.
- **Left.** "Both estimates are open." (R2:116); "A three-row chain defeats pricing it before pruning." (R2:91)
- **Next step named.** "Test the corresponding long overlap on the original slice, keeping the separate short heat and matching requirements." (G:256)
- **Done later?** No. The use for the vacuum became unnecessary after MA63.
- **Photons?** The heat part is false for photons. The vacuum part is true for them.
- **Reason for leaving.** Sound for the vacuum part (input later supplied). The heat part is a bound without a method.

### 20. Redrawing a whole time slab (AS53)

- **Aim.** A recurrence for the heat: the global overlap cost Q_j is at most a constant times the cost of redrawing one slab. If true at all periods up to T on one cube, the seed follows ((6)-(7), F/angular53.md:79-90).
- **Where.** Round 53. angular53.md, powers53.md (PS53), sampling53.md (SP53).
- **Left.** "The lower in (6) is **not proved for Wilson**." (F/angular53.md:84); "PS53 closes the common-power shortcut left open in AS53." (G:266)
- **Next step named.** "Use the Wilson interactions in (6) directly." (G:266) and "prove or disprove AS53 (6) with theta=1/2" (F/sources53.md:15, priority estimate).
- **Done later?** No. Round 54 moved to the relative loss constant (entry 21). AS53 (6) is not taken up again in the index.
- **Photons?** Carries the gap. Massive gas passes for every allowed width; the massless gas fails with a fixed margin (F/angular53.md:134-158; ratio 20/31 against 1/2).
- **Reason for leaving.** Sound. PS53 only excludes proofs that use transfer positivity alone, and says so (F/powers53.md:9). The remaining step is the inequality itself; no Wilson-specific way is named.

### 21. Raising the relative loss constant (ST54, AW54, SL54)

- **Aim.** On the four-dimensional limit law the loss I-R^L is at least 0.45806652 times a boosted difference. Any strictly larger common constant gives a gap.
- **Where.** Rounds 54, 55. strict54.md (ST54), angular54.md (AW54), slice54.md (SL54), modulated54.md (MW54), late55.md (LA55).
- **Left.** "The nonlinear strictness estimate survives waits but weakens for small loss or large support." (G:240); "Every proposed argument must beat the infinite free lattice scalar" (F/sources54.md:10-12).
- **Next step named.** "The next step is a Wilson estimate on the loss-weighted measure at the nonzero axial saddle." (G:234) "Seek control uniform in both." (G:240) "For the Wilson law, control localization in direction 1 of a cut representative of a near-extremizing sequence, with error in the loss form." (F/slice54.md:78) MW54 (5) narrows it to one momentum component between 1/(4l) and (log 2)/l at one physical length l (F/modulated54.md:5, 61-66).
- **Done later?** Not done: "In particular (5) remains an unproved Wilson estimate." (F/modulated54.md:84) A strict saving was proved only for readings of one time slice in one strip (SL54 (2)). "Fixed support of the initial word fails to give the same slack after waiting in a gapless control." (G:236)
- **Photons?** The constant is attained by massless fields. So a strict improvement carries the gap.
- **Reason for leaving.** Sound. A proof must see that low states with momentum near the light cone are absent. That is the gap.

### 22. Gaussian displacement and positive splittings of the kernel, single-link divergence

- **Aim.** Split the crossing kernel into positive parts, or price the loss by a triangular divergence identity over single links.
- **Where.** Round 54. GS54, RT54, TN54, ND54, PF54, PX54.
- **Left.** "TN54 (6a) excludes paying for just the one rank-one term over a large forest." (G:254); "The single-link bounds leave the accumulated divergence cost of ND54 (2)." (G:248)
- **Next step named.** "Try the whole positive expansion, or a different exact positive factorization of the Wilson kernel." (G:254)
- **Done later?** No.
- **Photons?** The accumulated loss at physical time is false for photons ("A Gaussian chain shows why the accumulated effect of the other links is essential." (R2:87)).
- **Reason for leaving.** Sound for the one-term version. The "whole positive expansion" was not tried, but it is only a representation, not an estimate.

### 23. Four-arc bridge norm below 1/sqrt(2)

- **Aim.** On a circle of four arcs, a conditional correlation strictly below 1/sqrt(2) at one physical stride bounds the full transfer.
- **Where.** Round 55-56. OF55, FR55, PB55, SC55, LR55, RC55, DS56.
- **Left.** "The next estimate is a uniform margin below $1/\sqrt2$ for the middle prediction on a four-arc Wilson bridge at a physical stride" (R2:68); "Their small energies are still uncontrolled." (R2:77)
- **Next step named.** "Try to bound the remaining prediction through the shared exterior on these bridges." (G:230)
- **Done later?** Only for beta < 50/243 (ST55, "at every stride and every side at least four for $0<\beta<50/243$" (R2:72)). For large beta not done.
- **Photons?** Carries the gap (norm at a physical stride near 1 for photons in large volume).
- **Reason for leaving.** Sound. Local budgets (staples, low-action cubes) are proved, the collective part is not, and no method for it is named.

### 24. One sign per slab: assignment score and seam odds

- **Aim.** Read one binary assignment on two thermal circles. A fixed margin in its posterior gives the heat seed.
- **Where.** Rounds 55-59. SW56, BS56, FI56, SC56, EN57, CP57, PE57, TT58, CHT58, CR58, CHC58, PE58.
- **Left.** "AN57 localizes the necessary estimate." (G:218) "Attack that cost or the CHC58 residual." (G:214) "Even one oscillator defeats a bound on the number of exceptional directions alone." (R2:48)
- **Next step named.** "Try CR58 (6) on the actual paired-row predictions, and the exact information threshold and matching tests in the handoff." (G:212)
- **Done later?** No bound at large beta. CO57 proves it only for 0 <= beta_W <= 0.42 ("This fixed-coupling estimate gives no nontrivial continuum limit." (R2:52)). The one-sign test returns as ST134 and FP136 (entries 37, 38).
- **Photons?** Carries the gap: the massless oscillator fails it ("The massless oscillator forces" (R2:58)).
- **Reason for leaving.** Sound. Reformulation of the seed.

### 25. Last local crossing and rare returns (MA57, CR60)

- **Aim.** Choose the spacing by the last crossing of a local correlation. Then show that rare records do not persist after one fixed wait.
- **Where.** Rounds 57-62, 111i, 114i, 157i-165i. match57.md, critic60.md, MF114i, PW157i, XC160i, SX161i, FE162i, BX163i, SH164i, EF164i, DP165i. Still listed open as last-crossing and rare-return (P:1575, 1581).
- **Left.** "A near-full count of angular combinations cannot certify the unrestricted return." (G:48); round 166i leaves it: "The finite density estimate with ordinary pins cannot be applied recursively to conditional sections after inversion." (L/prior/round166i.md:9)
- **Next step named.** "Attack the conditional dependence on the last angles and radial data with the actual grid readings retained." (G:48) "Reopen with a bound on changes in the *same* reading under the conditional redraws." (L/prior/round166i.md:9)
- **Done later?** No. Rounds 166i-170i changed to heat powers, 171i-183i to the endpoint force.
- **Photons?** Rare return at a growing crossing is false for photons. But every range actually proved (m <= beta^(1/2-eta)) is photon-like.
- **Reason for leaving.** Sound as a method failure. The criterion also needs a crossing at a physical scale; its existence is open ("Existence of a last crossing at each large coupling is open." (R2:50)).

### 26. Thin annulus exchange (MA59)

- **Aim.** Swap interiors of two copies through a thin annulus; bounded number of retries.
- **Where.** Rounds 59, 60. match59.md, critic60.md.
- **Left.** "Retire the thin annulus implementation of MA59 on CR60" (G:208) "It distinguishes the two assignments already at distances far below the proposed matching scale." (G:208)
- **Next step named.** "Instead test CR60 (2)" (G:208)
- **Done later?** CR60 (2) was worked on to round 165i (entry 25), not proved. The exact two-record test is a different object ("The exact two-record test is distinct." (R2:44)).
- **Photons?** Acceptance at fixed retries is false for photons at large distance.
- **Reason for leaving.** Sound and limited to that implementation. MA59 (3) itself stays in the list of open items (P:1588).

### 27. Surface and gradient tests at one width

- **Aim.** TT60 score, PE60 (5), MA60 (5a), PE61 (5), MA61 (3), TT61 (8): one number on one or two circles below a fixed ceiling.
- **Where.** Rounds 60, 61. tensor60.md, period60.md, match60.md, period61.md, match61.md. Still open as surface-loss and grid-loss (P:1563, 1569).
- **Left.** "Uniform local predictors fail on particular displays." (G:202) Then "Prioritize CR62 (1) at fixed coupling." (G:200)
- **Next step named.** "obtain MA61 (3) at one width uniformly over each bounded support class" (P:1564)
- **Done later?** MA60 (5a) was tried again in rounds 160i-164i for short scales only. The other numbers were not bounded.
- **Photons?** Carries the gap.
- **Reason for leaving.** Sound. Numbers without a method.

### 28. Noise identity and endpoint force (FR62, CI62, FL64, DE64)

- **Aim.** Exact formula: the doubling defect D_B is an integral of a force difference over a Gaussian noise time. Exponential decay in the period gives the gap (FR62 (7)); by DE64 the clean endpoint force j(0) is enough.
- **Where.** Rounds 62-75, 80-101, 113-129, 171i-183i. force62.md (FR62), circle62.md (CI62), detect64.md (DE64), flow64.md (FL64). Main live line (P:1507, 1533, 1545).
- **Left.** Not left; it is what the thread still runs. Within it many tests were left, see entries 30, 31, 32, 49.
- **Next step named.** "The force difference has to be small across the whole intermediate noise interval in integrated mean." (P:1546)
- **Done later?** Only powers or powers of logarithms in the period were obtained (UC129i, UP132i, SH170i, OS176i, TR177i).
- **Photons?** Carries the gap (exponential rate at fixed coupling). All proved bounds are photon-true.
- **Reason for leaving.** Sound. The identity is a reformulation (OP:442-464).

### 29. Signed pressure expansion in cubes and winding corridors

- **Aim.** Expand the pressure change between periods in local and winding pieces. Keep signs, bound the rest with one volume factor.
- **Where.** Rounds 60-66, 99-117i. outside60.md, outside64.md, boxes64.md, sources103i.md, remainder111i.md (RM111i), sources114i.md, cubes115.md (DC115), sources116-slow.md (SC116). Open as pressure-complement (P:1515).
- **Left.** "Retire absolute summation of OA60 §5's individual winding monomials at large coupling." (G:204); "The first attempt at summing two separated boxes from PW111i (2) alone pays for all partner positions." (L/prior/round114i.md:11) Round 117i then changed to a joint table of labels.
- **Next step named.** "Next test two separated cubes with both single-cube subtractions before summing displacements." (G:104) Also the signed partner sum in DP103i (F/sources103i.md:50).
- **Done later?** Partly. Round 114i did not do it: "Neither calculation controls that sum." (F/sources114i.md:52) DC115 then did it for the restricted graphs: rate c/L for each pair at separation at least C L, and the sum becomes a signed difference of susceptibilities of the three-dimensional row law. "Uniform control of these quantities as $s\to\infty$ at fixed $\beta$ remains open." (F/cubes115.md:36) The next test named there is the sign of chi(A_B)-chi(A_2B) for identical cubes (P:2155, S:150). SC116 did it for elementary squares only, with an error that grows with the volume (F/sources116-slow.md:36).
- **Photons?** At fixed coupling a bound with rate in the period carries the gap. The local pieces that were removed are photon-true.
- **Reason for leaving.** Sound, and correctly limited: "No failure of signed summability follows from either loss." (L/prior/round114i.md:11) But RM111i shows that what is left after the removals has the full rate of the pressure ("RM111i shows that the late remainder has the same exponential rate as the full pressure" (P:344)). So the open sum of the local pieces cannot by itself give the rate.

### 30. Shifted bridges and release of the end pins

- **Aim.** Compare a bridge with its shifted copy and contract the difference over blocks of physical length.
- **Where.** Rounds 66-71. CU66, VA67, CU68, MV70, RE71.
- **Left.** "A fixed contraction through blocks of length $O(L)$ along the whole shifted comparison fails even on the true pin averages." (G:172)
- **Next step named.** Contraction at longer lengths (m/L to infinity). Named again at MW133.
- **Done later?** No.
- **Photons?** The obstruction is a statement in the photon-like window L = beta^(2/5)/log. Contraction at physical length is false for photons.
- **Reason for leaving.** Sound at the lengths stated. It says nothing at physical length, and the thread says so.

### 31. Zero residual at fixed coupling

- **Aim.** Show that lim of log Z_n(s)/s^3 (space first) goes to zero in n at each fixed beta.
- **Where.** Rounds 67-104, 117i-129i. Settled by uniform129i.md (UC129i). The attempts with a shared noisy field are entry 57.
- **Left.** "hence a zero residual" (P:306); "Even zero residual leaves the positive rate of the pressure difference." (L/prior/round129i.md:14)
- **Next step named.** The rate (entry 28).
- **Done later?** Yes, settled by UC129i. Later made a power (entry 35).
- **Photons?** True for photons (their density goes like n^-3).
- **Reason for leaving.** Sound. Input later supplied. About 60 rounds went into a photon-true statement; the thread knew this ("Even zero residual at fixed coupling would leave the rate open." (L/prior/round78.md:7)).

### 32. Covariance of two seams, low-degree continuation in the seam strength

- **Aim.** Write the heat as an integral of a two-seam covariance over the seam strength t from 0 to beta and bound it at full strength.
- **Where.** Rounds 97-99. capture97c.md (CP97c), tiles97c.md (LC97c), common97c.md (CM97c), mixed97c.md (MS97c), and CG98, PR98, DG98, SB98, OL98, BR98, EH98, OC99, NL99. Listed open as connected-seams, local-seams, signed-seams, retained-exchange (S:772-787).
- **Left.** "Retire continuation by low total representation order." (P:416); "Retire separate absolute estimates of the two reads." (P:414)
- **Next step named.** "bound the integral of the two-seam conditional-mean covariance on $\epsilon\beta\le u\le(1-\epsilon)\beta$ under the square-root tilt, before bounding either mean separately" (P:406). Also "Bound $\mathsf I(G;Z\mid G_u)/s^3$ as space then $B$ grow, on a sequence of arbitrarily small fixed $u>0$." (P:400)
- **Done later?** No for the first. The second (fixed u, zero residual) was made unnecessary by UC129i.
- **Photons?** The first is false for photons at logarithmic period ("Massless Bose heat still fits the present upper allowances." (P:406)).
- **Reason for leaving.** Sound. SB98 shows low orders carry an exponentially small share at full coupling. The covariance integral is a reformulation.

### 33. Tubes and winding products

- **Aim.** Center-flip averages over many separated winding tubes, and the gain in prediction from long products.
- **Where.** Round 106. TC106, PF106, AF106.
- **Left.** "The algebraic sign average need not be small, and normalization after a long wait can expose tiny residuals." (P:386)
- **Next step named.** "Test the surviving tube-even data, especially joint functions of relative transverse shapes in two different corridors." (P:386)
- **Done later?** Not in this form. DR/neutral folding of round 138 removed the charged part another way (NF138).
- **Photons?** TC106 bounds tube-odd readings for b=o(beta^(1/11)), a short scale. It does not touch neutral states.
- **Reason for leaving.** Sound. It only removes charged data.

### 34. Slow-sector tests on wall records

- **Aim.** Bound log heat by the information between a row and records on a thin grid of walls (NW124, TW123, RK125, ET126, WT126, decoy tests 127-128).
- **Where.** Rounds 112-131; earlier forms in round 56 (SW56, OP56, WA56, WT56; L/history/gap-through-ar60.md:976-996). Results in S:1-390.
- **Left.** "Retire that universal demand there." (S:36); "Retire the gated and ungated single-tree marks for logarithmic calibration." (S:60); "Reject the route through an $O(S^{-4/5})$ two-direction residual." (S:254)
- **Next step named.** "Test $\limsup I(X_0;A)<(\log 2)/3$ on a moving calibration" (S:34); "Prove a relative comparison on adjoint collars or estimate rare adjoint returns." (S:8)
- **Done later?** No. Rounds 132-138 moved to seeds on cubes. Walls came back in 178i-182i for the force (entry 49).
- **Photons?** I(X_0;A) below a constant at period C log S is false for photons (it would grow like the heat).
- **Reason for leaving.** Sound. Each retirement is about one test function or one schedule and is stated that way.

### 35. Power of decay of the heat density

- **Aim.** Bound a_beta(n) = lim log Z_n(s)/s^3 by n^-p uniformly in beta.
- **Where.** Rounds 129i-170i. UC129i, UP132i (1/11), RP132, TC136 (2/15), UF137 (5/36), CP166i, DC167i, ES168i, MT169i, SH170i (0.2151...).
- **Left.** "A scalar estimate permitting a massless gas is insufficient." (L/prior/round168i.md:7) "yet GF shows that even faster summable decay allows a massless spectrum." (G:38)
- **Next step named.** "Test conditional centering on disjoint Wilson patches and contraction of the two physical bridge predictions." (G:38)
- **Done later?** The power was improved six times. The better power 3 (photon value) was not reached.
- **Photons?** Photon-true up to p=3.
- **Reason for leaving.** Sound. By itself no power gives the gap. But see entry 36: a power above 3/2 would be the entry fee of a corrected doubling argument.

### 36. Late doubling inequality

- **Aim.** a(2n) <= K n^p a(n)^2 for late n at fixed coupling, after the spatial limit. With one late period n where 2^p K n^p a(n) < 1 it iterates to an exponential (DB130 (6), F/doubling130.md:80-88).
- **Where.** Rounds 129i-138i. Named in F/sources129i.md:28 with 0 < p < 3. Narrowed to p < 1/11 in F/sources132i.md:34 and P:302, because the entry was proved for these p. Shown false for p < 3/2 at small beta in F/dispersion138i.md:3-16 and F/sources138i.md:5-12. See also F/entropy133.md:112 (free massive scalar).
- **Left.** "Prove or refute the late inequality $a_\beta(2n)\le K_\beta n^p a_\beta(n)^2$ itself" (P:302); "Retire the 132i continuation with $0<p<1/11$ as a universal test." (G:88)
- **Next step named.** "A target is $K_\beta n^p$ with $0<p<3$ and one actual entry period with $2^p K_\beta n^p a_\beta(n)<1$." (F/sources129i.md:28) After the refutation: "A test with the wrong power can fail even if an exponential holds." (L/prior/round138i.md:11)
- **Done later?** I found no attempt with 3/2 <= p < 3 at large beta. The thread replaced the test by a delayed doubling on finite cubes (DL133, entry 37).
- **Photons?** With p < 3/2 it is false for every gapped theory with an ordinary particle, since the ratio a(2n)/a(n)^2 then grows like n^(3/2). With 3/2 <= p < 3 it is false for photons (their ratio grows like n^3) and allowed for a gapped theory. So the corrected form carries the gap.
- **Reason for leaving.** The retirement is sound for the narrowed power: "In this regime DB130 (6) works with $r=3/2$, and every smaller power fails." (F/dispersion138i.md:16) The narrowing itself was the mistake: a wrong power, not a wrong idea. The thread corrected it, but did not go back to the wider range of round 129i. See section 3, point c.

### 37. Full seeds on cubes: delayed doubling, one-period sign test, returns of single links

- **Aim.** DL133: six delayed doublings x_(j+1) <= K m^(1/32) x_j^2 + K m^-4. ST134: a clipped sum of sign discriminations at most 1/550 at one physical period. GS135, LC135: the same number bounded by returns of single links (1/1100, 1/600).
- **Where.** Rounds 133-135. delay133.md (DL133), stopped134.md (ST134), signed135.md (GS135), local135.md (LC135). Decisions in L/parts/gap--separated133.md, gap--crossing134.md, gap--return135.md.
- **Left.** "shows that on the RE71 and OS40 inputs every delayed comparison below fails on ordinary Wilson SU(2) when $m\le C L$" (L/parts/gap--separated133.md:8); "Neither the required mean bound nor integration of a conditioned Wilson law at low cost follows." (L/parts/gap--crossing134.md:12) "Deprioritize improving sign counts." (L/parts/gap--return135.md:28)
- **Next step named.** "Test the last one first." (P:290) "Attack the covariances of the retained modes by (1) across several strides and test (3) directly where updates freeze." (L/parts/gap--return135.md:28)
- **Done later?** No. Round 136 shows the full seed needs beta = O(sqrt(m) log^(7/2) m) ("would therefore require $\beta_m=O(\sqrt m\log^{7/2}m)$" (P:296)), then neutral seeds replace it.
- **Photons?** Carries the gap: "A massive free oscillator gas passes with sufficient delay, whereas even one collapsing binary mode precludes the conclusion." (L/parts/gap--separated133.md:16)
- **Reason for leaving.** Sound. The refutations are for short scales (m <= C L) and are stated so. No method for the numbers.

### 38. Dense forecast sum on one circle

- **Aim.** Add up the squared changes of the forecasts link by link; the part from separated boxes and windings is small; the dense rest must be below 1/3000 (later 1/1700, 1/48).
- **Where.** Rounds 136, 137. FP136, BR136, CB136, UR136, NP137, SH137, CG137.
- **Left.** "Small mean cost per link does not suffice." (P:270) "Once both private paths are used up the two-color estimate no longer applies." (P:270)
- **Next step named.** "Bound the sum in NP137 (6) after SH137 by integrating each gate against the two different posteriors in CG137 (11), including flags, before squaring." (P:262)
- **Done later?** No. Round 138 replaced the records by finite labels (entry 39).
- **Photons?** The remaining sum below a constant is false for photons (it contains the heat).
- **Reason for leaving.** Sound. UR136 shows that squaring too early drives the test to one; this is a failure of that order of steps only.

### 39. Finite labels and a determinant sign

- **Aim.** Replace all continuous records by one noisy label per coarse edge; the seed becomes the sign of a determinant.
- **Where.** Round 138. RR137, FR138, CN138, FD138, DS138, DF138, ST138.
- **Left.** "Retire a uniform absolute-action comparison at this lag." (P:254) "Neither estimate, a matched construction nor a physical lower edge has been obtained." (P:250)
- **Next step named.** "Prove the strict sign in FD138 (1)" (P:238)
- **Done later?** No.
- **Photons?** Carries the gap (the sign fails for photons).
- **Reason for leaving.** Sound. The reduction to finite tables is exact up to small errors, but the sign is the seed again.

### 40. Neutral purity at the first moving crossing

- **Aim.** One lower bound C_2t/C_t^2 >= .50175 at n=64t (neutral trace on one cube) gives the seed.
- **Where.** Rounds 138-144. G6, G4, SC138, CP142, CR142, RW142, PU142. purity142.md:114-116.
- **Left.** "On RB143i and GL143i retire the gated .50175 lower." (P:1767) Reason: "This puts that calibration in a weak regime at **every fixed multiple** of its chosen physical spacing scale" (F/sources144.md:7). Before that: "No such Wilson lower bound has been proved." (F/purity142.md:114).
- **Next step named.** "Reopen the claim if the interval producer, the prolonged stage or the normalized Gaussian comparison fails." (F/sources144.md:7). On another calibration the number itself is untouched.
- **Done later?** Yes, in the negative for that crossing: WP144 gives C_2v/C_v^2 < .00003 there.
- **Photons?** Carries the gap (purity goes to 0 for photons on large cubes).
- **Reason for leaving.** Sound for the gated crossing, given the unverified November input RB143i. The purity number at a truly physical scale was not refuted; it is the box test again.

### 41. First ordinary heat crossings b_j

- **Aim.** Let b_j be the first beta where the heat U_j on the cube (2j)^3 reaches a small constant. For every beta <= b_j all cubes of side >= 2j contract at rate about 1/j ((1)-(2), F/frontier142.md:13-32).
- **Where.** Round 142. frontier142.md.
- **Left.** "The ordinary first crossings provide a rigorous target for a local lower estimate, not evidence for its sign" (F/frontier142.md:85).
- **Next step named.** "Independently try to prove $\beta_m^{\rm per}\le b_{\lceil K m\rceil}$ on a subsequence at one fixed $K>4$, or obtain a positive stationary centered local return at $b_j$ with uniformly bounded raw second norm." (P:202)
- **Done later?** No. Round 143i turned to the stopped block integrals and did not return to it.
- **Photons?** b_j to infinity is the gap at every coupling (F/frontier142.md:57). It is false for compact U(1), which has a Coulomb phase. The second step (a surviving local signal) is photon-true.
- **Reason for leaving.** Not refuted. It was dropped without a stated reason. It is a clean reformulation (gap for free at b_j; missing: b_j unbounded and a surviving signal). See section 3.

### 42. Pressure and trace uppers at log-squared times (TP142, TH142, MP142)

- **Aim.** Decay of m^3 v [p(v)-p(2v)] like exp(-a log^2 m) at v about m log^2 m, or a polynomial bound for the neutral trace on the November family.
- **Where.** Rounds 142-144. tensor142.md, pressure142.md, match142.md.
- **Left.** "Neither upper is established." (F/sources142.md:14-15). At the AP138 crossing HV144 and WP144 then contradict it.
- **Next step named.** "Seek $r(v)\le1/108$ together with $P_m\le\exp-(a+o(1))\log^2m$ for some fixed $a>0$." (P:184)
- **Done later?** For the AP138 crossing: refuted on RB143i inputs. For the November family: continued as entry 43.
- **Photons?** Carries the gap.
- **Reason for leaving.** Sound.

### 43. Two raw ratios on one November run

- **Aim.** Two ratios of ordinary partition functions, A (thermal) and G (shape). If log A <= D log L and log G <= L^a with a<1, every phase on that run has edge at least 3(1-a)/C (F/sources145.md:9-24).
- **Where.** Rounds 145-156i. sources145.md, ten145.md, rect145.md, AR146i, SL146i, OP149i, CW148i.
- **Left.** "some single issued run defeats the two bounds in 145 (2) together" (G:86) (if the constants are fixed first). Attempts on A stop at "Applying OP149i (6) to many lists simultaneously still moves only one time coordinate." (L/prior/round152i.md:9) and "Expanding the two cyclic boundary vectors across pairs costs the product of their Schmidt coefficient sums." (L/prior/round153i.md:10)
- **Next step named.** "Fix the run first." (G:84) "A separate moment estimate suppressing their simultaneous alignment could reopen this attack." (L/prior/round152i.md:9) "Reopen with a cost on the same vectors before the absolute sum." (L/prior/round153i.md:10)
- **Done later?** No. From round 157i the thread works on other lines. Both uppers remain open.
- **Photons?** The bound on G is photon-true (log G stays bounded in the weak window, "$\log G$ stays bounded" (G:84)). The bound on A is false for photons (log A is of order (s/B)^3).
- **Reason for leaving.** Sound. The two reopen conditions name obstacles, not methods.

### 44. Block integrations stopped at weak coupling (RB143i)

- **Aim.** Push the Wilson law through n block steps of the November construction while the running coupling is still weak: scales r with (kappa+eta) log r <= beta, kappa=11/(3 pi^2) (F/blocking143i.md:5-21).
- **Where.** Rounds 143i-148i, 172i. blocking143i.md, gaussian143i.md, signal143i.md (MS143i), LT143i, HT143i, WP144, LY148i, RT172i.
- **Left.** Used as an exclusion, not left. "Test the gated first crossing directly by stopping the Wilson block integrals before strong coupling." (P:182)
- **Next step named.** "The proof does not assert convergence for the tuned November family at its own physical scale. In that regime (1) has no fixed margin." (F/blocking143i.md:21)
- **Done later?** Used later in LY148i and RT172i. No step to the physical scale was tried.
- **Photons?** All consequences are photon-like: lower bounds for the heat, upper bounds for the rate.
- **Reason for leaving.** Sound. This is the only place in the thread where the running coupling enters. See section 5 (f).

### 45. Inverse steps of the transfer

- **Aim.** Move a plaquette mark back in time through the inverse transfer, to bound the thermal ratio A from above.
- **Where.** Rounds 147i-151i. HF147i, OR147i, IV148i, IM148i, HT149i, VG149i, UV149i, RC150i, LC150i, RI151i.
- **Left.** "the unrestricted long inverse fails even on the stationary input" (L/prior/round149i.md:19); threshold 5/4: "fails at every finite $K$, even at fixed volume and coupling" (P:156)
- **Next step named.** "Restrict the outgoing energy before attempting a longer move." (G:80)
- **Done later?** Yes. LC150i bounds one full move after an energy cut, RI151i a fixed number of moves. The length stays of order one lattice step.
- **Photons?** The estimates are local and photon-true.
- **Reason for leaving.** Sound. Input for a move of physical length is missing and no method is named.

### 46. Erasing holes and what the rest of a row knows

- **Aim.** Erase many separated cubes from a row and show that slow states lose little; then price the retained part.
- **Where.** First in rounds 107-109: bulk107.md (BG107), hole108.md (RH108), growing108.md (RH108a), array109.md (AD109), exterior109.md (AD109a), bochner109.md (BP109). Again in rounds 154i-157i: OE154i, LD155i, HC155i, HX156i, SD157i.
- **Left.** "A slow collective direction can survive deleting every individual cube." (S:350) "A free scalar shows why the retained prediction must itself be priced." (G:68)
- **Next step named.** "The full heat on the retained coordinates and the physical shape upper of 145 remain open on a fixed interacting run." (G:66)
- **Done later?** No.
- **Photons?** Erasing with small loss is photon-true. A price for the retained part is false for photons.
- **Reason for leaving.** Sound. The erasure results do not touch slow states carried by the retained links.

### 47. Polar loops, counts of neutral levels

- **Aim.** Transverse averages of long loops: law, energies, number of levels, share of the heat they see.
- **Where.** Rounds 152i-154i. LR152i, LA152i, TU153i-TR153i, TH153i, MC154i.
- **Left.** "gives a family where the positive fraction of neutral heat seen by these loops vanishes at every wait" (G:72)
- **Next step named.** "Control of the retained data and the full pressure is open." (G:72)
- **Done later?** No.
- **Photons?** All results are in the short window (beta >= J^2 or similar) and photon-like.
- **Reason for leaving.** Sound.

### 48. Two-packet states and an isolated mass

- **Aim.** If a bounded mark had an isolated positive mass, the two-particle continuum would follow; test whether the calibrated motion has such a mass.
- **Where.** Rounds 135-137. DP135, SS136, EA137.
- **Left.** "Neither those inputs nor totality on rare sectors or interacting identification is established." (P:288) "A separate massless factor can leave all the selected returns unchanged." (P:272)
- **Next step named.** "Test whether $Q_\infty>0$ for the calibrated mark and whether the near-diagonal remainder has that moment." (P:272)
- **Done later?** No.
- **Photons?** An isolated positive mass is false for photons, but the test permits an extra massless sector.
- **Reason for leaving.** Sound. It assumes the mass it would need to prove.

### 49. Endpoint force: fixed pins, walls, grids, partial reveals

- **Aim.** Contraction of the force difference over one physical block, with the common part of the two pins cancelled.
- **Where.** Rounds 171i-183i. OL171i, MI171i, ST172i, LY172i, BG172i, DM173i, OS176i, CT176i, TR177i, SC178i, VS178i, GW178i, DL179i, RE180i, FL181i, LS182i.
- **Left.** "A uniform relative bound at the same fixed pins fails on the ordinary law." (G:24) "No counterexample to contraction on the ordinary law follows." (L/prior/round174i.md:7) "Neither attempt disproves contraction under the unrestricted Wilson law." (L/prior/round175i.md:9) "The absolute estimates still allow a massless power law." (G:18)
- **Next step named.** "test loss of the latter over a physical block after averaging the pins" (G:24); "Keep their nonlinear prediction errors paired in OS (5) and isolate the large eigenvalues before judging contraction." (G:26); "Test the remaining two-tip divergence at adjacent lengths." (G:14)
- **Done later?** In part, only at short lengths (up to beta^(9/17)), where the result is a vanishing loss, as for photons. Round 183i was running.
- **Photons?** Contraction over a physical block is false for photons.
- **Reason for leaving.** Sound. The narrow versions (fixed pins, narrow strips, partial reveals) are refuted and the text says that the wide version is untouched.

### 50. Extending strong coupling

- **Aim.** Direct influence bounds, two-line integration, polymer sums.
- **Where.** Rounds 1, 55-60, 72, 103. strong.md, ST55 (beta < 50/243), CO57 (0.42), OA60 (0.72), HC72, tensor103.md (TL103, beta <= 4/5).
- **Left.** "The private-neighbor obstruction excludes its direct extension to growing coupling." (G:220); "Its absolute winding sum fails for" (R2:42)
- **Next step named.** "Try the full thermal propagation estimate or CP57 (8) on every stationary direction." (G:220)
- **Done later?** The last step reached beta <= 0.8 for all states and all waits (TL103 (1)-(2), F/tensor103.md:5-19). "A perfect enumeration with the scalar charges of TL103 §6 still fails by $\beta=0.813$." (S:506) The record holds a slightly larger range (0.816).
- **Photons?** Fixed small beta. Says nothing about the continuum.
- **Reason for leaving.** Sound. Known limits of absolute expansions.

### 51. Persistent cells and several phases

- **Aim.** Test whether macroscopic cells with different action persist, and retune the coupling at a pressure cusp to get a simple vacuum.
- **Where.** Rounds 46-49. PC46, TN47, SP48, PH49.
- **Left.** "The local scalar pressure does not distinguish all cells." (G:360) "These tests do not give uniqueness at the original crossing." (R2:133)
- **Next step named.** "Retain PH49 at the original crossing and the separate fixed-size matching test." (G:340)
- **Done later?** Made unnecessary for the vacuum by MA63.
- **Photons?** Photon-true (one phase, simple vacuum).
- **Reason for leaving.** Sound. Input later supplied.

### 52. Anisotropic (Hamiltonian) comparison

- **Aim.** Compare the isotropic Wilson law with a strongly anisotropic one where a plaquette Hamiltonian gap is known.
- **Where.** Rounds 21, 22. PB22, IS22, CT21.
- **Left.** "spatially homogeneous isotropy remains outside the interval" (R2:389)
- **Next step named.** None beyond that.
- **Done later?** No.
- **Photons?** The Hamiltonian gap used (at least 1/28 per plaquette at any stiffness) is for a different, partly disordered reference. The chi-square cost grows exponentially.
- **Reason for leaving.** Sound. The two laws are exponentially far apart.

### 53. Methods taken from number theory papers

- **Aim.** Tensor powers, iterated lifts, common periods, p-adic moments as templates for heat bounds.
- **Where.** Rounds 24-62, side readings. AL28, AR28, TK45, TC45 and reading files.
- **Left.** "separates strong congruences from real spectral control" (R2:344)
- **Next step named.** None of its own.
- **Done later?** They fed the replication steps of entries 24 and 37.
- **Photons?** Neutral.
- **Reason for leaving.** Sound. No estimate depends on them ("No number-theory assertion is a premise." (G:562)).

### 54. One inequality on a finite box, for all boundary values (OL97c)

- **Aim.** One strict inequality for vector fields on a finite box of links, tested with every possible boundary value, gives contraction e^(-h) per step on all larger tori ((1)-(3), F/outside97c.md:26-40). With h = g a and a box of physical size this would be the gap.
- **Where.** Round 97 (20 Dec). outside97c.md. Listed open as local-Hessian (S:781), not among the 13. A sibling is the stationary divergence test CP57 (3)-(7) (F/critic57.md:35-75, round 57).
- **Left.** "The uniform collar inequality there is unproved." (S:592) No later round returns to it. Round 98 tested another idea (F/outside98.md:5).
- **Next step named.** "Test OL97c (2) with integer bases, $q=\beta$, $h=ga$ and region side of order $1/a$. Keep signed mixed terms and seek an adverse pin before attempting the uniform bound." (S:781)
- **Done later?** No. A word search finds OL97c only in S:592, 780-781, 931-933, in the search note F/outside98.md:81 and in its own file. The record has a related obstruction: mixing that is uniform over all volumes and all boundary values fails above beta about 1.01 (Proposition CA-FAIL, record/library/gap-bridge-exercise-opus.md:337). That proof uses a thin slab with pinned sides, so it does not decide the test on cubes.
- **Photons?** Carries the gap: a massless field fails it (F/outside97c.md:181), because the test would give a rate on all larger tori.
- **Reason for leaving.** No reason is given; the line was simply not taken up again. This is the one last step in the thread that is an explicit inequality with a stated first move. I expect the inequality to be false for SU(2) at large beta, for a reason the file does not mention (the topological charge is almost conserved by the local dynamics). See section 3, point a.

### 55. Slowest level: a finite list of periods plus a bound at the end

- **Aim.** Exclude one slow level after all waits. Bound the excited trace on periods B, 2B, 4B, ... up to a last one, and after that use a crude bound such as 1-r_1 >= exp(-C(s^3+beta)).
- **Where.** Rounds 97, 104, 105. period97a.md (PE97a), terminal97b.md (TE97b), improved97b.md (TW97b), theta104.md (TL104), theta104power.md (TP104), wilson105.md (WR105).
- **Left.** "Retire further isolated improvements to the terminal exponent. Attack the ratio of two bridges before the volume cost is incurred." (S:602) Later: "Increasing path length alone still pays an extensive fluctuation cost." (S:470)
- **Next step named.** "In TW97b (7), compare two paths before Jensen with and without interchanging the terminals." (S:797) "Try to cancel the cost of both short interpolations relative to the stationary mean." (S:478) Listed open as last-crossing (S:831), paired-bridges (S:797), longer-block (S:804).
- **Done later?** The bound at the end was improved once, to -log(1-r_1) = o(s^3) (TL104, S:476). The bounds at the earlier, physical periods were not done.
- **Photons?** The bounds at the end are true for photons and for any slow level. The bounds at the earlier periods carry the gap.
- **Reason for leaving.** Sound. The thread says itself: "A level at physical energy $e^{-\sqrt{s^3}}$ still passes the new estimate in §5." (S:478)

### 56. Matching and nontriviality tests for the continuum limit

- **Aim.** Show that a limit along a chosen coupling is nontrivial and has a simple vacuum: face tests, alternating columns, ordered words, a radial contrast of plaquette spectra.
- **Where.** Rounds 97-106. faces97b.md (FA97b), smear97a.md (SM97a), matching97c.md (MC97c), matching98.md, matching100.md (MC100), match104.md (MC104), wick104.md (WC104), and MC106.
- **Left.** At the short couplings where the tests can be carried out they give a gapless limit: "Keep this as an adverse calibration." (S:406) "A massless scalar passes the column test but fails the heat test." (S:594)
- **Next step named.** "At the intended running seek (1) for actual renormalized fields through two marks with nonvanishing centered norm." (S:576) "seek a positive radial contrast at the new normalization (2) on a specified running" (S:506)
- **Done later?** Not at a physical running. Listed open as face-match, ordered-Wilson, separated-column (S:784, 794, 807).
- **Photons?** Photon-true. Free photons have a nontrivial limit and a simple vacuum.
- **Reason for leaving.** Sound. These tests are needed for the full problem, but they are not estimates of the gap.

### 57. A noisy field shared by both arcs, with links or labels removed

- **Aim.** Show that the information left in the common noisy field of the two arcs vanishes per site at fixed noise. Means: deleting links, labels or walls, or a signed comparison of two redraws at the same precision.
- **Where.** Rounds 94-104. signed97a.md (SE97a), entropy100.md (ES100), bridge100.md (LB100), profile100.md (PF100), locality101.md (SD101), tensor101.md (DE101), wall101.md (SW101), tail102.md (RT102), caps103.md (CP103).
- **Left.** "Positivity, locality and the Gaussian sum by themselves cannot prove the strict comparison." (S:564)
- **Next step named.** "At fixed coupling estimate the signed difference of conditional log densities in LB100 (6) for two redraws at the same precision, keeping the local action." (S:580) Also "Test arbitrarily small fixed $u$ at fixed coupling first, space then period, then ask for a physical exponential rate at shrinking $u$." (S:568)
- **Done later?** The first part (zero residual at fixed noise) was made unnecessary by UC129i (entry 31). The exponential version at shrinking noise was not done.
- **Photons?** At fixed noise the statement is true for photons. With a physical rate at shrinking noise it carries the gap.
- **Reason for leaving.** Sound. The obstructions are proved for comparison models (Ising spins, nonlocal weights), and the texts say so.

### 58. Two heat tests at one local crossing (an early and a late time)

- **Aim.** Fix the coupling by the first crossing of a bounded local reading on a cube of side s = m^12. Put S = s/m. Two bounds then give a simple vacuum and an edge: the log heat at a time of about C m log S is at most S^delta with delta < 3, and the trace at a later time m S^a stays below 2. The edge is at least (3-2a-delta)/C (TL122 (1), S:54; AP118, S:106).
- **Where.** Rounds 110-126. calibrate111.md (CQ111), refine111.md (RL111), match112.md (MP112), fourier112.md (FT112), motion113.md (LM113), robust113.md (RC113), rectangles114.md (SA114), packing118.md (AP118), neutral119.md (NZ119), matching119.md (GM119), transport121.md (TR121), quarter121.md (QT121), gate121.md (PG121), lifts122.md (TL122), lifts125.md (TL125).
- **Left.** "Retire this choice for a logarithmic calibration." (S:64) "Retire the gated and ungated single-tree marks for logarithmic calibration." (S:60) The two tests themselves stayed open: "Neither physical input, nontrivial total matching nor independent verification follows." (S:54)
- **Next step named.** "For joint-heat estimate the signed middle integral of TC116 (2) on a factor-of-two band, tracking any cancellation between bands." (S:110) "seek a moving mark using alternative paths" (S:64)
- **Done later?** The two bounds were not proved. From round 132 on the thread asked for one seed on a cube instead (entries 37, 5).
- **Photons?** The early test carries the gap: free photons give S^3 up to logarithms. "The zero-deleted massless gas fails and a hidden slow sign defeats the late test." (S:54)
- **Reason for leaving.** Sound. The obstruction concerns the marks that were tested, and the text says so: "No conclusion about arbitrary readings, the full continuum match or the physical gap." (S:60) The two bounds are numbers without a method.

### 59. Heat as a sum over angles and binary digits on one history

- **Aim.** Reveal the links of one row angle by angle and digit by digit. Write the log heat as a sum of nonnegative charges on the ordinary circle. Show that the fine digits and most links cost little. Then bound the rest.
- **Where.** Rounds 107-121. openai107x.md (DS107x), agreement108.md (HA108), balance109.md (BA109), period110.md (CP110), shear110.md (SH110), tensor110.md (OP110), shared111.md (SI111), euclid111.md (EO111), period111.md (RP111), period114.md (RP114), prefix115.md (PF115), affine116.md (AC116), external116.md (SE116), blocks116.md (TC116), openai119.md (MP119), score121.md (PS121).
- **Left.** "A control with a single arbitrarily slow state passes all the early tests." (S:318) "The local exponential moment pays for discarded tails but gives no cancellation across the physical interval." (S:314)
- **Next step named.** "Attack the conditional six-face force difference in HA108 (3) on the coarse angles with the common prefix retained." (S:346)
- **Done later?** In part. The fine digits and a growing share of the links were priced. The coarse middle part was not. The same question comes back in entries 38 and 39.
- **Photons?** The proved part (fine digits, short chords) is true for photons. The part that is left contains the heat and carries the gap.
- **Reason for leaving.** Sound. The remaining sum is the heat again, and no method for it is named.

### 60. Counting states at small energy density (DB130)

- **Aim.** At each fine cutoff, bound the number of states with total energy at most x per site by exp[V (m/g) x log(1/x)], for some x going to 0. This is equivalent to a decay rate of at least g for the heat density ((2) and (4), F/doubling130.md:50-68).
- **Where.** Rounds 130-132i. doubling130.md (DB130), count132i.md (CN132i), band132i.md (BL132i).
- **Left.** "The coefficient of $x\log(1/x)$ required in DB130 (4) remains uncontrolled from above at large coupling." (F/sources132i.md:27)
- **Next step named.** "it suffices by (2)–(4) to upper bound the count on selected energy-density windows" (F/doubling130.md:90). The obstacle is named too: "Reversing it by deleting spatial plaquettes leaves representations on cut edges and a changed gauge constraint at their endpoints." (F/doubling130.md:90)
- **Done later?** No. Only lower bounds for the count were proved (BL132i, uniform for beta >= 1).
- **Photons?** Carries the gap. A free massless gas has a heat density of order n^-3, so it has too many states (F/doubling130.md:94).
- **Reason for leaving.** Sound. It is an exact reformulation of the decay rate. No method for the upper bound is named.

## 3. Sub-lines with an untried, specific next step that would carry the gap

**There is none.**

I compared the last named step of every entry with your two conditions: (1) specific, untried, and with a way to do it; (2) an estimate at large physical distance that is true for SU(2) and false for photons. No step meets both. One step comes close in form: entry 54, an explicit inequality that nobody tested. I expect it to be false for SU(2) at large beta (point a below). The other steps fall into two groups.

- **False for photons, but only a bound to be proved, with no way named:** entries 1, 2 (the dip), 3, 4, 5, 11, 13, 14 (wide version), 18, 20, 21, 23, 24, 27, 28, 32 (first step), 34, 37, 38, 39, 40, 41 (first step), 42, 43 (bound on A), 36 (corrected power), 49, 55 (earlier periods), 58, 59, 60.
- **A concrete test or a method exists, but the statement is also true for photons, or it speaks only about short distances:** entries 6, 7, 25, 31, 29, 35, 41 (second step), 43 (bound on G), 44, 45, 46, 47, 51, 56, 57 (fixed noise).

The other entries were refuted, replaced, or have no next step.

As a cross-check I listed every passage in F/*.md that starts with "Next" (about 350 passages, `work/sweepH/nextpass.py`) and read the beginning of each. Apart from entry 54, I found none that comes with a method for an estimate that is false for photons.

### The ones that come closest, and why each falls short

**a. One inequality on a finite box (entry 54, OL97c).** This is the only last step in the thread that is an explicit inequality with a stated first move. Nobody tried it. It is false for photons. So it needs a closer look. I expect that it is false for SU(2) at large beta as well. Then it cannot supply the estimate.

- What it asks. If the inequality holds for all boundary values, then for every local source F the response L^(-1)F of the local Langevin dynamics has a gradient that decays like e^(-h j) in the time direction, on all large tori ((5), F/outside97c.md:60-64). That is more than decay of the correlations.
- Why I expect it to fail at h = g a. The topological charge is almost conserved by this dynamics. It can spread. It disappears only when an instanton shrinks to the lattice size. The usual semiclassical count gives about a^(22/3) such events per site and unit of dynamics time, that is a^(10/3) per physical volume, up to powers of beta. The inequality needs a rate of at least about beta h^2, that is a^2. Since 10/3 > 2, it fails for every g > 0 once beta is large. The largest h it can reach is about a^(5/3).
- In detail: put A = gradient of the slowest mode of L into (4) (F/outside97c.md:48-52). The part without the time tilt is the rate of that mode. The tilt subtracts about beta h^2. The weaker form with the constraints (11) does not take this field, but it still implies (5), and (5) fails for the same reason.
- The thread did not see this. Its control is a Gaussian chain (F/outside97c.md:179), which has no such charge.
- Check on a model that can be computed: a ring of planar rotors with a nearly conserved winding number (`work/sweepH/rotor.py`). At beta = 10 the true decay rate is 0.053, but the inequality can hold only for h below about 0.0006. At beta = 4 there is no conflict yet.
- Status: an argument, not a proof. I took the semiclassical count from memory. The record has the same expectation for single-link updates, marked as a guess (record/library/gap-purity-strategy-mine-fable.md:130).
- The same objection applies to every plan that asks for a spectral gap or exponential decay of a local (single-link) dynamics at rate a^2 on tori. It does not apply directly to the sibling CP57 (3), which only uses time sums of row readings. These are even under time reflection, and the charge is odd. But for CP57 no way to build the field it needs is named: "No implication here produces that estimate." (F/critic57.md:90)

**b. First heat crossings b_j (entry 41).** This is the cleanest formulation in the thread.

- What is proved there: let b_j be the first coupling at which the heat U_j on the cube (2j)^3 reaches a small constant d. At every coupling up to b_j all cubes of side at least 2j contract at rate q/j, q fixed (F/frontier142.md:7-32, (1)-(2)). So if lengths are measured in units of j at the coupling b_j, the gap is there, uniformly.
- First missing part: b_j has to go to infinity. F/frontier142.md:57 shows that [0, b_infinity) is exactly the first interval of couplings with a positive rate. So this part says: a gap at every fixed coupling. It needs no uniformity in the coupling. It is false for compact U(1). No method is named. The file offers the comparison beta_m^per <= b_(Km) with K>4 (F/frontier142.md:76), also without a method.
- Second missing part: one local reading must survive at b_j (F/frontier142.md:77). This step is specific, and nobody tried it after round 142. But it is a lower bound on a correlation. It excludes nothing that photons do, so it is about nontriviality and not about the gap.
- My remark (checked by hand): on the torus of side 2j itself, the second part follows from a bound U_(j/2) <= K at b_j. The sum of the squares of the weights x_k is d and the sum of the x_k is at most K, so the largest x_k is at least d/K, and the lowest level has energy at most (2/j) log(K/d). This is your input (b) at one fixed shape. It is open.
- Verdict: useful as a formulation. Not a step towards the estimate.

**c. Doubling with the right power (entry 36).** The test is a(2n) <= K n^p a(n)^2 for late n. Round 129i named it with 0 < p < 3 (F/sources129i.md:28). Round 132i narrowed it to p < 1/11. Then it was found false for p < 3/2 and retired (F/entropy133.md:112, F/dispersion138i.md:3-16).

- The right range is 3/2 <= p < 3. A gapped theory with an ordinary particle has a(2n)/a(n)^2 of order n^(3/2). Photons have n^3. I found no attempt with such a p at large beta, in the thread or by search in `record/`.
- It falls short for two reasons. No way to prove it is named; it is the gap at fixed coupling in other words. And to start the iteration one needs a late period n with 2^p K n^p a_beta(n) < 1. The best proved power is 0.2151 (F/heat170i.md:7-24), so for p >= 3/2 no such period is known.
- My remark: write x(n) = n^3 a(n). If your input (b) held (x bounded), then any small gain would give the gap: x(2n) <= K (n/L)^(-g) x(n)^2 for all n >= L, with some g > 0 and one physical length L. Photons have g = 0 exactly. One massive particle has g = 3/2. This says how little is missing in this form. It does not say how to get it.

**d. Two raw ratios on one November run (entry 43).** Two ratios of ordinary partition functions, A and G, have to be bounded (F/sources145.md:9-24).

- The bound log A <= D log L carries the gap: in the photon-like window "$\log A\sim(\pi^2/15)(s/B)^3$" (G:84).
- Two attacks on A were stopped. Their reopening conditions name the obstacle, not a method (L/prior/round152i.md:9, L/prior/round153i.md:10).
- The constants cannot be fixed before the run is chosen: "some single issued run defeats the two bounds in 145 (2) together" (G:86).

**e. Redrawing one time slab (entry 20).** The inequality compares two numbers on one law at one coupling. A massive gas passes, the massless gas fails by a fixed margin (F/angular53.md:134-158). But "The lower in (6) is **not proved for Wilson**." (F/angular53.md:84) PS53 shows that positivity of the transfer alone cannot give it (F/powers53.md:9). No property of the Wilson action that would give it is named.

**f. One band of momentum (entry 21, MW54 (5)).** This is the smallest region named anywhere: one momentum component between 1/(4l) and (log 2)/l, at one physical length l (F/modulated54.md:5, 61-66). The bound asked for says that no state with that momentum has an energy near the light cone. "In particular (5) remains an unproved Wilson estimate." (F/modulated54.md:84) The thread does sketch a way in: a strict saving is proved for readings supported in one strip, so it would be enough to localize a nearly extremal sequence in one strip (F/slice54.md:78, F/axcrit55.md:90). But that localization is the gap again: "Such localization is unproved. Unrestricted spatial wave packets are an explicit danger." (F/slice54.md:78) For photons the nearly extremal states are such spread-out packets. And in a gapless control model the saving on a strip is lost after waiting (G:236).

**g. Centre twist after integrating the interior (entry 14).** The obstruction covers only changes of variables that leave whole planes unread. The wide version was not tested: "It does not bound the overlap **after marginalizing to endpoints**." (F/outside44.md:20) But no method is named for it, and the best proved cost, C n^2 log(2 beta) for n >= sqrt(beta) (F/vortex44.md:7-18), grows with the box. A useful cost would have to go to zero.

**h. Contraction over one physical block with the pins averaged (entry 49).** Still being worked on in the last rounds. All versions tested so far are at short length, and there the loss per block goes to zero, as for photons: "This rules out a uniform positive fractional loss per such shift." (F/sources178i.md:16)

**i. Two separated cubes with both subtractions (entry 29).** Specific, and partly carried out (DC115, SC116). It cannot give the rate: "RM111i shows that the late remainder has the same exponential rate as the full pressure" (P:344).

**j. Zeros with signs (entry 13).** The target is an exponentially small difference of the zeros at periods n and 2n (F/outside132.md:63-66). That is the gap again. Exact cancellation is ruled out in the record on another path (record/library/gap-newmath-astra62-max3-check-fable.md:159).

**k. Shear test (entry 2).** The step from one low reading to the gap was finished outside the thread (rows 2456, 2474). The low reading is missing, and no way to get it is named.

### One photon-true estimate that several of these share

A bound on log Tr R^t on a cube of side 4t, uniform in t at fixed physical units, is wanted in three places: your input (b) at one shape, the first half of your input (d) (see section 5), and the survival of a low level at b_j (point b). It does not carry the gap. The thread did not prove it: its best power leaves a growth of t^2.785.

## 4. The 13 open obligations

All 13 contain one core clause that carries the gap. Several also contain clauses that do not (matching, totality of the fields, a simple vacuum). **For no core clause is a way to prove it named.** Lines are in `parts/gap.md`.

| Obligation | Line | What exactly has to be shown | Carries the gap? | A way named? |
|---|---|---|---|---|
| endpoint-rate | P:1508 | j(0) <= exp(-(g-o(1))B) on growing sides and periods at fixed coupling, with m g bounded below; plus a surviving field and totality | yes | no |
| pressure-complement | P:1516 | the signed sum outside the boxes of BX64 is exponentially small in the period, with one volume factor | yes (it has the full rate, P:344) | no; SG65 excludes taking absolute values |
| matched-edge | P:1527 | the exponential bound of FR62 (7) on a nontrivial matched calibration; audit of MA54; identification of the fields | first clause yes; the other two are photon-true | first clause no. For the audit there is material: VE64 (R2:34) and LG1 of the record (OP:331-356) |
| noisy-period | P:1534 | the change of the noisy reading with the period (CI62 (3)) decays at the physical rate | yes | no; a comparison of histories with the same first two pins is suggested |
| compact-test | P:1540 | the pressure premise of MA62 (6) for an unbounded list of physical widths, or simplicity directly; control of the signed pressure outside OA62 (8) | pressure part yes; simplicity is photon-true and was supplied by MA63 | no for the pressure part |
| force-rate | P:1546 | for one fixed a>0, limsup over s of J_(s,B) <= exp(-(g-o(1))B), with m g bounded below on a nontrivial matching | yes | no |
| joint-heat | P:1552 | PE62 (2) with its end costs for the short and long periods of TT62 on one sequence of cubes; vanishing returns in both orders | yes | no |
| subcubic-heat | P:1558 | log heat <= S^d with d<3 at time C log S, with m(3-d)/C bounded below; or the time information of CR62 (1) | yes | no; the proved powers (at most 0.2151) do not reach it |
| surface-loss | P:1564 | PE61 (5) below its ceiling with vanishing end cost, or MA61 (3) at one width | yes | no |
| grid-loss | P:1570 | TT60 score at most 1/199, or PE60 (5), at growing coupling; a crossing; a loss for all waits | yes | no; a first test is named (MA60 (5a), one collar) |
| last-crossing | P:1576 | the three information prices of AR60, or (2) at the last crossing; and that such a crossing exists | the prices yes; the existence of a crossing no | no |
| rare-return | P:1582 | rare records do not return after one fixed wait at the growing last crossing; full heat bound at physical time | yes at a physical scale | only at short scales (rounds 111i-165i) |
| thermal-tails | P:1588 | the two tails of CR59 (4) at bounded physical time, or another heat bound; MA59 (3) at a fixed number of retries | yes | no |

**More open items outside these 13.** The companion files have open items of their own. `parts/gap--slow-sectors.md` has 17 (S:772-831). Eleven small part files in the same folder have 28 more. Most repeat joint-heat, force-rate or matched-edge. Those in S are the last steps of the entries 11, 28, 29, 32, 54, 55, 56 and 57. Only one of them, local-Hessian (S:781), offers a concrete test for a clause that carries the gap. That is entry 54. `history/gap-through-ar60.md` has 76 open items. It is frozen at round 60, and I did not compare each of them with the later files.

## 5. Results without hypotheses

"Without hypotheses" here means: the statement in the file has none, or only the thread's own earlier arguments. All are for the isotropic Wilson measure, SU(2), four dimensions. None was checked formally, and I did not check the proofs line by line. **Every one of them is also true for photons**, or says nothing about them.

| Result | Where | What it says |
|---|---|---|
| Noise identity, FR62 (1)-(3) | F/force62.md:30-67 | The doubling defect is D_B = N times the integral of d(t) over the noise time, and d(t) <= 3/(t+1/(12 beta)). All beta > 0. |
| Local returns, MA63 (1)-(2), (7) | F/match63.md:11-20, 72-76 | Every centred local reading has return at most C b^2 (1+n/w)^-2. Simple vacuum. For the selected ergodic law. Repeats a result of the record (OP:331-356). |
| Boosted loss, AW54 (1)-(2) | F/angular54.md:14-33 | I - R^L is at least 0.458... times a boosted difference. Massless fields attain the constant. |
| Heat power, SH170i (1)-(2) | F/heat170i.md:7-24 | a_beta(n) <= C log(1+beta) n^-p, p = 0.21512987... "A massless law proportional to $n^{-3}$ passes this bound." (F/heat170i.md:24) |
| Uniform zero residual, UC129i (1) | F/uniform129i.md:5-10 | sup over beta of a_beta(n) goes to zero (very slowly) in n. |
| Plaquette moments, TM138 (1) | F/tails138.md:3-8 | E exp(u beta sum over F of h_p) <= (1-2u)^-size(F), u < 1/2, any set F, any coupling, any torus with sides at least 3. |
| Rectangle tails, EX176i (1)-(2) | F/extreme176i.md:5-18 | Two-sided joint tail bounds for many disjoint Wilson rectangles. |
| Information per link, TR177i (1)-(2) | F/transport177i.md:7-27 | Information between a row and a row k steps on, given the pins, is at most C log(ek)/k per link. Clean force at most C sqrt(log(ed)/d). Uniform in beta and side. |
| Cube against the far exterior, RC118 (1) | F/rare118.md:7-15 | Log likelihood ratio at most C m^(16/5) log^(6/5)(2m), beta >= 2. |
| Two local records, MX46 (1)-(2) | F/mixcritic46.md:7-21 | Information between two local records at separation u is at most 35 log Z_j(s), 1 <= j <= s/2, 2u >= j. Any coupling. |
| Slow states are seen on walls, VS178i (1) | F/visible178i.md:7-20 | All states of energy below kappa are in the span of readings on any fixed grid of planes. |
| Short-scale pressure, SQ160i (1)-(2), IP103i | F/pressure160i.md:7-18; F/sources103i.md:19-26 | Exact weak-coupling pressure; B^3 a_beta(B) tends to pi^2/15 for B up to about beta^(3/22). |

**Results that use the block integrals of the November source.** "Verification is by source inspection only at this checkpoint." (F/blocking143i.md:53) So these are conditional.

| Result | Where | What it says |
|---|---|---|
| RB143i | F/blocking143i.md:5-21 | Block steps push the Wilson law to scale r while (kappa+eta) log r <= beta, kappa = 11/(3 pi^2). |
| MS143i (3) | F/signal143i.md:36-46 | Lowest positive energy at most C exp(-beta/(kappa+eta)). "The inequality is in the direction **opposite** to a gap proof." (F/signal143i.md:46) |
| LY148i (1) | F/layer148i.md:9-22 | At least c (s/r)^3 neutral levels in [alpha/r, epsilon/r]. A lower bound for the heat. |
| WP144 (1) | F/wp144.md:7-18 | liminf v^3 a(v) >= 0.0000558 when beta/log v stays above kappa. |
| RT172i (3) | F/returns172i.md:28-37 | Force and information costs are at least exp(-C(beta r^12 + n/r)). |

### Do any of them supply your inputs?

| Input | Supplied? | Reason |
|---|---|---|
| (a) y(t), or the spin-two spectral bound | **No** | MA63 (2) gives the power 2 for a local reading. The bound c(t) <= C t^-10 is needed. I found no estimate for the momentum density or the stress tensor after round 1; a word search in F/ finds only action9.md, bands53.md, detect.md, local9.md, outside.md, profiles16.md. |
| (b) thermal pressure t^4 p_1(t) bounded | **No** | The best bound is n^3 a_beta(n) <= C log(1+beta) n^2.785. That is weaker than the t^2 of the record. Boundedness is proved only at short distance (n up to a small power of beta). |
| (c) complementary plaquettes, one Migdal-Kadanoff step | **No** | A word search for Migdal, Kadanoff, Griffiths, Ginibre in F/*.md finds nothing on the subject. TM138 is not centred at the mean and gives no sign. AT114i gives only a Gaussian limit of averaged actions at n <= beta^(1/4-eps) (F/sources114i.md:28). |
| (d) merging neighbouring cubes | **No for the merger; a reduction for the starting cube** | See below. |
| (e) slow part of the conditional force | **No** | TR177i and OS176i (F/sources176i.md:24) bound the change of the force by powers or powers of logarithms, on average. Nothing is said about slow modes at a physical scale. GW178i shows that a shift of walls can lose a vanishing fraction (F/sources178i.md:16). |
| (f) a bound at physical distance from the running coupling | **No** | The running coupling enters only through RB143i. It stops at r = exp(beta/(kappa+eta)), a power short of the physical scale. It is conditional. It gives lower bounds for the heat and upper bounds for the lowest energy, the wrong direction. "The proof does not assert convergence for the tuned November family at its own physical scale." (F/blocking143i.md:21) |

**On (d).** The cube merger (4a) needs two things: I_(s0) <= K at the cube of side s0 = t, and a bound on the increment when eight cubes merge (record/library/prior/openai-dec-methods-astra63.md:238-244). MX46 (2) speaks to the first. With s about 4t it bounds the information between two records at distance t by 35 log Z_2t(4t). So the first half of (4a) reduces to a bounded heat at one fixed shape. Two cautions. MX46 is written for infinite time, while (4a) lives on a time circle of length t with infinite space (record/library/plan-A-astra63.md:770-780). Packing cubes only in the three space directions seems to give the same kind of bound there; I checked this only in outline. And the bounded heat is itself open, and photon-true. The merger increment is not touched by anything in the thread. RC118 gives only t^3.2 up to logarithms for the first half.

## 6. Errors corrected later

**How the thread corrects itself.** Most corrections overwrite the file in place. The old wording then survives only in the git history. Examples from the log: LOG:121 (a Jacobian counted twice), LOG:215 (a bulk factor in TM168i; P:1659, P:852 and P:856 name the corrected version), LOG:226, 670, 675, 915, 1032, 1201, 1209, 1515, 1603, 1728, 1805. I did not find an older file that still uses the uncorrected number in these cases, but I did not check every one.

**Files that carry their correction:** lift25-phase.md:112 (LP25), T/parts/one-box.md:91, external52.md:108 (EX52 section 5; also R2:108), sources57.md:9 (EN57 sampling statement; also R2:52), P:372 (MC106), critic106.md:68 (all below F/ unless stated).

**Statements that still stand without a warning in the earlier file:**

1. **The small-power doubling test.** F/sources132i.md:34 and P:302 still propose a(2n) <= K n^p a(n)^2 with p < 1/11 as the next decisive test. It is false at small coupling for every p < 3/2 (F/sources138i.md:12, G:88, P:208). Nobody should start from those two lines.
2. **The purity target.** F/sources142.md:7, F/purity142.md:114 and P:186 still name the lower bound .50175 at the gated crossing as the main target. It was retired two rounds later: "Retire the proposed .50175 lower at the gated crossing on the current inputs." (F/sources144.md:7) Also "On RB143i and GL143i retire the gated .50175 lower." (P:1767)
3. **The Ising control in F/frontier142.md:81-83.** It is meant to show that saturation of the heat does not imply a surviving signal. My check: this spin model does not have the diagonal (swap) reflection positivity that the Wilson action has. So it is weaker evidence than the text suggests. No decision rests on it.
4. **Failed replay.** At round 176i the historical replay showed 861 inventory differences and eight numerical differences (COARSE28-DISCRETE, COARSE28, ALPOGE28, KINETIC27, ALPOGE26-SPECTRUM, ALPOGE26-POLY, HEAT26, ALPOGE26). "Cause unresolved." (F/sources176i.md:42) These are old numerical files. I found no estimate that depends on them.

**The two outside checks.**

- OP (rounds up to 63). Its main verdict still holds after the later rounds: "No claim reaches the physical scale" (OP:320). The later use of the running coupling does not change this, because it stops a power short of the physical scale. Its open point, the audit of MA54, was partly answered later by VE64 (R2:34).
- FA (TR42). I found no later correction that touches its verdicts. Its statement that the MC35 crossing is off the asymptotic-freedom line agrees with what the thread itself said later (G:552, 554) and with the later bound for the other crossing (F/gate140c.md:30-32).
- I found no error in the thread, corrected later, that either check still repeats.

**Does a decision to leave a route rest on an error?**

- I found none that rests on an error that was identified later.
- The nearest case is entry 36. Round 132i narrowed the test to a power that is too small. The thread found this itself and retired the narrow test. The wider range named in round 129i was then not taken up again. No text says that it was refuted.
- Two decisions rest on something **unverified**. The retirement of the purity target (entry 40) and the negative result for the pressure bound at the same crossing (entry 42) use RB143i and GL143i. The thread says so itself: "Reopen the claim if the interval producer, the prolonged stage or the normalized Gaussian comparison fails." (F/sources144.md:7) There is independent support for the weaker statement that this crossing lies at short distance: NG140 (4) gives liminf beta_m/log m > 1.797, far above kappa = 0.372, without that input (F/gate140c.md:3, 30-32).
- One group of rounds (30-39) worked with the MC35 calibration as if it were physical (G:562). It was recognised later as a short-distance calibration (G:552, 554). The estimates of those rounds are not wrong, but they say nothing at the physical scale.

## What I did not read

- `parts/gap.md`: the 648 entries marked argued (lines 681-1494) and most of 1695 to the end.
- `parts/gap--slow-sectors.md`: lines 1-835 only the first 400 to 760 characters of each paragraph, the full paragraph only where I quote it; lines 835-1070 (requests to checkers) only first sentences.
- The smaller parts gap--orientation, gap--pinned-cuts, gap--defect-strips; `prior/round94.md` to `round96.md` in full; `history/gap-through-ar60.md` except its open items and lines 940-1000.
- `T/README.md` except lines 955-1000 (I read the shortened copy completely). `LOG.txt` only by key words.
- Most hand-off notes. I read those of rounds 53, 54, 103i, 111i, 114i, 117i, 142, 144, 172i, 176i, 178i, and parts of 122i, 125i, 129i, 132i, 138i, 145.
- Most of the roughly 1,900 text files with arguments (F/*.md; the folder has about 3,900 files with scripts and outputs). I opened about 60 of them, where a decision or an answer above depends on them. Of the others I read only the beginning of the passages that start with "Next".
- No proof was checked line by line. The Lean source behind RB143i was not opened. I ran one small calculation (`work/sweepH/rotor.py`, section 3, point a). The other scripts in `work/sweepH/` only search text and compare quotations.
- `record/` was searched by key words for the named next steps, not read.
