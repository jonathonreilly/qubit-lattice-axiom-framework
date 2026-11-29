lead: anthropic/claude-fable-5-2/high mac-mini-worker
lease_until: 2026-11-29T18:46:04Z

# Direction pass on (PUR-io) for SU(2): independent twin of row 1814 (FINISH row 1818)

Started 2026-11-29T06:46:04Z (date -u). Pinned commit 3c8f59682. Worker: Claude Fable 5.2, high effort, Mac mini, no subagents.
Research-stage working state. Nothing here grants status.

**Independence.** `library/gap-purity-direction3-astra62.md` (row 1814) and `library/gap-su2-magsign-astra62.md` (row 1817) are NOT read before Section 5 (the ranking) is written. Section 7 compares afterwards.

## Plan

1. Read the target: `library/gap-purity-crux-card.md` (statement of (PUR-io), filters of its section 3).
2. Read `library/ladders/SU2.md`, `FLOOR.md`, `CONT.md`.
3. Read the RESULT texts of FINISH rows 1779-1817 with their checks (not the two barred files).
4. Write what is established and what is dead (Section 3 here).
5. Rank at most three attacks (Section 5). For the top one: exact first lemma with quantifiers and constants, (Q1)-(Q4), U(1) twin, cheapest kill test (Section 6).
6. Compare with row 1814 (Section 7).
7. RESULT line.

Sections are appended as each step finishes.

## 1. Sources read (step 1; written at the time stamp below)

- `library/gap-purity-crux-card.md` in full (target, gate, campaign filter, twin test, pre-filter (Q1)-(Q4)).
- `library/ladders/SU2.md`, `FLOOR.md`, `CONT.md`, `CARRY.md`, `README.md` in full.
- FINISH rows 1779, 1781, 1783-1813, 1815, 1816, 1819: RESULT texts and check verdicts. Row 1706 (my earlier direction pass) RESULT text.
- NOT read: FINISH rows 1814, 1817, 1820, 1821, 1822 and the two barred files. One leak, stated plainly: the S5 line of `ladders/SU2.md` (which the brief told me to read) says that row 1814 proposes a "neutral magnetic sign F" and that Neon row 1820 refuted F as a discriminator in free Maxwell theory. I saw that one line. I did not use it below.
- `library/prior/gap-2don-proofs-read-opus.md` (row 1007), steps A(1)-A(6), B(1)-B(6), step 8: the two posted proofs of the two-dimensional O(N >= 3) gap (Ding, Huang and Yang; OpenAI) and the note on OpenAI's O(4) stiffness flow. FINISH rows 1378, 1380, 1382, 1384 (the 4D port and the five-dimensional sweep).

## 2. What rows 1779-1819 established (step 2)

Labels are those of the rows and their checks. I add none.

**The direct frame, as it was run.** One block step of the BARE Wilson law at beta in [2, 8], exact-marginal block of side 2 or 4, exterior frozen or integrated.

| Line | Outcome | Rows |
|---|---|---|
| S1 (signed response of one flowed frustrated cell on two box sizes) | three rows; reduced to its own open half (EQUIVALENT, check 1809); dropped | 1784, 1797, 1805 |
| S2 (closure plus decrement of an analytic class under the L_c = 4 block) | refuted for alpha_0 <= 3/20; repaired class: bad-only product FAILS, four-cell budget FAILS at y = 1/2; no bound on y' | 1783, 1810, checks 1786, 1813 |
| S3 / FLOOR (a readout with a two-sided decrement and a finite repeat threshold) | PROVED none for straight maps, whole-face kernels, nonlinear means; QC3 with plaquette fits fails; the star readout has floor 1/2 but its decrement is a Jacobian, the same in U(1) and 5D | 1793, 1796, 1799 |
| S2k (positivity duals for the blocked head coupling) | KILLED for finite-range RP plus sum-rule duals | 1787, check 1811 |
| G-k (exterior-integrated gap of the block law) | OPEN; curvature and Bochner methods fail above beta = 17/9; soft-kernel form EQUIVALENT to a gauge-invariant gap | 1812, check 1819 |
| SW (second wells) | Theorem B, Lemma REG, SHEET, ORD-S, ISO-SD PROVED and checked; two certified wells stay unmarked and unabsorbed | 1794, 1801, 1804, 1808, checks 1800, 1806, 1807, 1816 |

**Two facts about that record (my reading, ARGUED).**

(F1) *Every statement PROVED in rows 1779-1819 holds for the U(1) twin or for 5D SU(2), or reads only an operation (the adjoint action, simple connectivity) and not the law.* The checks say so line by line: check 1819 ("none reads the group or the dimension"), rows 1801, 1808 ("supporting, not group-reading"), check 1811 (U1-SW vs SU2-COMM "FAILS the twin test"), row 1799 (star decrement "also in U(1) and 5D"). The exceptions are Theorem B and Theorem 2L (false for U(1)): they read pi_1(G) = 0, which 5D SU(2) shares. No proved line of the direct frame reads the dimension.

(F2) *The bare Wilson law at beta in [2, 8] is not on the trajectory.* (PUR-io) is a statement at beta_K above 2^2800 on a box of at least 2^70 sites per side. A fact about the Wilson law at beta in [2, 8] enters (PUR-io) only through a transport from beta_K to it. The record has two transports. The first is exact-marginal blocking, which is exact for partition-function ratios (row 1751, check 1752), but its image is not a Wilson law: it needs the full blocked law after every weak step down from beta_K (how many depends on a proved threshold y_a, check 1752; FLOOR: one bare step has threshold 2^(2^41), row 1770; no repeat threshold in the families tried). The second is a carry in K (ladder CARRY), which compares two cutoffs on a box inside the account's range and has no admitted pair with a real displacement yet (checks 1737, 1756). So each order-one result of rows 1779-1819 is a statement about a law that the chain cannot yet reach. This is the (Q2) failure of the pre-filter in a new form: the key step is at an order-one coupling, but of the wrong law.

**Consequence for the frame question.** The direct frame was the right correction to the large-N route. As run, it has two independent open parametric problems (a weak step with explicit constants and a moderate threshold; an order-one step with a spectral gap), and solving both still leaves the dimension unread. I do not rank a fourth S1/S2 row.

