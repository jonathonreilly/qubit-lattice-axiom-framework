lead: anthropic/claude-fable-5-2/high mac-mini-worker
lease_until: 2026-12-01T02:02Z

# Crux solve, row 1940 (gap-crux-solve-fable)

Started 2026-11-30T14:02Z at commit 636118422. Research-stage working state. Nothing here grants status.

Target: one of the two sufficient entries of the Lean consumer, (PUR-io) or (CUB-SEED), or a refutation, or a proof that the consumer needs a different statement.

Labels: PROVED, CITED, ARGUED, GUESSED.

## 0. Log

- 14:02Z. File opened. Reading the crux card, the band ledger, the SU(2) ladder and Theorem CUB.
- 14:13Z (date -u; an earlier draft of this line carried a guessed time). Read: `gap-purity-crux-card.md`, `gap-band-ledger-opus.md` (all), `ladders/SU2.md` (all), `gap-term-repair-fable.md` Section 2 (Theorems CP, CS, BR, CUB), `gap-wrap-fable.md` Sections 2-3 (Corollary W-cub, (EB-cub*)), RESULT texts of rows 1915-1939, FINISH "Working efficiently" and "Rules".
- 14:13Z. Keyword count over `library/*.md` before choosing an attack (files that mention the mechanism): trace anomaly 37, interaction measure 21, Feynman-Hellmann 65, femto-universe 9, van Baal 59, Lee-Yang 25, Polchinski 45, Bauerschmidt 38, Tomboulis 135, Mack-Petkova 74, Borgs 39, log-Sobolev 84, step scaling 49, gradient flow 32, Kogut 44, Luscher 73, multilinear 74, c-theorem 5, Appelquist 0. So each mechanism I can name from memory is on file, except the thermal-pressure monotonicity conjecture, which is not a theorem. I do not open a row-wide brainstorm again (row 1672 records that this method was used from row 1386 on).
- 14:21Z. Second search round (chi-square and Renyi forms, compactness, twisted boxes, adiabatic continuity, interaction measure): all on file. Read the Lean statements of the cubic consumer and of `betaAt`.
- 14:23Z. Sections 1 to 5 written.
- 14:25Z. After the write-up I tried one more route by hand, the Feynman-Hellmann form of the level-rate bound with separate spatial and temporal couplings (Section 3, row 3, last cell). It reduces to the open (VIR-band) and work with separate electric and magnetic couplings is on file (`gap-aniso-trajectory.md`; rows 1661, 1663), which I did not read in full. Nothing added. Run ends.

## 1. The target as read (first-hand, at commit 636118422)

- **(CUB-SEED), Lean form (CITED).** `ym4d-term/GapChain/CubicSeed.lean` L144-L146 and L170-L172: `cubicDefect beta q N = q^4 log Z(N^4) - log Z((qN)^4)` and `CubicSeedAlong L M g0 n0 q K`: 0 < n0, 2 | n0, 256 <= q, and frequently in j, `cubicDefect (betaAt L M (K j) g0) q (n0 * L^(K j)) <= (q - 1)/81`. `massGap_of_cubic` (L205) and `su2_fixed_observable_gap_of_cubic` (L214) are the consumer. K is the release's witness sequence of cutoffs, chosen before n0 and q.
- **The trajectory (CITED).** `lean/gapchain/GapChain/Stage0.lean` L151: `betaAt L M K g0 = (renormalizedBareCoupling L M K g0 ^ 2)^-1`, "selected by the release's reference observable". `PurIo.lean` L353 on (`coupling_limits_at_offset`): the bare coupling is a least root, and its first-passage index J differs from K by one fixed integer r; the slope is beta_K/(K log L) -> 11/(3 pi^2).
- **(PUR-io) (CITED).** `gap-purity-crux-card.md` Section 1.
- **K-free form (CITED).** (EB-cub*) of `gap-wrap-fable.md` 3.4, for every datum in the class D_H, after (WRAP-H) and (REP).
- **Bookkeeping remark (first-hand, not checked further).** `lean/gapchain/GapChain/Stage0.lean` still holds four `sorry` skeletons (L130, L148, L255, L278), and `Stage4.lean` imports that file. The consumer uses the proved copies in the namespace `GapChain.Stage4` (for example `Stage4.kappaSeed_of_neutralPhysicalSeed`, `Stage4.lean` L1372). The receipts report the three standard axioms, so the skeletons are not on the dependency path. I did not rerun the build.

## 2. How best to attack it: the consideration

### 2.1 What the target is, with no account in it (ARGUED; each part is on file)

Both entries are statements about the bare Wilson lattice at the couplings beta_K, on boxes of side n0 L^K.

1. A seed forces a massive regime. A seed below 1/1650 at time a on a box of side 2a forces every level to lie at least log(1650)/a above the top level. So the box holds at least 14.8 correlation lengths (CITED: P1 of row 712, `gap-phys-seed.md` L29). (CUB-SEED) is stronger in size: by Theorem CP (b) and Corollary CS of row 1930 it gives a thermal sum below 1/2 at time n on the cube of side 2qn, q >= 256.
2. A perturbative box cannot hold a seed. In a box whose box coupling is small, the levels lie at order 1/side above the top level. This holds with zero modes (order g^(2/3)/side) and without them (a twisted box; the isolated twisted vacuum has its first mode at order pi/side, CITED: Lemma D-tw, `gap-mine858-opus.md` L59). So every regime that the account controls fails item 1. The target is a statement in the confined regime at every late cutoff.
3. On the trajectory this is the sharp scaling form. beta_K grows like (11/(3 pi^2)) K log L and the side like L^K. So the target needs a lower bound on the lattice gap with the exact one-loop exponent, m(beta_K) >= c/(n0 L^K). A bound with a worse exponent gives nothing. CITED: `gap-mini-neutral2-fable.md` L198 ("a transport proof contains asymptotic scaling of the gap itself"); `gap-glue-max.md` L281.
4. Hence the three parts of any route: an explicit weak part (from the release floor y_F > 2^2800 down to an order-one coupling), a middle that reads numbers of the Wilson weight (Theorem TWIN, rows 1915 and 1917), and the strong end (proved, rows 1854 to 1916). CITED: `gap-band-ledger-opus.md` Sections 4 and 5.

### 2.2 Two tests that could have changed the target (run first)

**Test A: can the calibration make the consumer's hypothesis unsatisfiable?** If the release's couplings lacked the two-loop term, the physical side of the box n0 L^K would drift like a power of K. A drift to zero would make (CUB-SEED) false at every n0 under the standard picture, and the consumer would need a different statement. Reading (Section 1): the bare coupling is fixed by a first-passage condition at a fixed offset r from the cutoff. So the effective coupling at a fixed physical scale is pinned in a fixed window, and the physical side is fixed up to a bounded factor. Verdict: ARGUED, no drift, no refutation from this side. Not proved: the identification of the release's calibrated root with the account's first passage is itself an open point (CITED: check 1932 Section 3, quoted in `gap-wrap-fable.md` L134-L136).

**Test B: is there a box inside the account's range that feeds the consumer?** No, by 2.1 items 1 and 2. A twist does not help: the consumer's seed is taken at a spatial side of at least twice the time, and at that aspect a level at order pi/side gives a thermal sum of order one. On file as Route T (rows 842, 862; `gap-brainstorm-max.md` L482; `gap-crux-exercise-r858-max.md` L326: "a box that is thin and twisted is a small box").

Neither test moves the target. (CUB-SEED) and (PUR-io) stay the right statements, and they stay open.

## 3. Candidate attacks, and the match on file for each (rule 0a)

I wrote each candidate as a first lemma before searching. Then I searched `library/` for it. Every one has a match. The table gives the candidate, the match, and where the matched route stops. I did not re-derive any of them.

| # | Candidate first lemma | Match on file | Where it stops |
|---|---|---|---|
| 1 | The cubic defect is a weighted sum of four thermal Renyi entropies: Phi_q(N) = (q - 1) * sum over k = 0..3 of q^(3-k) S_q(N; (qN)^k x N^(3-k)); bound the entropies | Renyi-2 form of the doubling defect and the seed as a chi-square mutual information of two time slices: row 839 (`gap-compress-opus.md`), listed at `gap-afield-a-max.md` L342 (F7) | An identity. It is the same statement. Data processing along the time chain gives the level ratios back |
| 2 | Sign of the coupling derivative: the thermal sum does not fall as beta grows (positive interaction measure) | (MONO-Delta), `gap-phys-seed.md` L195, L224, L351; (ANOM), row 931, `gap-direction-max.md` L197-L207 | Not proved; U(1) passes the non-strict form (`gap-direction-check-astra.md` L19). It also points the wrong way: it carries a seed down in beta, not up |
| 3 | Callan-Symanzik inequality for levels: no level falls faster than at rate K per unit of beta (Feynman-Hellmann on the transfer operator) | Theorem TR, (VIR_K), (LEV_K): row 708, `gap-mid-max.md` 4.2; (BETA)_C, `gap-glue-max.md` L281; kill test Proposition K2-TWIN, row 1927 (check 1929); first Wilson step of width 2^-73, row 1928 (check 1931) | The input (VIR-band) is open. ARGUED here: an operator inequality between the coupling derivative and the centred generator cannot hold, because it would force the vacuum to be an eigenvector of the coupling derivative; and bounds on absolute levels are extensive. So only the diagonal elements in eigenstates can be bounded, and no tool on file does that |
| 4 | Compactness: a seed at each limit point of the unit-scale data, with no rate, gives the uniform seed | Theorems CE and CR, row 1017 (check 1019), `gap-compact-rigidity-max.md` 3.3, 3.6 | Rigidity (LIOU) is open; Proposition NR: no rigidity on torus data alone. Every monotone on file is blind (row 1002) |
| 5 | A twisted small box has an isolated vacuum and a tree-level gap; carry it to large boxes | Route T, rows 842, 862; `gap-brainstorm-max.md` L482 (G7) | Section 2.2 Test B. The carry is adiabatic continuity, a conjecture |
| 6 | Centre-stabilised small circle, monopole gas, Gopfert-Mack | rows 1004, 1005 (`gap-measured-vectors-max.md` L120); `gap-mini-solve-av-opus.md` L54 | A different theory; the same carry |
| 7 | Sum the centre first; dual Z_2 gauge theory in a random SO(3) background | Identity CF, row 1927 (`gap-middle-solve-fable.md`) | Range below the Z_2 self-dual point 0.4407 |
| 8 | Correlation inequalities from the S^3 group structure (Ginibre, Dunlop) | `gap-band-tool-fable.md` (row 1832: Ginibre does not give the two-period sign); `gap-bridge-vectors-max.md` | No such inequality is known for the four-link plaquette form; U(1) has them and has no gap at weak coupling |
| 9 | Lee-Yang zeros in an added link field; multilinearity of the Wilson form in unit quaternions | `gap-afield-b-max.md` (Lee-Yang: 26 files) | No Lee-Yang property for four-body forms; the field must still be removed |
| 10 | Log-Sobolev by a multiscale Polchinski criterion | `gap-afield-a-max.md` (Bauerschmidt: 36 files) | No Gaussian reference for the Haar measure; curvature methods fail above beta = 17/9 (row 1812, check 1819) |
| 11 | Vortex free energy as a running coupling; a step function with no fixed point | Tomboulis and the critiques: row 1904 (`ladders/SU2.md` L79); row 1697 | Disputed in the literature; group-blind in the convergence papers; TWIN gives a fixed point for a one-well weight |
| 12 | A finite certificate for a seed at one order-one coupling | K3 of row 1924 (check 1925) | Stopped by size. My estimate (GUESSED): at beta = 1 the cubic pair 4^4, 8^4 needs the plaquette mean on two tori to about 10^-8, far below what Schwinger-Dyson enclosures give (S10 of the ledger) |

Reading of the table (ARGUED). Rows 1 to 4 are forms of the target or of its transport. Rows 5 and 6 move the difficulty into a continuity statement of the same strength. Rows 7 to 11 are group-blind or stop at strong coupling. Row 12 is the only one that reads numbers of the Wilson weight in the middle, and it is out of reach by size. This agrees with row 1924 as corrected by check 1925: three shapes survive (K1, K2, K3), and none has a proved first step.

## 4. What I did not find

- No proof of (PUR-io) or of (CUB-SEED).
- No refutation. Test A of 2.2 was the one concrete way I saw for the hypothesis to be false, and the calibration by first passage answers it (ARGUED).
- No proof that the consumer needs a different statement. Theorem CUB and the purity consumer ask for the same kind of fact (2.1), and no weaker fact that a perturbative box can supply feeds either one (Test B).
- No new mechanism. Each candidate I could state as a first lemma is on file (Section 3). I did not write a thirteenth restatement of the target ("equivalent is not progress").
- No computation was run. No numeric lock was taken.

## 5. Summary

**Verdict: NOT SOLVED. No band endpoint moved. This row adds no new mathematics.**

What is established here, with labels:

1. CITED, first-hand: the Lean statements of (CUB-SEED) and of the calibrated coupling (Section 1).
2. ARGUED: the consumer's hypothesis is not made unsatisfiable by the calibration (Test A). It rests on the open identification named in check 1932.
3. ARGUED from CITED facts: no box inside the account's range can feed either entry (Test B). So the target is the mass gap with the sharp scaling rate, at every late cutoff, and every route needs a non-perturbative input at order-one coupling.
4. CITED: twelve candidate first lemmas, each matched to a row, with the step where that row stops (Section 3).

What stays open: (PUR-io); (CUB-SEED) and its K-free form (EB-cub*); behind them (VIR-band) for route K2, (W-par-LF) and (CORE) for route K1, a seed certificate for route K3, and (LIOU) for the compactness route. On the cubic route also (WRAP-H) and (REP), which are port obligations.

For the lead (ARGUED):

1. The crux is the lattice form of the open mass-gap problem with its sharp rate. I found no statement between it and the proved band edges that a session can close. A further open "solve the crux" row will, on this evidence, return the same table.
2. The step that reads Wilson numbers in the middle is a computer-assisted one (row 12). Its honest unit of work is a tool, not a lane: a certified enclosure method for winding corrections on a pair of periodic boxes at one coupling above the present strong edge. Its first target should be stated as a number (which pair of boxes, which coupling, which precision) before any run.
3. If the owner wants a complete document soon, the consistent form is: existence (T0) proved, and the mass gap as a kernel-checked implication from the single inequality (CUB-SEED). That needs (WRAP-H), (REP) and (POS) only for the K-free form, not for the Lean implication itself.

Limits and slips. I read the files named in the log, not the whole library; the matches in Section 3 come from keyword searches and the lines cited, so a match shows that the idea is on file, not that I checked its proof. An early draft of the log carried a guessed time; it is corrected in place. The numbers in Test B (levels at order 1/side) are recalled physics and carry the label ARGUED.

Credits. The consumer, the release, the transfer operator and the account are the work of Ethan Sussman and Levent Alpoge, with Claude and Codex as authors of their text, built on Balaban's renormalisation group papers. Theorem CUB is row 1930 (Claude Fable 5.2), checked in row 1932 (gpt-6.2-astra). Theorem TWIN is row 1915 with check 1917. The other rows are credited in the table by number.

RESULT: NOT SOLVED; nothing proved, nothing refuted, no endpoint moved. Two tests that could have changed the target were run and did not (the calibration does not make the hypothesis unsatisfiable, ARGUED; no box inside the account's range can feed either entry, ARGUED from cited facts). Twelve candidate first lemmas were each matched to a row on file with its stopping step; none is new. Open as before: (PUR-io), (CUB-SEED) = (EB-cub*), with (VIR-band), (W-par-LF)/(CORE), a middle-band seed certificate and (LIOU) as the first unproved steps of the four known routes.
