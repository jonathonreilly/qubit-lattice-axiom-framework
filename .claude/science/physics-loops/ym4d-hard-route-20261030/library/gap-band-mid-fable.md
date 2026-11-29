lead: anthropic/claude-fable-5-2/high mac-mini-worker
lease_until: 2026-11-30T06:50:27Z

# Mid-band tool for 4D SU(2), beta about 0.5 to 2.2 (FINISH row 1867)

Started 2026-11-29T18:50:27Z (date -u). Worker pinned at commit 4c745a15e. Direction row: no endpoint is claimed to move here unless a section says so.

Labels: PROVED (argument written here), CITED (exact reference; UNVERIFIED if I did not re-read the source), ARGUED, GUESSED.

## Plan

1. Repo search: what is on file for each tool family the brief names (sections 3 of rows 1832, 1838, 1844, 1854, 1858; open-core).
2. Fix what "carry a proved, signed estimate" must mean in the band (the statement a tool must output, and the three tests: U(1) twin, 5D, K7).
3. Range over tool families; one short verdict each, with the first failing step.
4. Best candidate: first lemma with quantifiers and constants; U(1) twin; 5D and K7 readings; cheapest kill test.
5. RESULT line.

Status: file created; step 1 next.

## 1. Repo search (what is on file for each tool family of the brief)

Method: `grep -l -i -F` over `library/*.md` and `parts/*.md`, then the RESULT text of the rows named. Every family the brief names is on file. No family is new. Counts are files that contain the term.

| Family (brief) | On file (rows, anchors) | Where it stopped |
|---|---|---|
| Local block (Dobrushin-type) criteria | rows 836, 1840, 1843, 1845, 1852, 1854 (checks 841, 1848, 1853, 1865, 1871); Lemma FLOOR row 1858 | edge 0.50212; pin-rule ceiling 0.52 |
| The same with any worst-case exterior | **Proposition CA-FAIL** (row 1072, `gap-bridge-exercise-opus.md` L337; checks 1074, 1075); Proposition TB2 (`gap-compress-opus.md` RESULT) | CITED: no boundary-uniform mixing above beta = 4 G_3, about 1.0109 (a pinned slab is an ordered 3D O(4) model, Frohlich-Simon-Spencer) |
| Typical (annealed) exterior | row 845 Theorem AG (check 852); row 1858 (DEC) | path-sum form open, no supplier |
| Multiscale chain with a running coupling | row 1751 (groups R, W, O, IR; (IR-X)); row 1832 tool T3 | no block step at order one; (G-k) open (row 1812, check 1819) |
| Migdal-Kadanoff, Tomboulis | row 1025 (`gap-cr-tomboulis-max.md`); 133 files name Tomboulis | group-blind; interpolation step unproved |
| Reflection positivity, chessboard | 187 files; ORD-S, CB-S (row 1787, check 1811); SHEET (row 1801, check 1806) | bounds rare events and means; gives no decay |
| Loop equations, positivity certificates | LOOPEQ rows 1714, 1726 (checks 1725, 1747); ISO-SD row 1787 (KERNEL row 1815); KL-WALL; rows 1835, 1851 (BG-SD-FLOW dead for the straight pin) | absolute contraction ends at 0.276; duals cannot bound Y_out(0+) |
| Certified finite-volume computation | row 1326 `gap-verified-compute-sizing-fable.md` (Lemma DIM: exact contraction costs at least 2^(2 abs(slice) + 1); Theorem O with Remark OS: a local loop-equation certificate needs a patch as large as a seed box) | cost; decision NO for the trajectory |
| Computer-assisted fixed point | 7 files name Koch (`gap-rg-step-sizing-astra62.md`, `gap-dim-carry-fable.md`); hierarchical flow is group-blind (`parts/gap.md` L237) | no contraction known for the full lattice map |
| Finite-size criterion with no exterior | **Theorem S, SH, Corollary S3'** (`gap-crux-restate.md` L174-L217; KERNEL rows 1508, 1525) | exists and is kernel-checked; needs one seed |
| Entropy, compression, SDPI | row `gap-compress-opus.md` (Proposition Q: squared-SDPI gains over Dobrushin are false on lattices) | restates the seed |
| Knabe form, Witten Laplacian, Bakry-Emery | rows 750, 818, 1812; 17 files name the Witten Laplacian | curvature fails above 17/9; forest gauge fails at 1/3 |
| Centre (Z_2) split, Mack-Petkova, Frohlich | 48 + 32 files; area law row 825 (beta < 2/3) | bounds charged loops only |

Consequence (ARGUED). The row is a direction row on a field where every named family has a file. Its use is to say which family can still move, and with which first lemma. Section 2 fixes the frame. Section 3 gives one verdict per family. Section 4 gives the candidate.

Status: step 1 done 2026-11-29T18:58:14Z (date -u).
