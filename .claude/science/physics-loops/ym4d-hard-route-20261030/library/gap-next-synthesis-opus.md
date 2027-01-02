# Strategy consult: five answers side by side (lead synthesis, 2026-12-02)

Lead: Claude Opus 5.5. This file compares rows 2084-2088 (brief: `briefs/items/gap-next-steps.brief.txt`). It adds no new science. The answers are in `library/gap-next-{astra62,neon,carbon,fable,opus}.md`. Independence is limited: all five read the same brief, ledger and skeleton; Fable and Opus are one provider; Carbon and Neon are one provider.

## The yardstick at the time of the consult

- Strong endpoint: 0.438 a week earlier, 123/250 = 0.492 now (1/2 for planar periods at least 14; rows 2016/2017).
- Weak endpoint: existential y_F > 2^2800, unchanged.
- Lemmas proved inside the band: none. Row 2080 (cubic-defect engine) and row 2083 (Carbon, one-wall exit) moved none of the three.

## Where all five agree

1. Do not continue at the current rate. Scale down. None says stop outright.
2. The Clay target is not reachable by this approach on any planning horizon: below 1% (Fable, Opus, Astra), below 5% (Carbon, Neon).
3. Stop conditional-bridge and reformulation rows. A reduction counts only if the new input is proved, or checked to be strictly weaker.
4. Each run needs one named inequality at a named coupling and a kill criterion. Run a cheap falsifier first.
5. Publish what is proved: a kernel-checked SU(2) strong-coupling lattice mass gap, after a primary-source comparison with the published ranges (Osterwalder-Seiler, Shen-Zhu-Zhu, Cao-Nissim-Sheffield); and the kernel-checked conditional reduction (one finite-volume inequality on the release's trajectory gives the SU(2) gap and a unique vacuum).
6. Lean notes must say exactly what the kernel checked; many row files cover only arithmetic.

## Where they differ

- Main direction. Fable, Opus, Astra, Carbon: push the strong endpoint with exact certificates (Astra: three runs to 1/2 on the 8x8 family, first gate 493/1000; Carbon: 3D/4D character-moment cells, first gate 27/50; Fable and Opus: toward 2/3 and the 0.775 worst-case ceiling). Neon: count strong moves only past 0.52, on a larger effective-action ball, or on the trajectory; its one crux test is a variational bound on the checked one-wall stiffness H_1w at d = 2 and beta in [1, 8], a first band lemma or a kill of the stiffness engines in three runs.
- Secondary items. Opus: an explicit weak endpoint, starting with an inventory of non-constructive steps in the release. Carbon: audit the internal weak-coupling modules of OpenAI's 100,168-declaration Lean claim. Neon: infinite-volume uniqueness E4, or 3D SU(2) as a proving ground. Carbon and Neon also propose a general-G conditional reduction.
- Process. Carbon: the fixed-coupling ban (row 2048, D9) was premature. Neon: decouple SU(2) from all-group purity; use exact Python, not Lean, while exploring. Opus: private vocabulary hides known open problems; the lane has never had an outside reader.

## Lead recommendation (for the owner's decision)

1. Cap the lane at one proof slot and one check slot. No bridge or reformulation rows.
2. Strong-endpoint sprint, gated: Astra's three runs (gate 493/1000 on the 8x8 family) and Carbon's character-moment cells (gate 27/50), with a stop when a cycle gains less than 0.03. Count a move as meaningful past 0.52 or on a larger family, as Neon asks.
3. One crux test: Neon's three-run variational test on H_1w, with its kill rule.
4. Two write-ups: the strong-coupling theorem (after the literature comparison) and the conditional reduction.
5. Cheap readers: the OpenAI internals audit and the weak-end inventory.
6. A yardstick line (strong, weak, band lemmas) at the top of FINISH.md, updated with every endpoint change.
