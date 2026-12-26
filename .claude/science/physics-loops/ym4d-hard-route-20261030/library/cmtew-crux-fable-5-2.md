lead: anthropic/claude-fable-5-2/max mac-mini-worker
lease_until: 2026-12-11T15:20Z

# cmtew-crux-fable (FINISH row 2431): the SU(2) seed E(r) at one physical side

Provenance: claude-fable-5-2, effort max as launched, Mac mini worker, checkout pinned at commit 99205d5e8, started 2026-12-11T03:20Z (date -u). Not an audit. Research-stage working state; no status is granted by this file.

Brief: `ym4d-cmtew-crux-fable/prompt.txt` (Phase W Opus member's order-2 crux run, verbatim). Scripts and data: `ym4d-cmtew-crux-fable/`.

Labels used below: PROVED (complete written proof in this file), CHECKED (by whom), ARGUED, GUESSED, CITED (file and line). A floating-point computation is a guide, never a proof step.

Constraints observed: no subagents; no downloads (lead's footer); committee folders and `library/cmtew-crux-carbon*.md` not read; nothing committed or pushed.

## 0. Log of steps

Steps 0 and 1 are logged here. Each later step is logged in place, on a line "- Step n" just before the text it produced. Steps 7, 9 and 10 corrected earlier sections in place; the corrections are named there.

- Step 0 (03:20Z): read GOAL.md, the head of FINISH.md, queue row 2431 and the brief. Output file created. Memory free 78 percent.

- Step 1 (03:44Z): read the October reading (`library/prior/october-readable-read-2026-12-11.md`, CITED, unchecked): it supplies no finite-volume spectral, two-volume or twist estimate. Read the propagation proof (row 2080, `library/gap-phi-engine-astra62.md` L31-L75). Ran a keyword census of the record before choosing a mechanism (rule 0a): every standard mechanism I listed has rows on file (counts of FINISH rows naming it): Chatterjee's strong-mass-gap mechanism (52), Dobrushin-Shlosman (24), Tomboulis-Yaffe (18), Durhuus-Frohlich (10), lattice bootstrap (16), step scaling (9), pinned-cell stiffness (rows 1007-1016), Hellinger / mutual information / Renyi forms (13 / 5 / 13), half-slab forms (6). So none of these is offered below as new.

## 1. Orientation (kinematics only; nothing in this section is progress)

Notation. F(x) = log Z(x) for a 4-torus with integer periods x = (x_1..x_4) at one coupling; Phi_2(D) = 16 F(D,D,D,D) - F(2D,2D,2D,2D). For a transverse box B and time t, Z(t, B) = Tr T_B^t with T_B positive and trace class (CITED: row 2080 note L41; rows 1930/1932).

(1.1) Fold form, CITED (row 2325 (A)); re-derived here by telescoping: Phi_2 = 8 l_0 + 4 l_1 + 2 l_2 + l_3, l_j = 2 F(D, B_j) - F(2D, B_j) = -log(purity of T_j^D / Tr T_j^D), B_j = (2D)^j D^(3-j).

(1.2) One-box form. With f(D) = F(D^4)/D^4 and f_inf its limit along doublings, P(D) := D^4 (f(D) - f_inf) = sum_{m>=0} 16^-(m+1) Phi_2(2^m D), so Phi_2(D)/16 <= P(D) and Phi_2(D) = 16 P(D) - P(2D) <= 16 P(D). PROVED (telescoping; Phi_2 >= 0 by reflection positivity). The seed is, up to the factor 16, the statement that the finite-size free energy of one cubic torus is at most 1/1600.

(1.3) Coupling-integral form. d/d beta Phi_2(D; beta) = 96 D^4 (E_D(beta) - E_2D(beta)), E_L = mean of Re tr U_p / 2 over the L^4 torus. PROVED (differentiate; 6 L^4 plaquettes). So the seed at (D, beta) is a bound on the finite-size shift of the mean plaquette on the same lattice, integrated over all smaller couplings down to the Kotecky-Preiss range. On file in substance: row 2080's open estimate (9) is of this kind.

(1.4) Antipodal-slice form (D even). Let nu be the law of one time slice of the periodic D x B torus and nu(.|U) the conditional law of the slice at time D/2 given the slice U at time 0. Then purity_D(B) = E_{U,U' iid nu} [ BC(nu(.|U), nu(.|U'))^2 ], BC the Hellinger affinity. PROVED: with f_U(V) = T^(D/2)(U,V) >= 0, T^D(U,U') = <f_U, f_U'> and T^D(U,U) = |f_U|^2, and f_U^2/|f_U|^2 is the density of nu(.|U). Hence l <= E KL(nu(.|U) || nu(.|U')) and 1 - purity <= 4 TV(Law(U_0, U_{D/2}), nu x nu). The record has Hellinger and conditional-law forms (rows 1147-1611, 1843); I claim nothing new here.

Reading of the brief against these forms: every form asks for the same object, the collective low-energy weight at one physical side. I found no kinematic identity that lowers it.

- Step 2 (04:04Z, date -u): choice of method, after the census. I found no mechanism for the core that the record has not tried (details in Section 5). I therefore attack what can be proved: the entrance threshold of the one-cube seed. Result of this step: Theorem OF below. (Corrected at Step 7: my first draft of this section said that reading one cube was new. It is not; see 2.0.) Falsifier criteria are in 2.3 and were written before any run.

## 2. Theorem OF: a sharper one-cube entrance (PROVED by hand; Lean check in Section 3)

### 2.0 Relation to the record (written at Step 7, 04:34Z, after a second search; it corrects my first draft)

Reading the seed on ONE cube is on file. I found this only after proving Theorem OF, by grepping the phrase "one cube" in FINISH.md; my first greps ("one fold", "last fold", "largest box") missed it.

- Row 697, Theorem S (`library/gap-crux-restate.md` L170-L207; Lean `lean/gapchain/GapChain/TheoremS.lean` L534-L659, `wilson_theoremS` in `Assembly.lean`): with s(n) = S(n; (2n)^3), the excited trace of the cube (2n)^3 at time n, s(2n) <= ((1 + s(n))^64 - 1)^2 <= 5041 s(n)^2; the seed is s(N) < 1/5041.
- Rows 705/707 (`library/gap-seed-shape.md`, checked by Claude Opus 5.5 in `gap-seed-shape-check.md`): Theorem D-shape (a) reads the seed as Phi_B(a) = 2 F(a, B) - F(2a, B), which is my fold l_3 for B = (2a)^3; the table of 1.5 gives the proved thresholds on S(a; b^3): 1/1650 at b/a = 2, 1/100 at 3, 1/25 at 4, 1/10 at 6; item 3.6 is OPEN: "between 1/1650 and 1 at r = 2 nothing is known".
- Rows 1592/1594 (`library/gap-purity-bootstrap-compare-astra62.md` L21-L31 and L66-L107): Tarun Grover's purity bootstrap (arXiv:2611.07400). His cross-direction identity S(L, 2b) T(L, b)^2 = S(L, b)^2 T(2L, b) for the spatial and time purity ratios is the identity (C) of 2.2 in ratio form, and his step "T <= 1 gives a lower bound on S(L, 2b)" is (C'). His hypothesis is four staggered ratios, each at least 449/450 (all four folds); the note also proves the equivalence with the one-cube seed after a bounded change of side. I found this passage at Step 10, after Step 7.
- Row 2080 (checked by row 2206; kernel rows 2344/2348): Phi_2(D) <= 1/100 gives Phi_2(2D) <= 70 Phi_2(D)^2.

What Theorem OF adds to these, exactly: at the shape b/a = 2 the proved threshold on Phi_B(a) rises from log(1 + 1/1650) = 6.05 x 10^-4 to 1/100, so on the excited trace from 1/1650 to 1/200; the step constant is 37 on Phi_B (about 149 on the trace, against 5041 and 1479); and the conclusion lands in row 2080's entrance at the doubled side with an explicit constant. The means: Grover's identity (C) gives a factor 2 for each spatial doubling of a drop, where Lemma E / Proposition B3 of the record raise 1 + S to the power 4; I use it so that each intermediate drop is bounded by a last fold and by drops at the doubled shape, so that the hypothesis is on the last folds only (one number on a cube), where Grover's theorem and row 2080 read all four folds. This is a partial answer to the OPEN item 3.6 of `gap-seed-shape.md` at r = 2. It is a constant, not a change of kind.

### 2.1 Statement

Setting (CITED: `ym4d-cmteu-kernel-seed/GapChain/SeedContraction.lean` L186-L214, structure `FourAxis`; row 2344, checked by row 2348). G(a, x, y, z) is a real function of four integer periods, all at least 3, with two properties along each of the four axes i:

- (n_i) the drop along axis i is non-negative: 2 G(p) - G(D_i p) >= 0, where D_i doubles period i;
- (c_i) Step S: if z := 2 G(p) - G(D_i p) <= 1/12 then 2 G(D_i p) - G(D_i D_i p) <= (11/20) z^2.

For Wilson, G = log of the partition function of the rectangular torus, and (n_i), (c_i) are `TorusData.fourAxis` (same file, L341). No symmetry of G under permutations of the periods is used in the abstract statement.

Fix a base shape p = (a, x, y, z), all periods >= 3. Write 2p = (2a, 2x, 2y, 2z). The four last folds at p are

  l_0 = 2 G(a, 2x, 2y, 2z) - G(2p),  l_1 = 2 G(2a, x, 2y, 2z) - G(2p),
  l_2 = 2 G(2a, 2x, y, 2z) - G(2p),  l_3 = 2 G(2a, 2x, 2y, z) - G(2p).

**Theorem OF.** If l_i <= l <= 1/100 for i = 0..3, then

  A(2p) := 16 G(2p) - G(4p) <= 68 l^2 <= 17/2500 < 1/100,

and the last fold of the doubled shape along axis 3 obeys 2 G(4a, 4x, 4y, 2z) - G(4p) <= 37 l^2.

**Corollary OF-cube (Wilson, any beta >= 0, integer D >= 3).** On cubes the four last folds are equal by symmetry, to l_3(D) = 2 F(D, 2D, 2D, 2D) - F(2D, 2D, 2D, 2D), the j = 3 term of the fold form (1.1). So

  l_3(D) <= 1/100  implies  Phi_2(2D) <= 68 l_3(D)^2 <= 1/100  and  l_3(2D) <= 37 l_3(D)^2.

Since log(1 + theta_3(D)) <= l_3(D) <= 2 log(1 + theta_3(D)) (CITED: row 2325 (A)), it is enough that the full excited trace of the ONE spatial cube (2D)^3 at the ONE time D obeys theta_3(D) = Tr (T_{(2D)^3}/lambda_0)^D - 1 <= 1/200 (kernel: `entrance_of_seed`, 3c).

**Consumer.** E_1(r): "l_3(D; beta) <= 1/100 at a side D with 3 <= D <= r/(2a), on the cutoffs the family requires" implies E(r) at the side 2D <= r/a. So every consumer of E(r) (rows 2245, 2344) reads E_1(r) unchanged. Conversely E(r) at side D gives l_3(D) <= Phi_2(D) <= 1/100, which is E_1(2r). So E_1 and E are equivalent up to one doubling of r. Both entrances on file are contained in E_1 at the same side: Phi_2(D) <= 1/100 gives l_3(D) <= 1/100, and S(D; (2D)^3) < 1/5041 or <= 1/1650 gives l_3(D) <= 2 log(1 + 1/1650) < 1/100. This is a weaker constant at one shape, NOT progress on the core: the open input is the same low-energy weight on the cube (2D)^3 at time D.

### 2.2 Proof

All shapes below have periods >= 3. Write d_i(q) = 2 G(q) - G(D_i q) >= 0 for the drop along axis i at shape q.

Identity (C), for i != j and any q: d_i(D_j q) = 2 d_i(q) + d_j(D_i q) - 2 d_j(q). Proof: both d_i(D_j q) - 2 d_i(q) and d_j(D_i q) - 2 d_j(q) equal 2 G(D_i q) + 2 G(D_j q) - 4 G(q) - G(D_i D_j q). Since d_j(q) >= 0, (C) gives

  (C') d_i(D_j q) <= 2 d_i(q) + d_j(D_i q).

Put e_0 = d_0(2p), e_1 = d_1(D_0 2p), e_2 = d_2(D_1 D_0 2p), e_3 = d_3(D_2 D_1 D_0 2p). Telescoping gives A(2p) = 8 e_0 + 4 e_1 + 2 e_2 + e_3.

- e_0. The drop along axis 0 at (a, 2x, 2y, 2z) is l_0 <= 1/12, so (c_0) gives e_0 <= (11/20) l_0^2.
- e_1. Let b_1 = d_1(4a, x, 2y, 2z). With q = (2a, x, 2y, 2z): d_1(q) = l_1 and d_0(D_1 q) = d_0(2p) = e_0, so (C') gives b_1 <= 2 l_1 + e_0. If b_1 <= 1/12, (c_1) at (4a, x, 2y, 2z) gives e_1 <= (11/20) b_1^2.
- e_2. Let b_2 = d_2(4a, 4x, y, 2z). With q = (2a, 2x, y, 2z): d_2(q) = l_2, d_0(D_2 q) = e_0, so d_2(4a, 2x, y, 2z) <= 2 l_2 + e_0. With q' = (4a, 2x, y, 2z): d_1(D_2 q') = d_1(4a, 2x, 2y, 2z) = e_1, so b_2 = d_2(D_1 q') <= 2 (2 l_2 + e_0) + e_1. If b_2 <= 1/12, (c_2) gives e_2 <= (11/20) b_2^2.
- e_3. Let b_3 = d_3(4a, 4x, 4y, z). Three uses of (C'), doubling axes 0, 1, 2 in turn from q = (2a, 2x, 2y, z) with d_3(q) = l_3: b_3 <= 8 l_3 + 4 e_0 + 2 e_1 + e_2. If b_3 <= 1/12, (c_3) gives e_3 <= (11/20) b_3^2.

Numbers, with 0 <= l_i <= l <= 1/100 (so l^2 <= l/100): e_0 <= 0.55 l^2; b_1 <= 2.0055 l, e_1 <= 2.2122 l^2; b_2 <= 4 l + 3.3122 l^2 <= 4.0332 l, e_2 <= 8.9465 l^2; b_3 <= 8 l + 15.571 l^2 <= 8.1558 l <= 0.0816 < 1/12, e_3 <= 36.584 l^2. Each b_k is below 1/12, so each use of Step S is admitted. Sum: 8 (0.55) + 4 (2.2122) + 2 (8.9465) + 36.584 = 67.726, so A(2p) <= 68 l^2. The last fold of 2p along axis 3 is d_3(4a, 4x, 4y, 2z) = e_3 <= 37 l^2. QED

Remarks. (i) The proof of row 2080 bounds each b_k by the full defect of an intermediate shape, through A(D_i q) = 2 A(q) - 16 d_i(q) + d_i(2q). Theorem OF bounds b_k by the last folds only, through (C), which is Grover's cross-direction identity (2.0). The inputs are the same two (non-negativity and Step S); the output constant is the same 66-70. (ii) No other single fold works by this argument: the j = 0 fold does not bound the j = 1 fold at the same side (a box (2D, D, D) with N degenerate ground states gives l_1 = log N at any l_0; this is consistent with (n_i), (c_i)). ARGUED, not needed below. (iii) Novelty: see 2.0. On file: the one-cube reading and the free-energy form of the fold (rows 697, 705/707), and the identity (C) with (C') (Grover, as read in row 1592). Not found: the chain of 2.2 with the hypothesis on the last folds only, and the resulting threshold 1/100 on Phi_B at b/a = 2 (greps of FINISH.md and `library/*.md` for "one cube", "1/1650", "Phi_B", "last fold", "last ratio"; `library/open-core.md` has no match, it is the ultraviolet core). I did not read every file, and I did not read Grover's paper itself (no downloads in this run), only the record's reading of it. GUIDE (floating point, `ym4d-cmtew-crux-fable/guide_sizes.py`, log beside it): in the one-particle model of `gap-seed-shape.md` Section 5 at the shape b = 2a, my script reproduces the record's entries (m a, m b) = (11.7, 23.4) at S = 1/5041 and (10.4, 20.8) at S = 1/1650, and gives (7.95, 15.9) for the entrance Phi_B(a) = 1/100 of Theorem OF (S = 0.0050 there). By the rate filter alone the numbers are (5.3, 10.6) against (7.4, 14.8). So in that model the largest side of the tori that carry the seed falls from about 20.8 to about 15.9 correlation lengths; the smallest unproved entry in the record's table was 16.9.

### 2.3 Falsifier (criteria written before the run)

Mechanism under test: Theorem OF as an implication from (n_i), (c_i). Test: on exactly computable families that satisfy (n_i), (c_i) with all multiplicities (sums of exponentials with integer multiplicities in every direction), compute l_3 and A(2p) in high-precision arithmetic and compare. Families: (F1) G = log(1 + sum_k m_k y_k^(a x y z)), integer m_k >= 1, 0 < y_k < 1 (volume-law excited weights: the exact two-dimensional gauge model and decoupled spectators are of this kind); (F2) independent binary planes, the record's screen model of row 2080: G = sum over the six plane orientations of (product of the two other periods) times log(1 + t^(product of the two periods of the plane)). FAIL criterion: any sample with max_i l_i <= 1/100 and A(2p) > 68 max_i l_i^2, or e_3 > 37 l^2. A failure means the proof has an error (K2). A pass is a guide only; the Lean check of Section 3 is the proof record.

### 2.4 Falsifier result (run between Step 2, 04:04Z, and Step 3, 04:13Z; guide only)

Script `ym4d-cmtew-crux-fable/of_falsifier.py`, log `of_falsifier.log` (numeric lock held; 212 s; one thread). Part A, exact families in 60-digit arithmetic: 3663 samples with l <= 1/100, 0 failures, largest A(2p)/l^2 = 4.04. Part B, constrained maximization over abstract values of G on the 81 shapes {1,2,4}^4 times p, under non-negativity of every drop and the four uses of Step S of the proof: largest feasible A(2p)/l^2 = 67.724685, against 67.7246 from the proof's chain at l = 1/100. VERDICT PASS. Reading: no counterexample; within the hypotheses the proof uses, the constant 68 cannot be lowered below 67.72 (the optimizer attains the chain). What it does not show: anything about Wilson fields; the abstract class is much larger than the Wilson family.

- Step 3 (04:13Z, date -u): Lean check of Theorem OF.

## 3. Lean check of Theorem OF

File `ym4d-cmtew-crux-fable/GapChain/OneFold.lean` (final SHA-256 53521b0e2f07cfe0c333701ce44c7de2bbe8c3de6078262c516f2710b3c02b2a, compiled 05:03Z; it was compiled four times in this run: first at Step 3 with the eight theorems of 2.2; then with a prior-work header; then with three added theorems, see 3c; the last compile removed one unused hypothesis that had raised a linter warning. Every compile had exit code 0. The proofs of the first eight theorems did not change after Step 3). It imports the record's `GapChain.SeedContraction` (row 2344) and through it `CubicDefect` (row 1930) and `TheoremS` (lane `lean/gapchain`). Compiled on the Mac mini inside the built Sussman-Alpoge release (`lake env lean`, toolchain leanprover/lean4:v4.33.1, the release's own; not 4.36.0), from a scratch copy of the four sources, in import order, each exit code 0, no `sorry`, no `native_decide`, no warning lines; the logs with the axiom lines and the build script are in `ym4d-cmtew-crux-fable/lean-logs/`, with a replay recipe in `ym4d-cmtew-crux-fable/README.md`. `#print axioms` output, verbatim:

```
'GapChain.lastFold_arith' depends on axioms: [propext, Classical.choice, Quot.sound]
'GapChain.sector_chain_arith' depends on axioms: [propext, Classical.choice, Quot.sound]
'GapChain.FourAxis.contract_lastFold' depends on axioms: [propext, Classical.choice, Quot.sound]
'GapChain.FourAxis.lastFold_le' depends on axioms: [propext, Classical.choice, Quot.sound]
'GapChain.TorusData.fold_nonneg' depends on axioms: [propext, Classical.choice, Quot.sound]
'GapChain.TorusData.fold_le_phi' depends on axioms: [propext, Classical.choice, Quot.sound]
'GapChain.TorusData.phi_double_of_fold' depends on axioms: [propext, Classical.choice, Quot.sound]
'GapChain.TorusData.fold_iter' depends on axioms: [propext, Classical.choice, Quot.sound]
'GapChain.TorusData.phi_of_fold' depends on axioms: [propext, Classical.choice, Quot.sound]
'GapChain.TorusData.fold_le_two_log_seed' depends on axioms: [propext, Classical.choice, Quot.sound]
'GapChain.TorusData.phi_of_seed' depends on axioms: [propext, Classical.choice, Quot.sound]
```

(This block is the log of the final compile; the three lines `sector_chain_arith`, `fold_le_two_log_seed`, `phi_of_seed` were added at Step 9 and are described in 3c.)

What the kernel checked, exactly (rule 13 (e)):

- `lastFold_arith`: the real-number arithmetic of 2.2.
- `FourAxis.contract_lastFold`: Theorem OF for every G with the structure `FourAxis` and every base shape with periods >= 3.
- `FourAxis.lastFold_le`: the last fold along the last axis is at most A(p).
- For every abstract `TorusData T` (the hypotheses of `TheoremS.lean`: spectra with multiplicities, the crossing identity, log-convexity, a bulk lower bound) and `T.fold n := 2 T.G n (2n) (2n) (2n) - T.G (2n) (2n) (2n) (2n)`: `fold_nonneg`; `fold_le_phi` (fold n <= phi n); `phi_double_of_fold` (fold n <= l <= 1/100 gives phi (2n) <= 68 l^2 and fold (2n) <= 37 l^2); `fold_iter` (fold (2^k D) <= (37/100)^(2^k)/37); `phi_of_fold` (fold D <= 1/100 gives phi (2D) <= 1/100).

Not yet in the kernel at this step: the Wilson instance of `fold` as two partition functions, and the statement on the Sussman-Alpoge family. Section 3b adds them if the build succeeds.

- Step 4 (04:19Z, date -u): Lean check of the Wilson and family forms of Theorem OF.

### 3b. Wilson SU(2) and the Sussman-Alpoge family (Lean kernel)

File `ym4d-cmtew-crux-fable/GapChain/OneFoldSA.lean` (final SHA-256 ae2700f46f2dc5f587ff2a7ebed0dd8391a7fd477043a80006684e68661c3b09, compiled 05:05Z; the version of Step 4 had SHA-256 39d28b5c...491d6 and lacked only `entrance_of_seed`, see 3c). Imports: the lane's `Assembly` (Wilson torus data, rows 1506-1509), the record's `SeedStatement` (row 2344: `Phi2`, `entranceSet`, `SeedSA`) and `OneFold`. Compiled in the same way (toolchain v4.33.1, the release build), after `LemmaM1, SequenceLemma, Wilson, Transfer, Trace, Periodic, Assembly, Stage0, SeedStatement` from byte-identical scratch copies of the lane sources (`cmp` clean); every exit code 0; peak resident memory 7.9 GB at `Stage0`; numeric lock held. `#print axioms`, verbatim:

```
'GapChain.KernelSeed.cubeWeight_eq' depends on axioms: [propext, Classical.choice, Quot.sound]
'GapChain.KernelSeed.phi_eq_Phi2'' depends on axioms: [propext, Classical.choice, Quot.sound]
'GapChain.KernelSeed.fold_eq_Fold' depends on axioms: [propext, Classical.choice, Quot.sound]
'GapChain.KernelSeed.entrance_of_fold' depends on axioms: [propext, Classical.choice, Quot.sound]
'GapChain.KernelSeed.entrance_of_seed' depends on axioms: [propext, Classical.choice, Quot.sound]
'GapChain.KernelSeed.Phi2_double_of_Fold' depends on axioms: [propext, Classical.choice, Quot.sound]
'GapChain.KernelSeed.Fold_le_Phi2' depends on axioms: [propext, Classical.choice, Quot.sound]
'GapChain.KernelSeed.Fold_nonneg' depends on axioms: [propext, Classical.choice, Quot.sound]
'GapChain.KernelSeed.seedSA_of_oneFold' depends on axioms: [propext, Classical.choice, Quot.sound]
'GapChain.KernelSeed.oneFold_of_seedSA' depends on axioms: [propext, Classical.choice, Quot.sound]
```

What the kernel checked, exactly:

- `Fold beta D := 2 log Z(D x (2D)^3) - log Z((2D)^4)`, with Z = `Wilson.partition` (the untwisted SU(2) Wilson partition function of row 2344's statement file), time period D, the three spatial periods 2D.
- `entrance_of_fold`: for beta > 0 and D >= 3, `Fold beta D <= 1/100` gives `Phi2 beta (2D) <= 1/100`.
- `Phi2_double_of_Fold`: `Fold beta D <= l <= 1/100` gives `Phi2 beta (2D) <= 68 l^2` and `Fold beta (2D) <= 37 l^2`.
- `Fold_le_Phi2`, `Fold_nonneg`: `0 <= Fold beta D <= Phi2 beta D`.
- `OneFoldSA L M g0 r`: the set of k with `Fold (betaAt L M k g0) (r L^k) <= 1/100` is infinite. `seedSA_of_oneFold`: if at all late cutoffs `betaAt > 0` and `r L^k >= 3`, then `OneFoldSA L M g0 r` gives `SeedSA L M g0 (2r)`. `oneFold_of_seedSA`: under the same late condition `SeedSA L M g0 r` gives `OneFoldSA L M g0 r`.

Notes. (i) The late condition is supplied where row 2344's consumer is used: in `su2_fixed_observable_gap_of_seed` the roots clause gives `betaAt > 0` at late cutoffs and `r >= 1`, `L >= 3`, `k >= 1` give the side (CITED: `ym4d-cmteu-kernel-seed/GapChain/SeedConsumer.lean` L133-L166). So `OneFoldSA L M g0 r` gives the witnesses, the gap at `gapRate (2^16 r)` and the unique vacuum. At Step 4 this composition was not compiled; it is now a kernel statement, see 3c. (ii) The lane file `Stage0.lean` has four declarations that use `sorry` (known; row 1669 names one). None of the statements above depends on them: the axiom lists contain no `sorryAx`. (iii) Toolchain 4.33.1, not 4.36.0: the release build is the only place where the Wilson modules compile on this machine.

### 3c. End to end on the family, and the trace form (Lean kernel; Step 9)

File `ym4d-cmtew-crux-fable/GapChain/OneFoldGap.lean` (SHA-256 42b20166b85f4fc1c88292dbba06c8dfd42670629683e5b617b1a1cc692cefa4). It imports the record's `SeedConsumer` (row 2344) and `OneFoldSA`. Build: the record's consumer chain `Stage2, Stage3, Stage3b, Stage4, Final, Purity, PurIo, Offset, CubicSeed, SeedConsumer` from byte-identical scratch copies of the lane sources (`cmp` clean), 04:42Z to 04:59Z, every exit code 0, peak resident memory 7.8 GB; then `OneFoldGap`, exit code 0; then, after the last edits, `OneFold`, `OneFoldSA`, `OneFoldGap` again, 05:03Z to 05:07Z, every exit code 0, no warning, no `sorry`. Scripts and outputs: `ym4d-cmtew-crux-fable/lean-logs/build_consumer_chain.sh`, `.out`, `rebuild_three.sh`. `#print axioms`, verbatim:

```
'GapChain.KernelSeed.su2_fixed_observable_gap_of_oneFold' depends on axioms: [propext, Classical.choice, Quot.sound]
```

What the kernel checked, exactly:

- `su2_fixed_observable_gap_of_oneFold`: `FixedObservableLimit (fun L M g0 => for all r >= 1, OneFoldSA L M g0 r -> there are K v nu S X2 X4 with (K j in foldSet L M g0 r for all j) and FixedObservableWitnesses L M g0 K v nu S X2 X4 and HasMassGap (centredOf S) (gapRate (2^15 * (2 * r))) and HasUniqueVacuum (centredOf S))`. This is row 2344's `su2_fixed_observable_gap_of_seed` with the hypothesis `SeedSA` replaced by the one-fold seed and the side doubled. Its proof is row 2344's proof with one inserted step (`entrance_of_fold`). Its scope is that of row 2344: the selected volume-first scalar hierarchy only (row 2334).
- `TorusData.fold_le_two_log_seed`: fold n <= 2 log(1 + seed n), with `seed n` the excited trace of the cube (2n)^3 at time n (`TheoremS.lean` L534, the variable of Theorem S).
- `TorusData.phi_of_seed` and, for Wilson SU(2), `entrance_of_seed`: seed D <= 1/200 gives phi (2D) <= 1/100, respectively `Phi2 beta (2D) <= 1/100`. Theorem S itself reads seed < 1/5041.
- `sector_chain_arith`: the real arithmetic of Corollary 4.2 (four doublings with a' <= a^2 and s' <= (s (1 + a))^2 from a <= 1/2, s <= 1/3 give (1 + a)(1 + s) <= 201/200). Only arithmetic: the spectral input of Corollary 4.2 is not in Lean.

- Step 5 (04:23Z, date -u): what the core is after Theorem OF.

## 4. The core on one torus (statements; the two inputs are OPEN)

Fix D >= 3 and the torus X_D = D x (2D)^3 (time D, spatial cube B = (2D)^3), at one coupling beta > 0. T is the transfer operator of B, lambda_0 its top eigenvalue.

- (N_D) neutral part: theta^neu(D) = Tr(P_0 T^D)/lambda_0^D - 1, the excited trace of the electrically neutral sector of B at time D, all multiplicities.
- (T_D) electric part: z_1 = Z^v(X_D)/Z(X_D) for ONE 't Hooft twist v, in the plane spanned by the time axis and one spatial axis.

**Corollary 4.1 (PROVED from Theorem OF and two cited identities).** If theta^neu(D) <= 1/500 and 1 - z_1 <= 1/1000, then theta_3(D) <= 1/200, l_3(D) <= 1/100, Phi_2(2D) <= 1/100. So (N_D) and (T_D) at one side D <= r/(2a), on the cutoffs the family requires, give E(r).

Proof. (a) CITED: `library/cmtev-crux-gpt-6.2-astra.md` L266-L271 (row 2417, checked by row 2420): with z_v = Tr(C_v T^D)/Tr T^D for the eight centre translations C_v, (1/8) sum_v z_v = (1 + theta^neu)/(1 + theta_3(D)). (b) Union bound, PROVED here: the C_v commute with T and with each other, so z_v = sum_e (-1)^(e.v) pi_e with pi_e >= 0 the weight of the electric sector e in the normalized trace, sum_e pi_e = 1. Hence 1 - z_v = 2 Prob(e.v odd) <= 2 sum_{i in v} Prob(e_i odd) = sum_{i in v} (1 - z_{e_i}). The cube B is invariant under permutations of its axes, so the three single-plane ratios are equal to z_1, and sum_v z_v >= 8 - (3 + 6 + 3)(1 - z_1) = 8 - 12 (1 - z_1). (c) So 1 + theta_3(D) <= (1 + 1/500)/(1 - 3/2000) < 1.0036, and l_3(D) <= 2 log(1 + theta_3(D)) < 0.0072 (CITED: row 2325 (A) for the two-sided fold bound). (d) Corollary OF-cube. QED

**Corollary 4.2 (an order-one electric condition at a shorter time; relation to N(r); PROVED given the cited rows).** Let B = (2D)^3, and let u >= 3 be a time with 16 u <= D. Write zbar(u) = (1/8) sum_v z_v for the mean of the eight twist ratios of the torus u x B. If

  theta^neu(u) <= 1/2  and  zbar(u) >= 3/4,

then theta_3(D) <= 1/200, so Phi_2(2D) <= 1/100. In particular the hypothesis of N(r) of the brief (theta^neu(u) <= 1/2 on the cube of side n = 2D at u = floor(n/512)) together with zbar(u) >= 3/4 on the same torus u x n^3 gives E(r), the full statement (all sectors, unique vacuum), not only one gapped phase of weight 1/8. A sufficient form with one number: 1 - z_1(u) <= 1/6 for the single-plane ratio (then zbar >= 1 - (3/2)(1/6) = 3/4 by the union bound of 4.1).

Proof. Let W_e(t) be the trace of T^t on the electric sector e, a sum of t-th powers of eigenvalue ratios with multiplicities (CITED: row 2417, same lines as in 4.1: the three centre translations commute with T, and the simple top eigenvector is neutral). Put a(t) = theta^neu(t) = W_0(t)/lambda_0^t - 1 and s(t) = sum_{e != 0} W_e(t)/W_0(t), so that 1 + theta(t) = (1 + a(t))(1 + s(t)) and s(t) = 1/zbar(t) - 1. Counting multiplicities, W_e(2t) <= W_e(t)^2 and a(2t) <= a(t)^2; and W_0(2t) >= lambda_0^(2t). Hence

  s(2t) <= sum_{e != 0} W_e(t)^2 / lambda_0^(2t) <= [s(t) (1 + a(t))]^2.

From a(u) <= 1/2 and s(u) <= 1/3: (a, s) at 2u is at most (1/4, 1/4); at 4u, (1/16, 25/256); at 8u, (1/256, 0.01077); at 16u, (2^-16, 1.169 x 10^-4). So 1 + theta(16u) <= 1.000133, and theta_3(D) <= theta(16u) because the excited trace does not increase in time (CITED: `TheoremS.lean` L343-L346, `thermal_antitone`). Then l_3(D) <= 2 log(1 + theta_3(D)) < 1/100 and Corollary OF-cube applies. For N(r): 16 u <= n/32 <= D. QED

Remarks. (i) The whole difference between N(r) and E(r) is an order-one statement about twist ratios on N(r)'s own torus. The record has that N(r) is strictly weaker than E(r), with weakly coupled Z_2 as the separating model (row 2281); there zbar is near 1/8, so the corollary does not apply, as it must not. (ii) I did not re-derive N(r)'s side conditions (4 | n, n >= 2^70) and use N(r) only as a hypothesis on the neutral trace. (iii) An order-one condition at the shorter time u is not weaker physically than a small one at time D: for a flux tube of tension sigma the non-neutral weight at time u is about exp(-sigma u n) times a multiplicity, so zbar(u) >= 3/4 needs sigma u n above a logarithm. ARGUED.

**Corollary 4.3 (row 2417's sufficient estimate (11), one term; PROVED given the cited row).** Row 2417 (checked by row 2420) proves, on every fixed aligned SA side, |log zbar_j - log Abar_j| <= C_p D^-p (its (10)) and zbar_j = (1 + theta^neu_j)/(1 + theta_j(D)), and it states the sufficient estimate (11): sum over j = 0..3 of w_j {log(1 + theta^neu_j(D)) - log Abar_j} <= 1/250 (CITED: `library/cmtev-crux-gpt-6.2-astra.md` L249-L275). With Theorem OF the j = 3 term alone is enough, without its weight:

  log(1 + theta^neu_3(D)) - log Abar_3 <= 1/250 on infinitely many cutoffs gives E(r) at the side 2D.

Proof. By (10) and the identity, log(1 + theta_3(D)) <= 1/250 + C_p D^-p <= 1/200 at late cutoffs; then l_3(D) <= 2 log(1 + theta_3(D)) <= 1/100 and Corollary OF-cube applies. QED. Each term of (11) is at least -C_p D^-p (theta^neu >= 0 and, by (10), -log Abar_j >= -log zbar_j - C_p D^-p >= -C_p D^-p since zbar_j <= 1), so (11) implies this one-term form up to that error. In the same way row 2214's entrance R-E, "the full thermal sums on the four boxes are each at most 1/3000" (CITED: `library/cmte-pressure-opus.md` L129, L275), becomes "the full thermal sum of the one cube (2D)^3 at time D is at most 1/200", at the price of one doubling of the side.

Reading. After Theorem OF the object of "Where the record's routes stop" is: on ONE torus D x (2D)^3 at one physical side, uniformly in the cutoff, (N_D) the neutral excited trace with all multiplicities, and (T_D) one twist ratio. Both are open. Neither is weaker than before in kind. The record already reads one cube (Theorem S, rows 697 and 705/707); what changes here is the constant on that cube (1/200 on the full trace in place of 1/1650) and that one twist ratio stands for the eight.

- Step 6 (04:28Z, date -u): attack log on the core, and the answers the brief asks for.

## 5. The core: what I tried, and where each line stops

### 5.1 How I judged the attack (the brief's "first consider how best to attack it")

The seed needs one upper bound on a thermal trace at one physical side, uniform in the cutoff. The sources of such a bound are three (row 2325's census, CHECKED there): a convergent expansion, a gluing or variational bound, or an identity of reflection positivity. On both families the unit-scale inverse coupling is at least 2^224 (October; CITED `library/prior/october-readable-read-2026-12-11.md` L46) or 2^1600 (SA; rows 2299/2306), and the seed can hold only at a side exponentially larger than the unit (rows 2336/2338, ARGUED). So a proof must carry control from that coupling to order one. The record names the missing tool: (K-I) a typical-field stiffness with an exact sign, or (K-II) a renormalization step at order-one coupling (row 1386; row 1649). I looked for a third kind for about 40 minutes of this run (Section 0, Steps 0 and 1, and the items below). I found none. This agrees with row 2350's run and with the exercise of rows 2353-2357; it is not an independent confirmation, since I am the same model family as several of those runs.

So I put the run on what can be proved: the entrance constant of the one-cube seed (Sections 2-4). The items below are the lines on the core that I opened. Each is short. None is progress.

### 5.2 Lines opened on the core

(a) Slice form of the two parts. PROVED identities, restatements only. With nu the law of one time slice of the periodic torus and nu(.|U) the conditional law of the slice half a period later: purity = E[BC(nu(.|U), nu(.|U'))^2] over independent U, U' (1.4), and for a centre translation C_v, z_v = E_U[BC(nu(.|U), nu(.|C_v U))] (same proof: T^D(U, C_v U) = <f_U, f_{C_v U}> and |f_{C_v U}| = |f_U| because C_v commutes with T). So (N_D) says that the slice at distance D/2 forgets an independent redraw of the slice, and (T_D) says that it forgets a flip of the signs of all Polyakov lines through one cut. Where it stops: both are mixing statements over a physical distance for a whole slice. No upper-bound source enters. The record has the conditional-law form (row 1843) and Hellinger forms (rows 1147-1611).

(b) Coupling derivative. By (1.3) and Hellmann-Feynman, d/d beta of a fold at time t equals 2t times the difference of the thermal means of d/d beta log lambda_i at times t and 2t; to leading order in the excited weight this is t times the weighted mean of - d(gap_i)/d beta. A bound - d log(gap)/d beta <= kappa on the band would give a lattice gap >= c exp(-kappa beta), and then the seed if kappa is close enough to 3 pi^2/11 (row 1010's exponent condition, unchecked). Where it stops: this is the record's (VIR-down) / magnetic-deficit route, which rows 1639-1649 reduced to (K-II). On file; not pursued.

(c) Monotonicity in beta or in D of Phi_2. In the exact two-dimensional model d Phi/d beta >= 0 because - d(E_j)/d beta increases with the level (monotone likelihood ratio). For four-dimensional SU(2) I have no proof, and a proof would give no consumer: monotonicity makes the seed region a down-set in beta, which does not reach the family's couplings. GUESSED true; not pursued.

(d) The threshold. Can reflection positivity alone move 1/100 to order one? No, in this proof style: the falsifier's Part B attains 67.72 for A(2p)/l^2 under the hypotheses the proof uses, so the contraction threshold of the one-fold map is near 1/45 (floating-point iteration of the exact Step S bound: l = 0.0225 gives 0.0216; l = 0.025 gives 0.0276; guide only). Integer multiplicities are essential: for 0 < eps < 1 the weights of a free-field trace raised to the power eps are a positive sum of exponentials with top weight 1 and fractional excited weights, scale-invariant with an arbitrarily small defect that does not contract (ARGUED; Step S fails for it by the factor 1/eps).

(e) Does the electric part improve by itself from an order-one threshold? In the idealized case in which every sector involved has one state (all sector purities equal to 1), one doubling of a cube acts on a single-plane twist ratio u by u -> [(1 - rho^4)/(1 + rho^4)]^4, rho = (1 - u)/(1 + u): the two doublings in the twist plane square rho (PROVED part: Z_-(2t) <= Z_-(t)^2 and Z_+(2t) = Z_+(t)^2 P_+ for the odd and even parts under the centre translation), the two transverse doublings square u (PROVED part: u(D_j p) = u(p)^2 P_v/P_0 with P_v, P_0 the purities of the twisted and untwisted tori along axis j). This map has an unstable fixed point at u = 0.19907 (floating point) and sends larger u to 1. So ARGUED: given neutral control, (T_D) needs only an order-one twist ratio, not 1 - z <= 1/1000. Where it stops: a theorem needs lower bounds on the purities P_+ and P_v on the intermediate shapes, that is the neutral trace in every magnetic sector together with the other fluxes; the system closes only on all 64 twists, and the neutral purities of twisted tori have no crossing symmetry of their own. I did not write this theorem. It would change a constant in (T_D), not its kind. What IS proved in this direction is Corollary 4.2: in the time direction alone the non-neutral weight squares, so at a time sixteen times shorter an order-one twist condition is enough. In a weakly coupled small box u is far below 0.2 (a power of 1/beta; ARGUED from the count of flat directions), and there these inequalities say nothing.

(f) Thin tori. For fixed transverse periods (s, s) and any beta > 0, the twist ratio in the long plane tends to 1 as the two long periods grow: the top eigenvalue of the transfer operator along a long axis is simple and even under the centre translation of the other long axis (strict positivity of the kernel, CITED `library/cmtev-crux-gpt-6.2-astra.md` L266-L270), so the odd part decays. PROVED as stated, with a rate that is not uniform in s or beta. ARGUED (my sketch, with the Durhuus-Frohlich bound RECALLED, not rebuilt): if the plaquettes of one time-space orientation are switched off and the magnetic term is dropped as an upper bound, the charged transfer norm becomes a two-point function of decoupled two-dimensional O(4) models, which are massive at every coupling by OpenAI's and Ding-Huang-Yang's 2026 theorems (CITED via rows 1007-1009; unreplayed by the team). The record's anisotropic results are of this kind (row 2080 with tiny mixed couplings; rows 1139-1141 in three dimensions). Where it stops: the isotropic torus. The seed is a statement at equal periods, and every reflection-positivity step from an anisotropic shape to the cube passes through a drop that is large (a hot thin box). No isotropic consequence.

(g) What the dual family says. The sum over all 64 twists is a trace with integer multiplicities in every direction (the electrically neutral parts of the eight magnetic sectors). It satisfies the hypotheses of Theorem OF, and its fold is near log 8 when the plain family's fold is near 0 (magnetic sectors degenerate). ARGUED. So no twist-summed family gives a neutral-only seed with a crossing symmetry; the electric part cannot be removed by changing the family in this way.

### 5.3 Which theories each step tells apart

None of my steps is selective. Theorem OF and Corollaries OF-cube, 4.1, 4.2 use only: a positive trace-class transfer operator in each direction with multiplicities counted, exchange of time with a spatial axis, and for 4.1 the commuting centre translations. Weak four-dimensional compact U(1), the coexistence twins, a spectator factor and a massive free field all satisfy these hypotheses. For them the theorem is true and its hypothesis fails or holds as the brief lists: Maxwell and the twins have fold above 1/100 at every side (otherwise Theorem OF with the consumer would give them a gap or a unique phase); a spectator two-state factor adds log[(1 + x)^2/(1 + x^2)] to the one fold as to every fold; a massive free field at large m r passes. The five-dimensional analogue needs five axes (not written). No Wilson property beyond reflection positivity is used, so no step separates SU(2) from U(1), four dimensions from five, or Wilson from the twins.

Groups. Theorem OF holds for every compact group for which row 2080's trace statement holds (CITED `library/gap-phi-engine-astra62.md` L48: compact simple groups with a faithful unitary representation; only SU(2) has the Lean instance). Corollary 4.1 is SU(2)-only as written: it uses the centre Z_2. For G2, F4, E8 the centre is trivial, there is no electric part, and (N_D) is the full trace. For other centres the union bound adapts (ARGUED, not written).

### 5.4 Sources of the upper bounds, and scope

- Upper bound on the neutral excited trace at physical size: none. Upper bound on the twist free energy at physical size: none. Theorem OF supplies neither; it is an identity-and-positivity step (reflection positivity along each axis, integer multiplicities, the identity (C)). It has no seam and no expansion parameter.
- Family: any; kernel-checked for Wilson SU(2) at every beta > 0 and every D >= 3, and on the Sussman-Alpoge family as `seedSA_of_oneFold`. October: the same inequality at each October coupling by the hand proof; no October Lean. Side: D with 2D a <= r. Cutoffs: whichever the hypothesis holds on. Phase and field domain: those of the consumers of E(r) (rows 2245, 2344), unchanged. Multiplicities: all kept; the trace is the full untwisted trace with its eight electric sectors.

- Step 7 (04:34Z, date -u): second novelty search. Found that the one-cube seed is on file (Theorem S, row 697; shapes, rows 705/707; Grover's criterion, rows 1592/1594). Corrected Sections 2.0, 2.1, 2.2 (iii), 4 and 5.1 in place. The proofs and the Lean statements are unchanged; only the description of what is new changed.

- Step 8 (04:39Z, date -u): summary of the run and the RESULT line.

- Step 10 (credit): the identity (C) is Grover's; found in row 1592's note while the build of Step 9 ran. Sections 2.0 and 2.2 (iii) and the header of `OneFold.lean` were corrected.

- Step 9 (04:47Z to 05:07Z, date -u): the longer Lean build. The record's consumer chain and `OneFoldGap.lean` compiled, exit code 0; then `OneFold.lean`, `OneFoldSA.lean` (with the trace-form theorems `phi_of_seed`, `entrance_of_seed` and the arithmetic lemma `sector_chain_arith`) and `OneFoldGap.lean` were recompiled, exit code 0, no warning. Result in 3c; hashes in Sections 3, 3b, 3c are the final ones. During the wait I wrote Corollaries 4.2 (new form) and 4.3.

## 6. Summary

### 6.1 What is established

| Statement | Status |
|---|---|
| Theorem OF (abstract `FourAxis`; four last folds <= l <= 1/100 give A(2p) <= 68 l^2 and the next last fold <= 37 l^2) | PROVED by hand (2.2); Lean kernel (`FourAxis.contract_lastFold`), axioms propext, Classical.choice, Quot.sound |
| On cubes of any abstract `TorusData`: fold n <= phi n; fold n <= 1/100 gives phi (2n) <= 1/100; fold (2^k D) <= (37/100)^(2^k)/37 | Lean kernel (`fold_le_phi`, `phi_of_fold`, `fold_iter`) |
| Wilson SU(2), every beta > 0, D >= 3: Fold beta D <= 1/100 gives Phi2 beta (2D) <= 1/100; 0 <= Fold <= Phi2 | Lean kernel (`entrance_of_fold`, `Fold_le_Phi2`, `Fold_nonneg`) |
| Sussman-Alpoge family: `OneFoldSA L M g0 r` gives `SeedSA L M g0 (2r)`, and `SeedSA r` gives `OneFoldSA r`, under positivity of the coupling and side >= 3 at late cutoffs | Lean kernel (`seedSA_of_oneFold`, `oneFold_of_seedSA`) |
| From `OneFoldSA L M g0 r`: SU(2) witnesses, unique vacuum and mass gap at gapRate(2^15 (2r)), in row 2344's FixedObservableLimit | Lean kernel (`su2_fixed_observable_gap_of_oneFold`), same axioms; scope of row 2344 (selected scalar hierarchy) |
| Trace form in the variable of Theorem S: seed D <= 1/200 gives Phi2 beta (2D) <= 1/100 | Lean kernel (`phi_of_seed`, `entrance_of_seed`) |
| Corollary 4.1: theta^neu <= 1/500 and 1 - z_1 <= 1/1000 on the torus D x (2D)^3 give Phi_2(2D) <= 1/100 | PROVED by hand from Theorem OF and two CITED identities (rows 2417/2420, 2325) |
| Corollary 4.2: theta^neu(u) <= 1/2 and mean twist ratio >= 3/4 at a time u <= D/16 on the cube (2D)^3 give Phi_2(2D) <= 1/100; so N(r) and an order-one twist condition on N(r)'s own torus give E(r) | PROVED by hand given the cited rows (2417/2420, Theorem OF); the arithmetic of the chain is in the Lean kernel (`sector_chain_arith`), the spectral input is by hand; N(r)'s side conditions not re-derived |
| Corollary 4.3: row 2417's estimate (11) may be replaced by its j = 3 term alone; R-E's four thermal sums <= 1/3000 by one sum <= 1/200 | PROVED by hand given the cited rows |
| Slice forms (1.4), 5.2 (a); time-doubling of twist parts, 5.2 (e) "PROVED part" | PROVED identities; restatements |
| Electric threshold of order one, 5.2 (e); thin tori, 5.2 (f) second part; fractional weights, 5.2 (d); dual family, 5.2 (g) | ARGUED |
| No check by another model. All of the above is author's work of one run. | |

Not established: any upper bound on (N_D) or (T_D) at a physical side; any lemma at a named coupling in the band; any statement that separates SU(2) in four dimensions from the listed twins.

### 6.2 Where this leaves the seed

- Family: both; kernel statement on SA only. Side: one r, with D = r/(2a) the time period and 2D the spatial period of the one torus. Cutoffs: infinitely many k on SA (`OneFoldSA`); on October the hand statement at each good mesh. Phase, field domain: those of the consumers of E(r). Multiplicities: all.
- The entrance constant on the one-cube seed at the shape of Theorem S is now Phi_B <= 1/100 (excited trace <= 1/200), where the record had 1/1650 on the trace (rows 705/707) and 1/100 on the four-box defect (row 2080). In the record's one-particle guide model the box side needed falls from about 20.8 to about 15.9 correlation lengths (GUIDE; 2.2 (iii)). For a route that ends at row 2214's entrance R-E (four full thermal sums, each at most 1/3000) or at row 2417's estimate (11) (four terms with weights), the target is now one thermal sum at most 1/200, respectively the j = 3 term alone (Corollary 4.3). It does not change which coupling or which physical size must be controlled.
- First unproved step, exactly: `GapChain.KernelSeed.OneFoldSA L M g0 r` for one r (file `ym4d-cmtew-crux-fable/GapChain/OneFoldSA.lean`): for infinitely many k, 2 log Z(D x (2D)^3) - log Z((2D)^4) <= 1/100 at D = r L^k and beta = betaAt L M k g0; or the same inequality on October's meshes. In the brief's words this is the seed itself: the neutral low-energy weight (N_D) together with the twist free energy (T_D) at the box, on one torus. It is equivalent to E(r) up to one doubling of r. I have no mechanism for it. By the record's own classification it needs (K-I) or (K-II) of row 1386.

### 6.3 Kill kinds for the lines of this run

- Theorem OF: not a kill; a proved constant. By rule 13 (d) it is a reduction whose new input (`OneFoldSA`) is not proved; it is weaker than the on-file entrances at the same side (a claim for the checker: `Fold_le_Phi2` for row 2080, `fold_le_two_log_seed` with 2 log(1 + 1/1650) < 1/100 for Theorem S and rows 705/707, and the fourth staggered ratio for Grover's gate), and equivalent to E(r) after one doubling. I do not claim it as progress on the core.
- Lines 5.2 (a)-(g): each stops at the seed or at a restatement; none was refuted. If a kind is wanted: K3 (the style gives no upper-bound source), target open.

### 6.3b For the checker (what to attack first)

1. Faithfulness of `Fold` in `OneFoldSA.lean` to the prose: `Wilson.sides D (cube (2 * D))` is time D with spatial periods 2D (`lean/gapchain/GapChain/Wilson.lean` L287-L290), and `Phi2` is row 2344's definition.
2. The claim that the entrance is weaker than the on-file ones at the same side: `Fold_le_Phi2` (kernel) for row 2080; for Theorem S and rows 705/707, fold <= 2 log(1 + seed) (`fold_le_two_log_seed`, Section 3c) and 2 log(1 + 1/1650) < 1/100; for Grover's gate, the fourth staggered ratio is the fold.
3. Corollary 4.1: that the cited identity of row 2417 is used for the box (2D)^3 at time D (its j = 3 case), and the union bound with the cubic symmetry of that box.
4. Section 2.0: whether the chain with last folds only is in Grover's paper itself. I read only the record's account of it (row 1592).
5. Corollary 4.2 uses N(r) as a hypothesis on the neutral trace only.

### 6.4 Process notes

- Times in the step log are from `date -u`, except that I first typed three of them by hand and they were wrong by 1 to 20 minutes; each was corrected against the command output. The whole run took about 1 h 50 min of the 12 h allowed; I stopped because the remaining open statement is the seed itself and I have no further line on it that the record does not already hold.
- No downloads. Committee folders and the other run's output were not read. Nothing was committed or pushed. No file outside `library/cmtew-crux-fable-5-2.md` and `ym4d-cmtew-crux-fable/` was edited. The tree node and registry row for this result are for the lead.
- Numerics and Lean ran under the numeric lock at 61 to 79 percent free memory; peak 7.9 GB (Lean, `Stage0`), which is above the 2 GB figure of the process appendix for Python jobs; the Python jobs stayed far below it. Two slips: the few-second guide script `guide_sizes.py` ran while my own Lean build held the lock, so two jobs of mine overlapped for a few seconds; and I waited for one module with a busy shell loop for about a minute (one core).

RESULT: No proof of E(r) and no new mechanism for it. PROVED and kernel-checked (Lean 4.33.1 in the built Sussman-Alpoge release; axioms propext, Classical.choice, Quot.sound; no sorry; author only, not checked by another model): Theorem OF, a sharper one-cube entrance. For Wilson SU(2) at every beta > 0 and D >= 3, 2 log Z(D x (2D)^3) - log Z((2D)^4) <= 1/100 gives Phi_2(2D) <= 1/100 (Phi_2(2D) <= 68 l^2, next fold <= 37 l^2); it is enough that the full excited trace of the one cube (2D)^3 at time D is at most 1/200, where the record had 1/1650 (rows 705/707) and 1/5041 (Theorem S, row 697); on the Sussman-Alpoge family `OneFoldSA r` gives `SeedSA (2r)` and, in the kernel, the SU(2) witnesses with unique vacuum and gap at gapRate(2^16 r) (`su2_fixed_observable_gap_of_oneFold`, scope of row 2344). The tool is Grover's cross-direction purity identity (row 1592), used so that only the last fold is read; the one-cube reading itself is the record's (Theorem S). PROVED by hand from this and cited checked rows: E(r) follows from two numbers on one torus D x (2D)^3 (neutral excited trace <= 1/500, one twist ratio with 1 - z <= 1/1000); N(r) together with a mean twist ratio >= 3/4 on N(r)'s own torus gives the full E(r); row 2417's estimate (11) reduces to its j = 3 term and R-E's four thermal sums <= 1/3000 to one sum <= 1/200. Failed or not reached: every line opened on the core (Section 5) stopped at the seed or at a restatement; no lemma at a named coupling in the band; no step is selective (all hold for U(1), the twins and spectators). First unproved step: the seed itself in the one-fold form `OneFoldSA L M g0 r` (the neutral low-energy weight and the twist free energy on one torus at one physical side); by the record's classification it needs a typical-field stiffness with a sign or a renormalization step at order-one coupling, and I have neither.
