# P1: does something later wake a stopped line? Working report

Started 2026-12-23. Scope: rows 1924 to 2440, `work/pass3/LINES.md`; inputs A1 to A15, B1 to B14 from `work/pass3/INPUTS.md`.
Short names: FIN = record/FINISH.md, lib = record/library, T56 / B53 / T63 as in INPUTS.md.

## Step 1. The inputs at their source (read in windows; T56, B53, T63 otherwise unread)
All are "PROVED by hand" by their author and unreviewed unless noted; constants are existence constants unless noted.
- A1 T56 (2074) L36578: weights w_i = lambda_i^n/Z on B=(2n)^3; n >= N_m and e_{m+1}(w) <= eta_m => the grid test passes at a=2n. (2075): fold h_n <= A plus (k+1)-st weight of the odd half-translation sector <= delta suffices. (2076) L36617: with the October inputs, one such test at a physical length <= R on cofinal periods => gap in every character.
- A2 T56 (2115) L37219: the same with only the invariants of a fixed finite abelian group H, own neutral denominator, m = k|H|; (2116): one nonzero momentum residue in the invariant sector plus a fold cap.
- A3 T56 (2127) L37457: h(L) <= A and the (k+1)-st energy at exact rest, trivial flux, >= D(A,k). (2145) L37708, (2146) L37728. Missing by the author's own words: "a lower bound as large as D(A,k) on the next projected energy at a size with the stated fold cap".
- A4 T56 (2410) L42925: T^3 p_F(T) < c(B_0) at one T => inf gap >= c_1 rho/(2T).
- A5 T56 (2411) L42934, (2412) L42944: T^8 X(T) <= c_2 at one separation; liminf k^8 r_k = 0.
- A6 lib/gap-shrink-box-fable.md L152-176: needs (A1) UV carry eps_K <= C_U ell^4 q^K and (A2) extensive IR carry; both OPEN there.
- A7/B4 T56 (483) L9049, (494) L9212: Phi_2(floor(r d_A(beta)); beta+b) -> Psi(r e^{-b/gamma}); a seed at one r in the limit <=> eventually all beta. beta_* not explicit.
- A8 T63 Thm 47 L6265, 48 L6380, 49 L6446, 61 L7905: neutral sector alone suffices.
- A9 B53 Thm 1045 L34502-34520, (3475) L52739.
- A10 T56 (2939)-(2943) L51922-51977. A11 (2981)-(2983) L52490-52543. A12 (2977) L52442, (2979): the covariance is under the adaptively conditioned history law.
- A13 T56 (2091)-(2092) L36867: explicit table. A14 (3004) L52810, (3070) L54014, (3072) L54053: one-link noise integrals <= 0.032/M, 0.064/M, M = 24 t^3. A15 (2785) L49566: bounded records, B(eps) not explicit; using 2^B as m in (2074) "would be circular".
- B1, B2: checked. B3: positive first gap on bounded physical boxes, constant may collapse with the size. B5, B6: twist floors and area cost at fixed physical size, no rate to one. B7: S1b <=> liminf r^9 liminf_k delta_{k,h}(r) = 0 for ordinary links at one block mesh (T56 (214) L4440, (215)). B8: only for heights <= beta^theta. B9 T63 (575) L8708. B10, B11: fixed bare coupling. B12 B53 (1691)-(1692) L26709: p_1(R) = O(R^-2) and log count <= C R^2; A9 would need R^-4 along a set of scales. B13 T56 (66) L2000: explicit weak-side curve. B14 T56 (457) L8525 ff.

## Step 2. Groups of stop reasons
(filled below, first pass = LINES.md L1-131)

### First pass, notes on single lines
Band middle: gap-middle-arch-fable.md L290, L308 (only three shapes survive, no first lemma with a proof route). gap-weak-kappa-astra62-check-opus.md L106 (own kill test fails). gap-middle-solve-fable.md L186. gap-middle-tr-input-astra62.md L244 (one coupling). gap-term-repair-fable.md L213 (Theorem CUB proved; the seed itself open). gap-wraph-fable.md L500 + FIN row 1939. gap-agy1130-check-astra62.md L287. gap-staple-interval-fable.md L542-547, L565 (same identities hold in the 3D O(4) spin twin). gap-staple-interval-astra62.md L369, L373. gap-k3-tool-fable.md L446-454 (certificate serves one action; cost). gap-select-fable.md L628, gap-select-astra62.md L970 (no selecting property).
Weak return classes: gap-wpar-fable.md L637, gap-core-step-astra62.md L523, gap-core-field-astra62.md L1023, gap-wpar-astra62.md L391, gap-wpar-class-astra62.md L411, gap-gdt-fable.md L761, gap-return-fable.md L306, gap-return-astra62.md L778, gap-conj-astra62.md L663, gap-par-wilson-astra62.md L19.
Marked cuts: gap-purity-mark-astra62.md L754, gap-markedcut-astra62.md L100-103.
Frame space/G-BN: gap-m1-astra62.md L291, gap-m1r2-astra62.md L667, gap-dia-fable.md L280, gap-bnfull-astra62.md L301, gap-boxgap-guide-astra62.md L110, gap-tnfree-guide-astra62.md L111, gap-gbntool-astra62.md L236, gap-gbn-core-astra62.md L371, gap-gbn-carbon.md L327, gap-approach-eval-neon.md L250-261, L290, gap-obstruction-inventory.md L170.
Drift/weak step: gap-driftcal-astra62.md L102-107, L278, L282; gap-driftv-astra62.md L511; gap-weak-direct6-astra62.md L655-662; gap-weak-reopen-fable.md L136-138; gap-crux-skeleton-combined.md L1166; gap-next-fable.md L92.
Stiffness 1: gap-p4-iter-astra62.md L504, gap-p4-band-astra62.md L243, gap-p4-band-carbon-check-astra62.md L135, gap-exit-check-astra62.md L405, gap-p4-1w-carbon-check-astra62.md L136, gap-h1w-var-astra62.md L169.
UV leg: gap-uvfix-astra62.md L207, gap-weak-j-astra62.md L431-437, cmteg-calcarry-astra62.md L376.
Form L: gap-wholecell-astra62.md L180, gap-forml3-astra62.md L180, cmtei-formLnoise-astra62.md L208, cmtei-loopwitness-astra62.md L252, cmtej-loop-transfer.md L159, cmtej-compact-block.md L260.
Strong endpoint: fixed bare coupling; notes of LINES.md L85-101 opened at their stops.
Explicit weak endpoint: gap-openai-rg-read-luna.md L25, gap-weakstep-repair-astra62.md L75, gap-wpar-astra62.md L567-605, cmtew-block-sign.md L7131, cmtew-block-sign-check-fable.md L461, gap-weak-explicit-astra62.md L137, gap-weak-construct-fable.md L118-128, redo-2022-3.md L253.
Effective actions, strong end: gap-effkp-check-opus.md last line, gap-effkp-fable.md L149.
Stiffness 2: cmtel-wallrunning.md L178-184, L258; cmtel-checkwallrunning-opus.md L311; cmteg-shortstep-fable.md L394; cmteh-windowstep-astra62.md L268; cmtei-windowcov-opus.md L341 ff.; cmtek-crossover-openai.md L306; cmteg-exit-opus.md L238; cmteh-checkmixture-astra62.md L172; cmteh-fluxbridge-opus.md L179-187, L269; cmtei-su2fluxorder-astra62.md L196; cmtei-periodicflux-astra62.md L268; cmtej-flux-average.md L252.
2D spin template: cmte-spintemplate-astra62.md L352, cmteg-spinexit-astra62.md L359.
Local stress: cmteh-wardnorm-opus.md L477 (Ward identities fix no stress norm); cmte-localspec-astra62.md L266 (physical-rate decay (15) under the retained law); cmteg-localweight-fable.md L429 ((W) low-energy weight of one word); cmten-infrared-stress.md L385 (signed odd covariance sum (21); eighth inverse moment).
Cell junctions etc.: cmte-junction-fable.md L229 (needs a bound on the full vacuum-orthogonal cell amplitude), cmte-singlet-opus.md L133 (uniform bound on lambda_1/lambda_0), cmteh-signedext-opus.md L340-354 (R_D < 1/799 is the seed).
Pressure engine: cmte-contraction-opus.md L178 (entrance = seed), cmte-pressure-opus.md L311 (R-E), gap-phi-engine-astra62.md L102-222 (lemma (9)), cmteg-windingcol-opus.md L395-405, cmtei-signedseams-astra62.md L315 ((10): signed covariance on the cube), cmtej-replica-response.md L211 (Delta(1/8) <= 1/6000), cmteo-check-complete-cuts.md L216, cmteo-collar-wilson.md L311 ((17)), cmtep-check-pinned-clusters.md L284 (H4), cmtep-periodic-return-tail.md L122.

## Step 3. Pairings
(to be filled)

## Step 4. Best five or fewer: statement, search, kill tests
(to be filled)

## Step 5. Ranking
(to be filled)

## Step 6. review.md
(to be filled; not opened before step 5 is written)

## Log of slips
- Four early here-documents (making row.py, spot.sh and two reads) were run without TMPPREFIX set; zsh may have used a transient file in /tmp for them. All later ones set it.
- Before reading the sheet I ran `ls -la work` and `wc work/pass3/*.md` (names and sizes only).

### Second pass, notes on single lines (LINES.md L133-208), added after the first save
Trace and low complement: cmtep-check-crux-carbon.md L226-228 (low-energy states nearly invisible in the grid graph norm); cmteq-low-energy-complement.md L145 (seven twist deficits plus neutral low weight at a side past the crossover); cmter-check-flat-flow.md L146 ("The subtraction is valid but does not reduce the gap problem."); cmter-crux-grok-4.7.md L185-187.
Neutral ledgers: cmteg-neutralcoh-opus.md L395 (closed-torus bound for the neutral transfer); cmteg-thermal-opus.md L472 (electric-flux suppression, the first failed estimate); cmtej-checkoneneutralphase.md L242 (N2 at growing tori); cmteh-nexitc-astra62.md L647 and cmtei-checkblocktest-opus.md L108-126 ((14): single-link response to an arbitrary far pin; argued size beta/N against 1/N^3); cmteh-nexito-astra62.md L139-146, L206 ((9) for all neutral events); cmtei-boxgap-astra62.md L200 ((7)); cmtej-odd-susceptibility.md L205-211, L255 ((S1): "a UV, multiscale (Balaban-type) input, not the mass gap"); cmteh-opencrux-fable.md L229; cmtei-boxgap-fable.md L233 (Sigma-2); cmtej-checkledgers.md L339; cmtei-neutralslice-opus.md L530 ((8.1)); cmtej-neutral-resolution.md L228; cmtej-neutral-volume.md L220; cmtej-neutralprop.md L330; cmtej-checkneutralprop-astra62.md L233 (N(r)); cmteq-owner-decisions-neon.md L16.
Anchor and momenta: cmtek-uvanchor.md L377, cmtek-checkuvanchor-astra62.md L175-177; cmtem-spatial-trace.md L234-241, L340 (zero-momentum excess = gap on the fixed cube).
Aligned twists: cmtek-aligned-twists.md L584, cmtel-integer-aspects.md L333 ((FUS)), cmtem-twisted-pair.md L539. Cylinder: cmtel-cylinder-splitting.md L229 (within-grid variance (4); an extra almost-vacuum label costs log 2).
October: cmte-commonlimit-opus.md L508 (period-uniform bare spread), cmteg-periodcal-astra62.md L189, cmtel-contact-radius.md L193, cmten-pinned-cuts.md L252, L270 (only the finest step).
Kernel/campaign: cmteu-kernel-seed.md L247, cmteu-kernel-seed-check.md L158 (seed itself); cmteu-check-coarse-links.md L161, cmteu-sparse-haar.md L213, L230, cmteu-check-sparse-haar.md L129 (complement carries the whole fold); cmteu-cut-hulls.md L341, cmteu-check-cut-hulls.md L160; cmteu-campaign.md L543, cmteu-campaign-check-1.md L107, L167 (node B).
Exercise: record/ym4d-exercise-1208/REPORT.md (map only; one route in its section 4 is Theorem T). Repair scan: prior/repair-scan-E-sol.md L31-57 (fixed coupling).
Redos (fixed coupling): redo-b8-bgsd.md L348, redo-b2-r8.md L203, redo-2022-2.md L279, redo-2022-6.md L241, redo-2022-7.md L271, redo-2022-4.md L324, redo-2022-5.md L182, redo-2022-8.md L250, redo-2022-9.md L132.
Late crux: cmtev-crux-gpt-6.2-astra.md L433 + check L219; cmtev-crux-grok-4.7-check.md L168, -check-2424.md L188; cmtew-crux-fable-5-2.md L307 + check L163; cmtew-crux-carbon-check.md L182; cmtex-slab-check.md L226-230, cmtex-slice.md L1068, cmtex-slice-r2.md L315, cmtex-slice-check.md L366 (fixed coupling); cmtew-crux-gpt-6.3-astra.md L684, check L306, L374.
2D template: cmte-spintemplate-astra62.md L352, cmteg-spinexit-astra62.md L359: the published 2D proofs lower a pinned-cell stiffness for ALL pins at EVERY bare coupling (a fixed-lattice mixing length exp(kappa b)), then carry one late cutoff to all finer ones.
Stiffness exit: cmteg-exit-opus.md Theorem K (L75-105): a stiffness bound uniform over plaquette profiles is passed by the coexistence weight, so no stiffness-only exit; first unproved step (FU).
