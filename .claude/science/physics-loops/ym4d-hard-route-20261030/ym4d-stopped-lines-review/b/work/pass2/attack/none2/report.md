# Report none2: stopped lines in rows 2181 to 2440 (`record/FINISH.md` lines 2270 to 2548)

Written as I go. F:nnnn = line nnnn of `record/FINISH.md`. LIB/ = `record/library/`.

## 0. What I read (step 1)

- All of F:2270 to F:2548 (every row 2181 to 2440, plus the misplaced rows and lead notes that sit in that range: rows 2195, 2196, 2193, 2131, 1846, 1847, 1831, 1776, 1643, and stray RESULT lines).
- LIB/gap-obstruction-inventory.md (all 170 lines). LIB/test-registry.md: first 27,500 characters and the last 1,200; the long middle list of INDEX / UNSURE candidate row names was not read line by line.

## 1. First sorting of my half (before opening any note)

Lines by family, with the reason the LOG gives for the stop:

| Family | Rows | Log reason for the stop |
|---|---|---|
| strong endpoint above beta 0.816 | 2181-2188 | owner retarget (F:2277) |
| weak endpoint, explicit constants | 2189-2193, 2389, 2391, 2404, 2406 | no explicit coupling reached |
| landing pad for effective actions | 2194, 2195, 2197 | entry = whole crossover |
| wall stiffness (2D sigma-model template) | 2198, 2200, 2204, 2212, 2215, 2218, 2219, 2225, 2226, 2228, 2235, 2240, 2241, 2246, 2248, 2253-2255, 2268, 2269, 2275, 2278, 2294, 2298, 2303, 2308, 2310-2312, 2314, 2317, 2318 | rule 13 (c) "line ends" (2269); "no attack on (9) until the committee answers whether there is an exit" (2317) |
| two-volume pressure, seams, cuts | 2199, 2211, 2217, 2233, 2234, 2249, 2272, 2285, 2288, 2324, 2326-2329, 2331-2333, 2335 | "restated covariance" |
| neutral purity / crossing | 2203, 2238, 2247, 2252, 2261, 2263, 2265, 2271, 2282, 2284, 2287, 2295 | equivalent, or open estimate |
| flux ordering / twists | 2239, 2257, 2264, 2277, 2292, 2301, 2315, 2321, 2336, 2417, 2420 | no SU(2) correlation inequality; equivalent to the seed |
| junction / cell counting | 2205, 2209, 2229 | counting loses at beta = 2 |
| stress tensor, moments | 2201, 2221, 2232, 2251, 2322 | repair declined by a Neon answer (2337 Q2) |
| October family anchor | 2227, 2242, 2250, 2313, 2320, 2323, 2324 | repair declined by a Neon answer (2337 Q2) |
| frame / shell product references | 2244, 2256, 2266, 2270, 2273, 2276, 2290, 2293 | obstruction at order g^0 for product references |
| spatial trace, momentum and graph charges | 2309, 2319, 2330, 2334, 2336, 2437 | low zero-momentum levels = the seed |
| sparse Haar marks / flat flow / cut hulls | 2338, 2343, 2346, 2347, 2349, 2351 | paused under rows 2337 and 2340 |
| kernel campaign, crossover node B | 2344, 2348, 2350, 2352 | "no untried mechanism" |
| redo list | 2375, 2376, 2386, 2387, 2389-2397, 2404-2416 | fixed bare coupling, or weak side only |
| polar block sign | 2389, 2404, 2423, 2425, 2427, 2428 | second induced law open |
| one-fold, Pfaffian seed | 2431-2434 | equivalent up to one doubling |
| slab slice at b = s = 17/20 | 2435, 2438, 2439 | continues after 2440 |


## 1b. Later rows, read before choosing candidates (what was tried after my half)

Read in full: F:2549 to F:2698 (rows 2441 to 2590). Short map of what was tried after row 2440, so that a
"next step" is not a repeat:

- outside sources and equivalent forms: 2443-2445, 2466, 2475
- fresh attacks and transfer runs: 2453, 2456, 2463, 2467; two-slab 2459, 2465; cube 2470; link covariance 2474; TR42 2479
- crux runs: 2481-2484 (twist spreading), 2485/2486/2495/2496 (0.8165; electric sector to 19/20)
- plans, each with its runs and checks: 2498 (A,B,F,S), 2514 (R,T,S+), 2524 (I,D,E,U), 2533 (J,H,M), 2545 (V,K,S),
  2553 (A,B), 2558 (I,J), 2564 (S), 2569 (E,P), 2579 (L,U), 2583 (R,X,H); 2572 angle bound; 2570 free runs
- rule change: F:2696 (row 2588): "a line continues while a specific new step can be named ... only a K1 kill closes a line"

## 1c. The one never-sent brief that belongs to my half

`record/ym4d-exercise-1208/committee-snapshot/codex-K/brief-neutral-seed.txt` (15 lines; read in full): direct attack on
the neutral one-cube seed N(r) by a binned projection, two losses `1-Tr M` and `Tr M-lambda_max(M)`. It was never sent.
Reasons: LIB/cmteq-owner-decisions-neon.md:14 ("Its two-loss split ... hits the same observation-orthogonal low-energy
complement left open in rows 2309 and 2330/2334 ... at a harder aspect ratio") and :16 ("Risk: leaving the one direct
binned-projection attack on $N(r)$ untested on OpenAI"). The stop itself is a queue decision, not a proof. Judged below.


## 2. My list of the most promising stopped lines (step 2): exact stop reason and best next step

T2456 = `record/ym4d-method-transfer-astra63/transfer.md`, T1214 = `record/ym4d-method-transfer-1214-astra63/transfer.md`,
B2453 = `record/ym4d-fresh-attack-astra63/build.md`. "Reason: bad" means bad in form (rule, budget, pause, decision), not that the line is good.

**C1. Local stress at large separation, inverse moments (rows 2216, 2322).**
Stop: F:2426 (row 2337 Q2), LIB/cmteq-owner-decisions-neon.md:22 "Run neither repair round; decline both eligible repairs and close/park both lines for current models.";
:26 "non-conformal IR dynamics with no gap consumer". Note: LIB/cmten-infrared-stress.md:322 "Even finiteness of every inverse moment of a single vector permits spectral support down to zero";
first unproved step :385 "a bound independent of $J$ on the signed odd retained-link covariance sum in (21)". Reason: outdated. The consumer exists since row 2463 and row 2456
(T1214:301 Theorem 2, T1214:1003 Theorem 8, T1214:1081-1141; T2456 (792), liminf k^8 w_k = 0).
Best next step: bound (21) of row 2322 at isolated separations only.

**C2. Low-energy weight of one word, (W) (row 2237).** Stop: LIB/cmteg-localweight-fable.md:21 "The first unproved step is (W)", :393, :429. Best next step: (W) itself.

**C3. Homogeneous stiffness decrement plus an exit (rows 2212, 2241, 2254, 2298, 2312, 2317).** Stop: F:2403 "no attack on (9) briefed until the committee answers whether there is an exit"
(a wait, no obstruction). LIB/cmteh-checkmixture-astra62.md:5 "The homogeneous-only exit remains open."; LIB/cmteg-exit-opus.md:117 "(M) is NOT proved", :201-211 (FU).
Best next steps: (9) of LIB/cmtel-wallrunning.md:258; or an exit from the homogeneous wall alone, now with the finite-rank consumer (T2456:81-91), which tolerates two or any fixed number of vacua.

**C4. Sharing estimate (S)/(M)/(W_2) (rows 2235, 2248, 2253, 2255, 2269, 2278).** Stop: F:2355 "no proved lemma at a named order-one coupling means this stiffness-step line ends";
LIB/cmtei-windowcov-opus.md:388 "so under rule 13 (c) the line ends". Reason: bad (the retired rule 13 (c), F:2696). LIB/cmteg-shortstep-fable.md:191 "It is not a proof that no class exists".
Best next step: (S) with constants uniform in the height as beta grows (window eps_0 <= H <= h_1), or a cell class pinned on all faces (:211 "a class not constructed here").

**C5. Periodic flux bridge (FU-B) (rows 2257, 2264, 2277, 2292).** Stop: no SU(2) correlation inequality, LIB/cmteh-fluxbridge-opus.md:195, :269-279; LIB/cmtei-periodicflux-astra62.md:268;
LIB/cmtej-flux-average.md:252. Best next step: the averaged inequality R_i >= S_i.

**C6. Twist restoration cost (rows 2417, 2420).** Stop: LIB/cmtev-crux-gpt-6.2-astra-check.md:171 "(12) is equivalent to `SeedSA`." Best next step: none weaker named.

**C7. Zero-momentum levels on a fixed cube (rows 2309, 2319).** Stop: LIB/cmtel-cylinder-splitting.md:229; LIB/cmtem-spatial-trace.md:312 "A massless free field passes every fixed-aspect statement here". Best next step: the within-grid variance (4) of row 2309.

**C8. Low-energy complement / graph charges (rows 2330, 2334, 2336).** Stop: LIB/cmtep-check-crux-carbon.md:228; LIB/cmteq-low-energy-complement.md:14 "It is open only at sides beyond the confinement crossover."

**C9. Sign crossing of the inversion-odd word (rows 2261, 2295).** Stop: LIB/cmtei-boxgap-astra62.md:200; LIB/cmtej-odd-susceptibility.md:36, :205, :255. Best next step: the small-ball condition (S1).

**C10. Coarse/fine resolution of the neutral trace, and the never-sent brief on N(r) (rows 2271, 2282, 2284, 2287).** Stop: LIB/cmtei-neutralslice-opus.md:530; LIB/cmtej-neutral-resolution.md:228;
LIB/cmteq-owner-decisions-neon.md:14 "Do not run `codex-K/brief-neutral-seed.txt`." Reason: a queue decision. Best next step: the brief itself.

**C11. Neutral volume doubling (row 2291).** Stop: LIB/cmtej-neutral-volume.md:220 (proved only for 0 < beta <= 1/(96 D^4)).

**C12. Aligned twists, fusion, Jensen bound (rows 2301, 2315, 2321).** Stop: LIB/cmtel-integer-aspects.md:301 "plausible Wilson route is a Jensen (variational) lower bound", :305 "It is GUESSED and not attempted." Reason: never tried.

**C13. Complete cuts, collar, pinned clusters, return tail (rows 2325-2329, 2331-2333, 2335).** Stop: F:2418 "the complete-cut line closes (a failed repair, 13 (g)); the collar line closes (its second round and repair)";
LIB/cmteo-complete-cuts.md:330 "By the kill rule (R6), the complete-cut line ends here."; LIB/cmtep-boundary-influence.md:307-309. Reason: bad in form. Best next step: (BI-chi), LIB/cmtep-boundary-influence.md:305, "chi^2( law of collar-i boundary slices in B_(j+1)  ||  the same in two tori B_j ) <= 1/1000".

**C14. October pressure anchor (rows 2313, 2320, 2323, 2324).** Stop: LIB/cmteq-owner-decisions-neon.md:25; LIB/cmtel-october-anchor.md:311 "So the transfer is sound **given (TC)**, and only given (TC).", :357 "(TC) open". Best next step: (TC).

**C15. Sparse Haar marks, cut hulls (rows 2338, 2343, 2346, 2347, 2349, 2351).** Stop: F:2442 "The sparse-grid proof line is paused under rows 2337 and 2340."; LIB/cmteu-check-cut-hulls.md:160 "(ARGUED, rerun not done)". Reason: a pause. Best next step: the table rerun with Q_F, then (14).

**C16. Coupling descent, nodes W and B (rows 2350, 2352).** Stop: LIB/cmteu-campaign.md:533 "Untried mechanism: NO, in my judgement."; F:2443 "NOT CERTIFIED". Best next step: node B.

**C17. Shell transport to product references (rows 2244, 2256, 2266, 2270, 2273, 2276, 2290, 2293).** Stop: LIB/cmtei-formLnoise-astra62.md:208; LIB/cmtej-compact-block.md:260.

**C18. Winding sheets, signed seams, replica corner (rows 2217, 2234, 2236, 2243, 2249, 2272, 2288).** Stop: LIB/cmteh-wilsonentrance-astra62.md:230; LIB/cmtei-signedseams-astra62.md:315; LIB/cmtej-replica-response.md:18.

**C19. Cell counting with signed junctions (rows 2205, 2209, 2229).** Stop: LIB/cmteg-checkjunction-astra62.md:224; F:2291 "4D U(1) does as well or better".

**C20. (S0) repair and the second polar block (rows 2192; 2389, 2404, 2423, 2425, 2427, 2428).** Stop: F:2524 "row 2192's repair is held"; LIB/cmtew-block-sign.md:7131. Reason for 2192: a hold.

Looked at and dropped at once: Theorem GEN (row 2259, F:2345 "it is a filter for the M1 coexistence mode and not a route"); the 2D spin template (rows 2200, 2204, 2215, 2219, 2240: two-dimensional results only);
literature notes 2222, 2250, 2263 (no tool found); exercise rows 2353-2357 (`record/ym4d-exercise-1208/REPORT.md` section 4: no certified new mechanism).


## 3. Attempts to kill each candidate (step 3)

Tests used: U(1) = is the statement also true for weakly coupled compact U(1) in 4D (no gap)? UV = does it live at a fixed number of lattice steps, or at sides beta^c, e^{sqrt(beta)}, which are
small against the confinement scale exp((3 pi^2/11) beta)? DONE = was the step taken later? SAME = is it the gap, the seed or one of its halves again? NEED = is it needed?

**C1 (local stress).** U(1): fails it (free Maxwell stress correlator is exactly of order t^-8), so the step is selective. UV: no. DONE: yes, the line was in fact taken up again, under another name.
F:2679 (row 2571): "Rows 2216 and 2322 sought a stronger local stress estimate and were parked by row 2337 Q2 for the models of that date." E (rows 2569, 2571, 2574, 2575) asks for a late dip of the
same correlator, P (rows 2576, 2578) weakens the wanted dip to any power (F:2684, (8.8)); both stay open: F:2682 "An arbitrarily faint fixed radiation passes every bound."
SAME: F:2686 "on the published run (8.8), E together with P, and a gap are equivalent". I could not name a step for (21) of row 2322 that is not E again. The dates in F:2426 are outdated; the line is not lost.

**C2 (W).** U(1): fails it for the scalar word (gapless spectrum down to zero), so selective; the note says its tools hold for U(1) word for word (LIB/cmteg-localweight-fable.md:419 "They hold verbatim for compact U(1) in four dimensions", marked GUESSED there). SAME: Theorem 1 of the note
(:429) shows that the test is "equivalent to the continuum gap of that vector". No step below it is named; I found none.

**C3 (homogeneous stiffness).** DONE in part: the two-sided comparison of the Wilson wall at fixed heights is now proved by hand uniformly up to widths e^{C beta} (B2453:6222, :6301), and a running gain
2/3 g log(H/d) for heights up to a power of beta (B2453:6874-6886). B2453:6905 "It gives no rule yet for restarting the comparison at a reduced coupling"; T2456:5864 "An individual bare step on an increasingly wide slab
does not prove that goal." UV: (9) of row 2317 lives at sides e^{sqrt(beta)}: total gain O(sqrt(beta)) against an initial stiffness of order beta; it stops at weak coupling. The exit is the real problem: LIB/cmteg-exit-opus.md:209-211,
"A variance bound on one-plaquette readings does not bound the neutral thermal sum", i.e. SAME (neutral half).
New idea that I tried: the finite-rank consumer (T2456:81-91) admits two vacua, so the coexistence twin of Theorem K (rank two) no longer excludes a stiffness-only exit. ARGUED, mine: this does not help. In the same class of
one-plaquette mixtures a first-order line ends in a critical endpoint with a massless center-neutral scalar (compare LIB/cmteg-litcrossover-luna.md, the endpoint of the fundamental-adjoint plane). By Lemma MIX of row 2241 its wall
stiffness is an average of Wilson-profile stiffnesses, hence as small as before, while its neutral rank is infinite. So no profile-uniform stiffness bound gives finite rank either; the obstruction survives the weaker consumer.

**C4 (sharing estimate).** U(1): fails (S), so selective (LIB/cmteg-shortstep-fable.md, section 6, C1). (W_2), (M) and (W_m) are statements at one bare coupling in [1, 11/10] (LIB/cmtei-windowcov-opus.md:343-355): no use for the continuum.
The height-uniform form of (S) at beta -> infinity is anti-screening by a definite fraction exactly where the stiffness is of order one, i.e. the crossover of the electric half; six rows gave no estimate, and
the bounds they prove sit at small or order-one beta. Cells pinned on all faces were tried before my half: F:1102 (row 1011), F:1109 (row 1018), F:1474 (row 1383). The eight large run files have no hit for "wall charge" or "wall stiffness".
NEED: even a full success pays the electric half; the neutral half N(r) alone already gives a gap (rows 2279-2281, 2297), and the converse is not known. No K1 exists, so the line is parked, not dead; but I can name no step with content.

**C5 (FU-B).** U(1): true in both phases, LIB/cmteh-fluxbridge-opus.md:228-229 "Theorem A PROVES the bridge for U(1) in both phases. It does not distinguish the phases and need not". It moves the electric half from one boundary condition to another. NEED: no.

**C6.** SAME (checker's proof, LIB/cmtev-crux-gpt-6.2-astra-check.md:171).

**C7.** U(1): the fixed-aspect statements hold for a free photon (LIB/cmtem-spatial-trace.md:312). What is left at zero momentum is SAME.

**C8.** SAME: LIB/cmteq-low-energy-complement.md:145 needs the seven twist deficits plus the neutral low weight at one side past the crossover. A cutoff-uniform finite rank (row 2330) does not trigger the finite-rank consumer:
in a gapless theory the tail after m levels is at least exp(-C (1+log m)^{4/3}) at every physical size (T2456:61-66), and the count of levels that row 2330 proves from above gives a tail of the same form (ARGUED, mine), so there is no contradiction.

**C9.** U(1): passes the static bound (LIB/cmtej-odd-susceptibility.md:255 "Maxwell's $\operatorname{Var}G\le32/\beta^2$ is CHECKED"). UV: an equal-time sum dominated by lattice distances. A crossing of one sign does not bound the trace.

**C10.** First loss (inside the bins): since settled in kind, by hand and conditionally: on a compact range of physical sizes "a **bounded number of bits independent of the lattice spacing** suffices" (T2456:139, Experiment CDXXXIX at :49489). Second loss Tr M - lambda_max(M): SAME, the neutral half
for a finite matrix. The brief (15 lines) names no mechanism for it. That it was never sent costs nothing.

**C11.** Only 0 < beta <= 1/(96 D^4). At beta = 1 and at the physical couplings the direct face bound misses the budget (:220). No later attempt found; at physical couplings the wanted inequality is itself a statement about the neutral excess with one side doubled (SAME).

**C12.** Untried indeed (no hit for a trial-state bound of this kind in the eight large files). NEED: it bounds the seam mean by the neutral excess, i.e. neutral => electric; N(r) alone gives the gap, so it saves nothing. U(1): no conflict, it is an
inequality that a massless theory satisfies too.

**C13.** (H1) and (BI-chi) are covariances at physical separation 1/8 to 1/4 of the box, uniform over pins: at least as hard as the full excited trace (LIB/cmteo-complete-cuts.md:327-330). SAME or stronger. H3 for pinned clusters is a tail of the same
return ratio (LIB/cmtep-pinned-clusters.md:452).

**C14.** DONE: T2456:8447 "In particular this supplies **(TC)** of `library/cmtel-october-anchor.md`" (hand proof, unreviewed); result (454), T2456:8459, bounded pressure defect at all fixed physical sizes. That is the known bound 0 <= Phi <= const.
T2456:8184 "It would not by itself give the small pressure defect of (386)."

**C15.** DONE: T2456:4695-4730 (Experiment XVIII) makes the simultaneous choice of the table and proves (14) and (13) of row 2346, even with a fraction s^-3 of pinned links. And it carries nothing: T2456:4950 (245) puts the whole pressure defect
into the density of the pinned grid products at the identity, T2456:4964 "even pinning a **vanishing fraction** of links while integrating all others independently against Haar can remove an unbounded defect". U(1) with pins is massive too. The remaining 8/1000 of row 2338 is the seed.

**C16.** Node B is the crossover in the coupling direction. The nearest later attempt is (ACT), rows 2572-2573; F:2681 "on every compact range of couplings (ACT) is EQUIVALENT to a seed at every coupling of the range". SAME at the strength needed.

**C17.** UV: the obstruction is the order-g vertex on the finest shells (LIB/cmtei-noisevertex-opus.md:202). No statement about a physical distance; the same leaf fails for weak U(1) (LIB/cmtei-formLnoise-astra62.md:208).

**C18.** The forms end in one signed inequality with the full allowance of the seed (LIB/cmteh-wilsonentrance-astra62.md:230) or in "a per-translate $O(D^{-3})$ decay of the locked-seam response at physical separation 2" (LIB/cmtej-replica-response.md:18): SAME. The straight and curved winding families that can be bounded absolutely vanish with the cutoff.

**C19.** Counting threshold at beta about 1.9 at best, one fixed coupling; U(1): "does as well or better" (F:2291).

**C20.** Explicit weak-coupling constants at the plaquette or first-block scale. U(1): a perturbative statement; group-blind by the author's own words (F:2281 "not sharp, group-blind, moves no endpoint").

General points, mine (ARGUED): (a) a hypothetical gapless SU(2) vacuum with a photon (an adjoint-Higgs-like Coulomb phase) satisfies every general principle on file (reflection positivity, symmetry of the box, center symmetry, conserved stress tensor,
asymptotic freedom), so no step built from these alone can finish; it must read the dynamics at the crossover. (b) No line in this half has an estimate there whose constants do not run away: the weak side starts at inverse coupling 2^1600
(LIB/cmteq-low-energy-complement.md:14), the strong side accepts |beta| <= 7/10 with perturbations at most (1/2) exp(-368 n_X) (F:2418).


## 4. My ranking (step 4), written before opening `review.md`, not changed afterwards

**None.** In rows 2181 to 2440 I find no stopped line whose best next step passes all four tests (precise, untried, not a restatement and not degrading, and useful for the gap in the continuum limit).
Several stop reasons are bad in form (F:2355 and LIB/cmtei-windowcov-opus.md:388 rule 13 (c); F:2418 "second round and repair"; F:2426 Q2 a decision by Neon; F:2403 waiting for a committee; F:2442 a pause; F:2524 a hold;
LIB/cmteq-owner-decisions-neon.md:14 a brief never sent). Behind each of them stands a good reason: the named next step is ultraviolet, or done since, or not needed, or the gap (seed, neutral half) again.

Closest calls, best first (none is recommended for weeks of work):

1. **C1, local stress at large separation (rows 2216, 2322).** The only line whose stop reason is really out of date: "no gap consumer" (LIB/cmteq-owner-decisions-neon.md:26) is false since T1214:301, :1003 and T2456 (792). It is selective (free Maxwell fails it) and
   not ultraviolet. But it was taken up again as E and P (rows 2569-2578), and the open part, a late dip of the stress correlator below t^-8, is equivalent to the gap on the published run (F:2686). A new worker should start from E and P, not from row 2322. No untried step known to me.
2. **C4, the sharing estimate (S) with constants uniform in the height (rows 2235, 2269).** Stopped by the retired rule; no K1. Selective (U(1) fails it). But all work was at one bare coupling in [1, 11/10]; at beta -> infinity (S) is the crossover of the electric half, no mechanism is on file, and
   the electric half is not needed once N(r) is known and does not give the gap alone. Reopen only with a named cell class that has its own transversality.
3. **C3, homogeneous stiffness plus exit (rows 2254, 2298, 2317).** The ultraviolet part has since been proved further than row 2317 asked for at fixed heights (B2453:6222-6301, :6874-6886). The exit is the neutral half. The weaker finite-rank consumer does not save the stiffness-only exit (my argument in section 3).
4. **C2, one-word weight (W) (row 2237).** Selective, exact, honest; equivalent to the gap of that vector.
5. **C10, the never-sent brief on N(r).** N(r) is the right half to attack, but the brief has no mechanism for its second loss.
6. **C12, the Jensen bound with trial states (row 2321).** The only step in my half that is concrete, short and never tried. Not needed: it derives the electric half from the neutral half.
7. **C15 and C14.** Their next steps have been done since (T2456:4695-4730; T2456:8447-8459) and did not move the seed.
8. The rest (C5-C9, C11, C13, C16-C20): restatement, ultraviolet, fixed bare coupling, or true for U(1).

What would change my mind: a statement about the Wilson law at order-one stiffness or order-one pressure defect, false for U(1), with a constant that does not depend on the cutoff, and that is weaker than the seed. I found none in this half, written or implied.


## 5. Comparison with `review.md` (step 5)

I opened `review.md` only after section 4 was finished (section 4: 2026-12-24T03:30Z). Lines 1 to 206 of this report have not been changed since then
(sha1 of those lines: 14f19fdfde156f5e57c926b0fda47b49c8f2c232). R:n = line n of `review.md`. T2456, T1214 and B2453 are the run files named in section 2.

**Same answer.** R:17 "**Answer: none of the lines in rows 1924 to 2440 is worth a long run for the gap.**" My ranking in section 4 says the same for rows 2181 to 2440.

What I did: read `review.md` whole; for the rows of my half I opened the sources behind most of the citations in its sections 1.1, 1.2, 1.4 and 3 and compared the text. I did not re-derive the proofs.

### 5.1 Does `review.md` have a sound reason against each of my picks?

Yes, for every one.

| My pick | Where in `review.md` | Its reason | Sound? |
|---|---|---|---|
| C1 local stress | R:213, R:259, R:807 | The stop reason "no gap consumer" is out of date (it says so itself), but the line was taken up again in rows 2498 to 2582 and no method is known for the decay | yes; same as mine. Its description of the weakest consumer is not the best on file, see 5.2 (2) |
| C4 sharing estimate (S) | R:182, R:256, R:799 | Rule stop, but one fixed coupling; at beta_K it is the crossover of the electric half and nobody says how to begin | yes |
| C3 homogeneous stiffness plus exit | R:117-150 (Item 3), R:250, R:798, R:801 | Ultraviolet; the exit needs the neutral bound | yes |
| C2 one-word weight (W) | R:807 | It is the continuum gap of that vector | yes |
| C10 brief on N(r) | R:185, R:260, R:822, R:823 | The coarse table that remains is the neutral half of the seed | yes |
| C12 Jensen / trial-state bound | R:187, R:825 | Not needed; it starts from the neutral half, which gives a gap alone. It also says that nobody tried the step | yes |
| C15, C14 | R:203, R:208, R:261, R:264, R:829, R:832, R:833 | Done later in row 2456 (author only); the seed did not move | yes |
| C5, C6, C7, C8 | R:62-93 (Item 1) and R:802; R:848; R:209, R:824, R:826; R:815 | true for U(1) / equivalent to the seed / a first gap only / the remainder is the seed | yes |
| C9, C11, C13, C16 | R:820; R:822; R:184, R:186, R:262, R:814; R:192, R:218, R:834 | ultraviolet / tiny beta only / the seed or stronger / the seed at another size | yes |
| C17, C18, C19, C20 | R:254, R:772; R:809, R:813; R:809; R:95-115 (Item 2), R:206, R:249, R:793, R:794 | ultraviolet / the seed again / no saving from signs / weak end only | yes |

A slip of my own in section 4, item 6: the Jensen step is named in the note of row **2315** (LIB/cmtel-integer-aspects.md:300-305), not of row 2321. Row 2321 took it up in another form. The verdict does not change.

### 5.2 Statements in `review.md` that are wrong or not the best on file

None of these changes a verdict. (1) to (4) concern what a success would have to deliver, so they matter to anybody who works on the live line. All T2456 and B2453 statements below are "author only" (hand proofs, unreviewed,
conditional on the release inputs that they name); I read the statements, not the full proofs.

1. **The weakest pressure condition.** R:194 "The weakest condition on the pressure on file, and no method for it" and R:818 "The weakest pressure condition on file is Theorem 1045 of B53" are not right for SU(2).
   Theorem 1045 (B2453:34502-34520) wants t^4 p_1(t) -> 0 along a set of times of positive upper logarithmic density and gives a gap in almost every phase. T2456:42875-42880, (2406), and T2456:42923-42927, (2410), want T^3 p_F(T) below a fixed
   constant at **one** inverse temperature and give a **common** gap of at least c_1 rho/(2T); headline at T2456:25-29. It is the same quantity: p_F is the "bulk-subtracted log partition function per spatial volume" (T2456:25), and in B2453
   "The limit of L^{-3} log M is t p_1(t)" (B2453:34488, formulas simplified), so T^3 p_F = t^4 p_1. Price: the additional thermal inputs for SU(2). B2453 itself also has Theorem 1644, (3475), B2453:52735-52741: isolated low values are
   enough if t^4 p_1 stays bounded. No method for either: T2456:29 "Neither smallness estimate is established in this work."
2. **The sharpest use of the stress correlator.** R:213 and R:259 name an average over all separations up to R, or an integral that grows more slowly than the logarithm. T2456 has a sharper form later in the same file: **one** separation is enough,
   T^8 X(T) <= c_2 gives a gap of at least c_1/T, T2456:42931-42937, (2411); and liminf k^8 r_k = 0 along isolated separations gives a gap almost surely, T2456:42938-42945, (2412). Headline: T2456:21-25, "One can even use a sequence of isolated separations."
   `review.md` never mentions these equations. (For the November run a late dip by any power is enough, LIB/plan-2569-P-carbon-check.md:283, which R:807 does cite.) The estimate itself is as open as before.
3. **Finitely many levels that may stay large.** R:212 (used again at R:850) quotes B2453 Theorems 142 and 144, where the other levels must be small "on every box with sides between n and 16(r + 1)n". T2456:83-89 and (2074), T2456:36575-36580, need only
   **one** box, side 2n and time n: the sum over all products of m+1 different normalized weights at most eta_m, for any fixed m. (2076), T2456:36610-36619, carries this to the October fields in every phase without the cube seed. Not mentioned in `review.md`.
4. **Levels with non-zero momentum.** R:217 "So the weight of the moving levels stays open, like that of the levels at rest, and both are part of the seed" (also R:815) is right for the seed. The gap does not need the moving levels: T2456:61-69 and (2846),
   (2847), T2456:50490-50539, give a test with only the states of zero momentum and trivial electric flux, normalized among themselves; T2456:50500 "This eliminates **both** the unmeasured momentum labels and the need to estimate the ordinary
   partition function separately." Two older forms: (2127), T2456:37453-37457, and (2145), T2456:37704-37710. The hard part, the slow levels at rest, stays.
5. **Item 1 is not the whole exit.** R:250 "The homogeneous exit is Item 1". Item 1 is only the electric bridge (FU-B). The exit also needs the neutral bound, as R:801 itself says: "The homogeneous exit needs (FU-B) and a neutral bound".
6. **Row 2432, the covariant curl.** R:851 "The all-pin bound of the stiffness by the covariant curl fails ... Only typical pins are left." The check shows less. For the classical minimiser the bound fails. For the Gibbs law with a fixed extension the claimed
   counterexample is itself refuted (LIB/cmtew-crux-carbon-check.md:26 "On Carbon's own four-cell a positive lower bound times b holds uniformly over extensions."), and :72 "This calculation leaves estimates for other pins or other classes of extensions open."
   So one all-pin form is undecided. It is no use (ARGUED, mine): averaging over the interior gauge group makes a fixed extension pay the full square of its value on every link that starts at an interior site, so it cannot spread a twist over the cell, and the bound loses a factor of the cell side at each scale.
   "Rightly stopped" stays.
7. **A line number.** R:852 gives LIB/cmtex-slab-check.md L208 for "The Haar case is checked". That verdict is at :206. Line 208 is the Wilson case, "**NOT ESTABLISHED (CORRECT-NO-ADVANCE).**"
8. **An addition, not an error.** R:211, R:260 and R:822 speak of "a finite table". The strongest statement for it is not cited: T2456:49563-49571, (2785): at a fixed physical size a record with at most 2^{B(eps)} values, B independent of the cutoff, keeps the
   log fold to accuracy eps (headline T2456:139). It reads coarse links near a slice, not on one slice, so the remark in R:211 stays right.

### 5.3 Steps that I found and `review.md` does not mention

- The four tests of 5.2 (1) to (4). I asked for every stopped line of my half whether one of them turns its last open step into something weaker than the gap. None does: each test is again a statement about the slow neutral states at a physical scale.
  The nearest case was the exit from a small stiffness (rows 2241, 2254): with finitely many vacua allowed, the two-phase counterexample of Theorem K no longer blocks it. Section 3, C3, says why this does not save a bound that is uniform over coupling profiles: by the
  same mixture lemma (LIB/cmteg-exit-opus.md:38, :55) a critical endpoint has a small stiffness too, and infinitely many slow neutral states (ARGUED, mine).
- The committee texts behind row 2340 name three "live directions" (`record/ym4d-exercise-1208/committee-snapshot/codex-S/report.md` L78-82). R:193 treats the one that is a step (coupled coarse blocks, q < 1/7) and its reason is sound: at that scale it is a mixing test
  uniform in the exterior. The same report says at L86 "For this wave I found no concrete new mechanism". The plan of Grok that "comes closest" (`codex-S/screen-grok.md` L3) asks for z_v <= 1 - rho, the wrong direction for the seed (L5; also `S-opus/screen-grok.md` L37-41). Nothing to reopen.

### 5.4 Verdicts in its section 3

For rows 2181 to 2440 I found no verdict that is too harsh, and none that rests only on a wrong stop reason. Where the recorded reason is bad (rows 2216/2322, 2269, 2313 to 2324, 2325 to 2329, 2349/2351, 2337 on N(r), 2192), `review.md` says so and gives another reason that I
could confirm at the source.
One row that I had not listed separately, checked now: R:819, rows 2247/2265, the one-link response (14) and the comparison (H_C). LIB/cmtei-checkblocktest-opus.md:108-126 (the base case should fail by a count of powers, argued) and :132-152 ((H_C)), and LIB/cmtej-checkledgers.md:101 and :247-249
(open for Wilson, not refuted) say what R:819 says. "Rightly stopped" is right.

Sources opened for this comparison and found to say what `review.md` says (for the rows of my half): R:181-189, 191-193, 203-209, 211-215, 217-223, 254, 257, 259-265, 796, 798-802, 804, 806, 807, 809, 811, 813-816, 818-826, 828, 829, 831-834, 838, 839, 843-846, 848-853, and Items 1 to 3, with the exceptions in 5.2.
This is a comparison of the text at the main citations of each line; I did not open every single citation in them.


## 6. What I did not read, and limits

- LIB/test-registry.md: the long middle list of row names (INDEX / UNSURE candidates) was not read line by line.
- The large run files (rows 2453, 2456, 2459, 2463, 2465, 2467, 2470, 2474) only by `grep` and in selected passages, statements rather than proofs. A step that was done there under words that I did not search for could still be missing.
- Many notes of my half only in part: the RESULT line, the open steps and the passages quoted here. Rows outside 2181 to 2590 only where a source pointed to them.
- The release sources (Sussman-Alpoge, October, November), the other files in `work/` and all of `_astra-thread/` and `_releases/` were not opened.
- No proof was re-derived beyond small steps, nothing was run in Lean, and I made no numerical calculation. Statements marked ARGUED here are my own reasoning and nobody has checked them.
- In `review.md` the parts on rows 1924 to 2180 were read but not compared with their sources.
- The line numbers and quotes in this report are checked by `quotes.py` in this folder (run: `python3 -I work/pass2/attack/none2/quotes.py` from the review-b folder).
