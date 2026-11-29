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

## 2. The frame

### 2.1 What a tool must output

The band of this row is in the bare coupling at a fixed lattice: 0.50212 < beta < about 2.2, 4D SU(2) Wilson weight exp(-beta (1 - (1/2) tr U_p)). A tool "carries a proved, signed estimate" across it when, for each beta in the band, it gives one of:

- (O1) a seed: S(a; (r a)^3) below the threshold of Theorem SH for one a >= 3 (1/1650 at r = 2; 3/10 at r >= 24). Here 1 + S(a; B) = Tr T_B^a / lambda_0(B)^a (`gap-crux-restate.md` L174). Theorem S then gives the gap on every larger cube (KERNEL rows 1508, 1525).
- (O2) volume-uniform exponential clustering of local invariant functions, or a volume-uniform gap of a local dynamics, with explicit constants.

Both are statements at one fixed beta. Neither is a statement on the calibrated trajectory. A move of the strong edge is not a purity input by itself (ledger, section 2, head).

### 2.2 The band splits at a proved ceiling (CITED)

Proposition CA-FAIL (row 1072, `gap-bridge-exercise-opus.md` L337; checks 1074, 1075). Pin every spatial link of two adjacent time slices to 1. The temporal links between them are then the 3D O(4) model with coupling beta in the normalisation beta s.s'. Above the Frohlich-Simon-Spencer threshold 4 G_3 = 1.0109 it has long-range order. So no mixing statement that is uniform over all volumes and all pinned exteriors holds for beta > 1.0109 (believed threshold: the 3D O(4) critical coupling, about 0.94). The statement is group-blind.

So the band has two parts.

- **Band A: 0.502 < beta < about 0.94 (proved bound 1.0109).** Criteria with a supremum over exteriors of thin blocks are not refuted. The strong-edge rows of today (836 to 1854) are of this kind. They can move only inside band A.
- **Band B: about 0.94 < beta < 2.2.** Every criterion that takes a supremum over the exterior of an arbitrary finite set is false. A tool for band B is of another kind.

Remark FAT (ARGUED, mine; I found no line on file that states it). The proof of CA-FAIL uses a thin set (one layer of temporal links) whose exterior pins both adjacent slices. It does not refute strong mixing restricted to fat cubes (Martinelli-Olivieri regular volumes) with pinned exteriors. Reason: at the face of a fat cube the free normal links Phi(x), Phi(x + e_i) meet in a plaquette with one pinned link and one FREE interior link U_i(x + e_n). A gauge change at the interior sites sets Phi = 1 and leaves a field term (beta/2) tr U_i on the first tangential layer. No two normal links are coupled directly, so no 3D O(4) model appears. Whether restricted strong mixing on cubes holds on band B is open, and Theorem WELL (row 1753) shows that pinned cubes have second wells at large beta. This remark does not give a tool: the certificate for a fat cube is an integral over all its links with a supremum over the exterior, and no evaluator on file computes it (section 3, family F1).

### 2.3 Width of the band in scale (GUESSED: values recalled from the numerical literature, UNVERIFIED here)

String tension in lattice units: sigma a^2 is about -log(I_2/I_1) = 2.1 at beta = 0.5 (leading strong-coupling order) and about 0.2 at beta = 2.2 (recalled Creutz-ratio values). The ratio is about 10 in sigma, about 3.2 in length: **about 1.7 doublings of the lattice spacing**. The lightest mass at beta = 2.2 is about 1.6 per lattice unit (recalled), so the correlation length is below one lattice spacing on the whole band.

Meaning (ARGUED). The band is not a long renormalisation flow. It is one or two block steps of scale 2. On the whole band the theory is "short-ranged" in gauge-invariant terms. The tools stop for a different reason, which 2.4 names.

### 2.4 Why the three proved strong-side tools stop near 0.3 to 0.5 (ARGUED; each line cites its row)

All three are absolute-value methods. Each sums a positive price over combinatorial objects and needs (price) x (count) < 1.

| Tool | Object | Price per unit | Count | Stops |
|---|---|---|---|---|
| Block Dobrushin (rows 836-1854) | paths of links | chord price, at least (beta/4)(1 - abs(F)^2/24) (Lemma FLOOR, row 1858) | 18 neighbours per link, reduced by blocks | 0.502; ceiling 0.52 for the pin rule |
| LOOPEQ contraction (rows 1714, 1726) | loop deformations | b | deformations per link | 0.276; obstructions at b >= 1/4 (check 1747) |
| Polymer expansion (rows 701, 708) | surfaces | t = I_2/I_1 | surfaces per plaquette | below 1/18 |

The true decay is governed by the tube price: one time step maps invariant mean-zero functions with norm exactly t^4 (Lemma U4, row 1858). At beta = 2.2: t = 0.47 (lead GUIDE, row 1844), t^4 about 0.05. The 4D SU(2) strong-coupling series has its nearest singularity at abs(t) about 0.47 (row 1844, CITED there, source not opened). So the absolute methods stop at t about 0.125 and the truth extends to t about 0.47. The factor is 4 in t. It is lost to counting, not to physics.

A method that reaches t = 0.47 cannot be a norm-convergent sum around Haar. It must use positivity (a spectral or variational structure) or an expansion around a law that is not Haar.

### 2.5 The nearest false models are all first-order (CITED: rows 1838, 1844, values verified there by the readers)

| Model | Fails at | Kind |
|---|---|---|
| 4D compact U(1), Wilson | beta = 1.0111 | bulk transition (weakly first order) |
| 5D SU(2), Wilson | beta about 1.64 | bulk first order |
| K7: 4D SU(2) mixed fundamental-adjoint | first-order line; end point near (beta_F, beta_A) = (1.5, 0.9), recalled | coexistence; purity at most about 1/2 |
| 4D SU(2), Wilson | none; crossover peak 2.23 | the shadow of the K7 end point |

So on band B the competitor is not a long correlation length. It is coexistence of a strong-coupling-like and a weak-coupling-like phase, each with a correlation length of order one. A tool for band B must show that the Wilson axis beta_A = 0 has one phase. It must lose its margin as beta_A rises to the K7 line, and it must fail for U(1) at 1.011 and for 5D at 1.64.

### 2.6 Requirements for a band B tool (ARGUED from 2.2 to 2.5 and from row 1326)

- (B1) No supremum over the exterior of a thin set (CA-FAIL).
- (B2) Priced on invariant channels (tubes, t^4), not on link paths (Lemma FLOOR, Lemma U4).
- (B3) Its evaluator reads the Wilson law itself ("in-law") and is neither exact contraction (Lemma DIM, row 1326: at least 2^(2 abs(slice) + 1)) nor a certificate on a patch smaller than a seed box (Theorem O with Remark OS, rows 760, 1326).
- (B4) It reads the distance to coexistence: it fails on the K7 line, for U(1) at 1.011 and in 5D at 1.64.

Status: step 2 done.
