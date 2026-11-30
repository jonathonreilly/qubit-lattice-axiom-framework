lead: anthropic/claude-fable-5-2/medium mac-mini-worker
lease_until: 2026-11-30T19:22Z

# Row 1930, gap-term-repair-fable: a repaired TERM (TERM-R)

Started 2026-11-30T07:22Z (date -u). Author only, unchecked. Labels: PROVED, CITED, ARGUED, GUESSED.

## 0. Status log

- 07:22Z. File opened. Reading the row brief, ladders/README.md, ladders/SU2.md, rows 1818, 1825, 1828, 1927 section 3.4, and lean/gapchain. Nothing derived yet.
- 07:26Z. Reading done: row brief, ladders/README.md, ladders/SU2.md (to the end), rows 1825 and 1828 in full, row 1818 section 6, row 1927 section 3.4, and the Lean files Stage0.lean, Purity.lean in full, declarations of Stage3, Stage4, TheoremS, Assembly, Wilson, Periodic, Trace.
- Candidate found (not yet written out, not yet searched for on file): take the SECOND form of TERM-R. The consumer's entry `NeutralPhysicalSeed` can be fed from the two UNTWISTED CUBIC partition functions Z(n^4), Z((qn)^4), q odd, n = 2 L^a. Both tori are in the account's family 2L^m. `TheoremS.lean` already holds the factor-2 version (`phi`, `log_seed_le_phi`, "Theorem D(b)"), so the factor-2 pressure seed is ON FILE; the odd-factor form and its link to `NeutralPhysicalSeed` are what I check next.
- 07:28Z. Search done (Section 1). The factor-2 cubic seed is row 697 Theorem D (b) and Lean `TorusData.seed_of_phi`; shapes and steps j are row 707 (Theorem SH, Theorem D-shape). Not found on file: the odd-factor cubic defect, its link to `NeutralPhysicalSeed`, and its use for TERM. Section 2 holds the statement and the hand proof. Lean next.

## 1. What is on file (search before deriving)

Commands, run from the lane folder: `grep -n -i "pressure seed\|Theorem D(b)\|seed_of_phi" FINISH.md`; `grep -n -i "(SEED)\|Phi(n\|pressure defect\|free-energy defect\|cubic tor" library/open-core.md` (no line); `grep -n -o -i "j^4 F\|(jn)^4\|(qn)^4\|(Ln)^4" library/gap-seed-shape.md library/gap-crux-restate.md FINISH.md` (no line); `grep -n "seed_of_phi\|\.phi\|T\.seed" lean/gapchain/GapChain/*.lean`.

| Item | Where | State |
|---|---|---|
| Phi(n) = 16 F(n^4) - F((2n)^4) bounds the thermal sum of the box (2n)^3 at time n | row 697, `library/gap-crux-restate.md` section 3.1, Theorem D (b) (Claude Fable 5.2); Lean `TorusData.phi`, `log_seed_le_phi`, `seed_of_phi` in `lean/gapchain/GapChain/TheoremS.lean` L673-L716 | PROVED, Lean-checked for an abstract `TorusData`; for Wilson through `Assembly.torusData` |
| Enlarging one side at fixed time: 1 + S(a; h) <= (1 + S(a; b))^(h/(b-a)) | rows 697, 699: Lemma E, E' (Codex gpt-6-astra); Lean `PairWeight.lemmaE'` | PROVED, Lean-checked |
| Shapes and steps j, free-energy form Phi_B | row 707, `library/gap-seed-shape.md` (Theorem SH, Theorem D-shape) | PROVED, checked by Opus |
| The consumer's entry is the NEUTRAL tail at a short time, on a cube with 4 dividing the side | `Stage0.lean` L86-L93 (`NeutralTailLE`, `NeutralPhysicalSeed`); `Stage4.kappaSeed_of_neutralPhysicalSeed` | Lean-checked (rows 1658, 1668) |
| Untwisted partition = sum of the eight electric sector weights; every sector weight <= the neutral one | `Stage4.untwistedElectric_sum`, `Stage4.sectorWeight_le_periodicNeutral` | Lean-checked |
| TERM on the two purity tori | rows 1818, 1825, 1828; ladder SU2 row TERM | FAILS AS A PORT |

Not found: a consumer entry that reads only untwisted cubic tori of sides in the account's family 2L^m; the odd-factor form of Theorem D (b). I do not call the method new. It is Theorem D (b) with the factor 2 replaced by an odd factor q, joined to Lemma E' and to two Stage 4 identities. Credits: Claude Fable 5.2 (row 697), Codex gpt-6-astra (row 699), the Stage 4 authors (rows 1658, 1668), and Ethan Sussman and Levent Alpoge, with Claude and Codex as authors of their text, for the transfer operator, the release and the account.

## 2. Form two of TERM-R, box part: a consumer that reads two untwisted cubic tori (hand proof)

### 2.1 Notation and the facts used (all CITED from the Lean chain, each Lean-checked there)

Z(a; R) is the SU(2) Wilson partition function at coupling beta > 0 on the periodic lattice with time period a and spatial box R = (x, y, z), all periods >= 3 (`Wilson.Z`). F = log Z.

- (TM) For each box R there are lambda(R) > 0 and ratios r_i(R) in [0, 1] with Z(a; R) = lambda(R)^a (1 + theta_R(a)), theta_R(a) = sum_i r_i^a, for every a >= 3 (`Assembly.torusData_weight`, `BoxSpectrum.weight`). Put g_R(a) = log(1 + theta_R(a)). Then g_R >= 0 and g_R is non-increasing in a.
- (X) Z is symmetric in its four periods (`Wilson.partition_permute`, `TorusData.cross`).
- (A) Z(a + b; R) <= Z(a; R) Z(b; R) for a, b >= 3 (`BoxSpectrum.weight_add`). So F(k a; R) <= k F(a; R) for k >= 1, and by (X) the same holds for each spatial period.
- (E') For 3 <= a < b <= h and any axis i: 1 + theta_(R[i := h])(a) <= (1 + theta_(R[i := b])(a))^(h/(b - a)) (`PairWeight.lemmaE'` with `TorusData.pair_thermal`).
- (S4) On a cube of side s with the release's transfer operator T and neutral projection P_0: for u >= 2, tr(P_0 T^u) = w_00(u), Z(u; s^3) = sum over the eight electric characters q of w_q0(u), and w_q0(u) >= 0, where w_qm is `sectorWeight` (`Stage4.projectedTrace_eq_sectorWeight`, `untwistedElectric_sum`, `sectorWeight_nonneg`).

### 2.2 Theorem CP (cubic pressure defect, any factor) — PROVED by hand; Lean in Section 3

Let n >= 3 and q >= 2 be integers, and

  Phi_q(n) := q^4 F(n; n^3) - F(qn; (qn)^3).

(a) Phi_q(n) >= 0.
(b) (q - 1) g_((qn)^3)(n) <= Phi_q(n). That is, the full untwisted thermal sum of the cube of side qn at time n obeys 1 + theta_((qn)^3)(n) <= exp(Phi_q(n)/(q - 1)).

Proof. (a) is (A) four times. (b) Put B = (qn)^3 and e = log lambda(B). By (TM), F(n; B) = n e + g_B(n) and F(qn; B) = qn e + g_B(qn). So q F(n; B) - F(qn; B) = q g_B(n) - g_B(qn) >= (q - 1) g_B(n), because g_B(qn) <= g_B(n). By (A) and (X), three times, with the time fixed at n: F(n; (qn)^3) <= q F(n; (n, qn, qn)) <= q^2 F(n; (n, n, qn)) <= q^3 F(n; n^3). Hence (q - 1) g_B(n) <= q^4 F(n; n^3) - F(qn; (qn)^3). QED

For q = 2 this is Theorem D (b) of row 697 with one more use of the monotonicity of g (the on-file form has no division by q - 1).

### 2.3 Corollary CS (a seed on a cube whose side is divisible by 4) — PROVED by hand

Let n >= 3, q >= 3, and h >= qn. Then

  g_(h^3)(n) <= (h/((q - 1) n))^3 g_((qn)^3)(n) <= (h/((q - 1) n))^3 Phi_q(n)/(q - 1).

Proof. (E') three times with a = n, b = qn, one axis at a time; each time the exponent is h/(qn - n). QED

Case h = 2qn: the exponent is (2q/(q - 1))^3 <= 27. So

  **Phi_q(n) <= (q - 1)/81 implies theta_((2qn)^3)(n) <= 1/2.**

(27 Phi/(q - 1) <= 1/3, and e^x <= 1/(1 - x) gives exp(1/3) <= 3/2.)

### 2.4 Lemma BR (bridge to the consumer's entry) — PROVED by hand

Let Gamma be a release cube of side s with 4 | s, beta > 0, u >= 3. Then theta_(s^3)(u) <= b implies `NeutralTailLE Gamma beta u b`.

Proof. Let tau = ||T|| > 0 (`periodicTransfer_norm_pos`). By (S4), w_00(u) <= Z(u; s^3) = lambda^u (1 + theta(u)), lambda = lambda(s^3). It remains to show lambda <= tau. For t >= 3: lambda^t <= Z(t; s^3) = sum_q w_q0(t) <= 8 w_00(t) (`sectorWeight_le_periodicNeutral`), and w_00(t)/tau^t = sum_j level_j^t <= sum_j level_j^3 =: C, since the levels lie in [0, 1] (`cubeFluxSpectrum`; this is where 4 | s enters). So (lambda/tau)^t <= 8 C for all t >= 3, hence lambda <= tau. Then w_00(u)/tau^u - 1 <= theta(u) <= b, which is `NeutralTailLE` by `neutralTail_iff_sectorWeight`. QED

### 2.5 Theorem CUB (the changed consumer) — PROVED by hand given the Lean chain; Lean in Section 3

Fix the release data L, M, g_0, the witnesses K, nu, S (`Inputs`), an even n_0 >= 2 and q >= 256. Suppose that for infinitely many j, with N_j = n_0 L^(K_j) and beta_j = `betaAt L M (K j) g_0`,

  **(CUB-SEED)  q^4 log Z_(beta_j)(N_j^4) - log Z_(beta_j)((q N_j)^4) <= (q - 1)/81.**

Then the continuum hierarchy has the mass gap `gapRate (2 q n_0)` and a unique vacuum.

Proof. Fix such a j with K_j >= 70 and put n = N_j, s = 2qn = (2 q n_0) L^(K_j). Then 4 | s (n_0 even), s >= 2^70, n >= 3, and 512 n <= s (q >= 256). By CS, theta_(s^3)(n) <= 1/2. By BR, `NeutralTailLE Gamma beta_j n (1/2)` for every release cube Gamma of side s. So `NeutralPhysicalSeed Gamma beta_j` holds with u = n. `Stage4.kappaSeed_of_neutralPhysicalSeed` gives `KappaSeedOnCube`, so `KappaSeedAlong L M g_0 (2 q n_0) K` holds; `Stage3b.expClusters_of_kappaSeed` and `Stage2.massGap_of_expClusters` finish, exactly as in `Purity.massGap_of_purity`. QED

**What the changed consumer reads.** Only the two untwisted cubic tori of lattice sides N_j and q N_j at each calibrated cutoff. With n_0 = 2 L^m and q = L^i (i >= 3 for L >= 13, or i = 1 for L >= 257) these are the account's tori T_m and T_(m+i) at spacing L^(-K): sides 2 L^m and 2 L^(m+i) in physical units. No twisted box, no non-cubic box and no side divisible by 4 is read. The cube of side 2qn, where the consumer's Stage 4 works, is reached by (E') inside the proof, not read.

**What it costs (ARGUED).** (i) The untwisted thermal sum holds the seven electric flux sectors, which P_0 removed. So (CUB-SEED) asks for a positive torelon energy at the chosen size, not only a neutral gap. (ii) Phi_q(n) counts the winding in all four directions with the volume of q^4 small tori (row 707 section 2: the symmetric defect overstates the thermal sum). GUIDE, in the ideal gas of row 707 (F = f |n| + sum over mu of (|n|/n_mu) w(n_mu), w decreasing): g_(n^3)(n) = n^3 w(n), g_((qn)^3)(n) = q^3 n^3 w(n), and Phi_q(n) = 4 q^4 n^3 w(n) - 4 q^3 n^3 w(qn). Then Phi_q(n) - (q - 1) g_((qn)^3)(n) = q^3 n^3 [(3q + 1) w(n) - 4 w(qn)] >= 0, which agrees with Theorem CP, and (CUB-SEED) asks about g_(n^3)(n) <= 1/(324 q^3): for q = 257 a thermal sum below 1.9 x 10^(-10) on the small torus, against 1/5041 to 1/1650 for the on-file seeds at the factor 2. In a gapped, confining theory theta_(n^3)(n) decays exponentially in n, so both costs are paid by a larger n_0, by about log(324 q^3)/m in the side (m the gap; GUIDE). They change the size, not the kind of statement. (iii) The number of sectors read drops from two purity tori (eight twists each) to two periodic tori.

## 3. Lean

Scratch: `/tmp/ym4d-term-fable.EVrOdf` (my own; sources copied from `lean/gapchain/GapChain/`, compiled one module at a time with `lake env lean -R <root> -o` inside the built release `~/ym4d-papers/sa-ym4-lean-full`, Lean 4.33.1, numeric lock held as row1930-gap-term-repair-fable, memory free 69 to 71 percent at each launch). New files are in `ym4d-term/GapChain/` in the lane folder. No `sorry`, `native_decide` or `axiom` in the new files.

### 3.1 `ym4d-term/GapChain/CubicDefect.lean` — KERNEL-CHECKED at 07:31Z (sha256 prefix e133f0d6d1728b50)

Imports `GapChain.TheoremS` only (Mathlib and the abstract `TorusData`). Declarations, each reported by `#print axioms` as depending on [propext, Classical.choice, Quot.sound] only:

- `BoxSpectrum.log_weight_mul`: log W(q a) <= q log W(a), q >= 1, a >= 3. This is (A).
- `TorusData.log_space_mul`: the same for one spatial period.
- `TorusData.phiQ q n` = q^4 log W(n; n^3) - log W(qn; (qn)^3).
- `TorusData.thermal_le_phiQ`: (q - 1) log(1 + theta_((qn)^3)(n)) <= phiQ q n, for q >= 1, n >= 3. This is Theorem CP (b).
- `TorusData.log_enlarge_side`: (E') in logarithms on the spectra.
- `TorusData.seed_of_phiQ`: q >= 3, n >= 3, phiQ q n <= (q - 1)/81 imply theta_((2qn)^3)(n) <= 1/2. This is Corollary CS at h = 2qn.

The compile gave no error and no warning line before the axiom reports. It is one compile by the author; no other model has read the file.

### 3.2 `ym4d-term/GapChain/CubicSeed.lean` — KERNEL-CHECKED at 07:46Z (sha256 prefix 7f240917c46ac2ff; `CubicDefect.lean` e133f0d6d1728b50)

Imports `GapChain.Purity`, `GapChain.Assembly`, `GapChain.CubicDefect`. The fifteen modules of `lean/gapchain/GapChain/` that it needs were compiled first in the scratch folder, in import order, from the committed sources (build log `logs/build.log` there: Stage0 07:30:59Z to 07:33:16Z, Stage2 to 07:35:14Z, Stage3 to 07:38:30Z, Stage3b to 07:40:26Z, Stage4 to 07:42:14Z, Final to 07:43:51Z, Purity to 07:45:29Z; `Purity.log` has no `sorryAx`). Then `CubicSeed.lean` compiled with exit code 0 and no error or warning line. `#print axioms` gives [propext, Classical.choice, Quot.sound] for each of:

- `wilsonWeight_eq`: on a release cube, the rectangular Wilson trace weight at time t >= 3 equals ||T||^t times the sum of the eight electric moments.
- `wilsonTop_le_norm`: the top eigenvalue of the rectangular Wilson spectrum is at most the release norm ||T|| (4 | side).
- `neutralTail_of_wilsonThermal`: Lemma BR.
- `phiQ_eq`: `phiQ` of the Wilson torus data is `cubicDefect beta q n` = q^4 log `Wilson.partition beta (fun _ => n)` - log `Wilson.partition beta (fun _ => q * n)`.
- `neutralPhysicalSeed_of_cubic`: q >= 256, n >= 3, 2 | n, side = 2(qn), cubicDefect <= (q - 1)/81 imply `NeutralPhysicalSeed`.
- `kappaSeedAlong_of_cubic`: `CubicSeedAlong L M g0 n0 q K` implies `KappaSeedAlong L M g0 (2 * q * n0) K`.
- `massGap_of_cubic`: Theorem CUB: `HasMassGap (centredOf S) (gapRate (2 * q * n0))` and `HasUniqueVacuum (centredOf S)`.
- `su2_fixed_observable_gap_of_cubic`: the same inside the release's `FixedObservableLimit`, with the six witnesses chosen before (n0, q).

`CubicSeedAlong L M g0 n0 q K` is: 0 < n0, 2 | n0, 256 <= q, and for infinitely many j, `cubicDefect (betaAt L M (K j) g0) q (n0 * L ^ (K j)) <= (q - 1)/81`. This is (CUB-SEED).

Control (my method of row 1847): a copy with the hypothesis weakened to 255 <= q fails to compile (three type-mismatch errors, at the two uses of the bound and at the call site), so the edited lines are elaborated. Source scan of both new files: zero `sorry`, `admit`, `native_decide`, `implemented_by`, `axiom`. Trusted base: the Lean 4.33.1 kernel, the compiled Mathlib and release objects in `~/ym4d-papers/sa-ym4-lean-full/.lake/build`, and the scratch oleans of the lane's own modules. Not done: a `lake build` inside a project, a second machine, a reading by another model. The oleans are in the scratch folder only (`out/GapChain/CubicSeed.olean`, sha256 prefix 8d331ebac4876a9a). The numeric lock was released at 07:49Z.

To reproduce: copy `lean/gapchain/GapChain/*.lean` and the two new files to `$S/src/GapChain/`, and for each module M in the order SequenceLemma, LemmaM1, TheoremS, Wilson, Transfer, Periodic, Trace, Assembly, Stage0, Stage2, Stage3, Stage3b, Stage4, Final, Purity, CubicDefect, CubicSeed run, from `~/ym4d-papers/sa-ym4-lean-full`: `lake env sh -c 'LEAN_PATH="$LEAN_PATH:$S/out" lean -R "$S/src" -o "$S/out/GapChain/M.olean" -i "$S/out/GapChain/M.ilean" "$S/src/GapChain/M.lean"'`. About 15 minutes in all; peak RSS about 6 GB.

## 4. What is left of TERM-R on the two cubic tori (written 07:35Z; reading of the account first-hand, CITED)

Source read here: `~/ym4d-papers/sa-ca/theorem_0_complete_account_raw_I.tex` (the complete account of Ethan Sussman and Levent Alpoge, with Claude and Codex as authors of their text, at 31a47c543775), lines 405-421, 56425-56440, 58187-58262, 60940-61060, 157020-157036, 157190-157212, 157540-157552. I did not re-read the ranges that row 1828 lists beyond these.

### 4.1 What the account gives on T_m (CITED; the account's own conditions apply)

- **The boxes.** CA-I 410-421: the torus is T_m = R^4/(2 L^m Z^4), with 2 L^(m+K) bare sites per side at cutoff K. With n_0 = 2 L^m and q = L^i the two tori of (CUB-SEED) are T_m and T_(m+i) at the same cutoff K.
- **Exact mass.** CA-I 157204-157212 and 157540-157552 ("Equality of integrals", clause (i-c)): each operation that makes rho_(k+1) from rho_k preserves the total mass, so the integral of rho_K dV_K equals the integral of rho_0 dV_0. With Haar probability on the links this is the Wilson partition function `Wilson.partition beta_K (fun _ => 2 L^(m+K))`. So the site normalisation of (T1) is N_K = 1 on these tori.
- **Label sum.** CA-I 61046-61051, equation (4.20:eq-representation-6): rho_k dV_k is a sum over labels S of T'_k(S)[chi_(k,S) exp A_(k,S)(g_k^(-2), U_k(V_k))] dV_k; the text says "Schematically, as an identity of measures". The action (4.20:eq-representation-4) holds the number E_k and sums of localized terms E^(j)(X, U), R^(j)(X, U), B^(j)(X) over domains X of the steps j <= k.
- **Site-free data.** CA-I 58187-58262 (Theorem 4.38, torus-independence): under a list of assumed statements and the hypothesis (H_j), the numbers (g_i, R_i, beta_i) are "site-free, that is, the same at every site s = (m, K')", and the localized terms agree on lifts of non-wrapping domains. A site is a pair (torus, cutoff). This is the K-free and torus-free part of the datum.
- **Conditions.** CA-I 56425-56440 lists what the induction assumes; item (b) (the one-loop law and the unmarked increment) is "stated with its proof incomplete at the step marked (*)"; item (h) is the torus-independence above. So everything in this subsection is an implication from the account's open items. Row 1828 section B says the same; I confirm it for the lines above.

### 4.2 TERM-R in cubic form: the three clauses

For m' in {m, m + i} write Z_K(m') for the Wilson partition function of T_(m') at cutoff K and coupling beta_K.

- **(CT1) exact representation, each torus.** Z_K(m') = sum over labels S of the mass of tau_S^(m'), the K-level terms of the account on T_(m'). CITED from 4.1 (conditional). N_K = 1.
- **(CT3) the neutral projection.** VOID. The changed consumer reads no centre translation. Question (k3) of row 1818 and fact A2 of row 1828 are no longer on the path.
- **(CT2) one K-free datum for both tori.** NOT PROVED. The non-wrapping localized terms and the couplings are site-free (4.1, conditional). Two parts of the K-level action are torus-specific: the terms localized in wrapping domains, and the number E_K. This is part (c) of row 1828 section D. It is the only one of that row's three missing parts that survives the change of consumer; parts (a) (non-cubic boxes, side not 2 L^m) and (b) (twisted boxes) are removed by Theorem CUB.

### 4.3 The open lemma, stated (WRAP) — OPEN, not attacked here

**(WRAP).** There is a function w(m), fixed by (L, M, g_0) and the account's constants before K, with L^(4i) w(m) + w(m + i) -> 0 as m -> infinity for each fixed i, such that for all K >= K_0 and m' in {m, m + i}:

  | log Z_K(m') - log m_(d_K)(T^c_(m')) | <= w(m'),

where d_K is the site-free datum (couplings and non-wrapping localized terms, re-indexed from the last scale so that its bounds do not name K), and m_d(T^c) is the label sum on the coarse torus T^c built from d alone, with every wrapping term dropped and E_K replaced by the sum of the unit-configuration values of the non-wrapping terms.

Given (WRAP) and (CT1), (CUB-SEED) at (n_0, q) = (2 L^m, L^i) follows from the K-free statement

  **(EB-cub)** L^(4i) log m_d(T^c_m) - log m_d(T^c_(m+i)) <= (L^i - 1)/81 - L^(4i) w(m) - w(m + i) for every d in D_H,

for one m. This replaces (EB) of row 1818. Like (EB) it is the crux in K-free form, and I do not count it as progress on the crux.

Why (WRAP) is plausible (ARGUED, not a proof). A wrapping domain at step j has linear size at least 2 L^(m+j)/M in the units of that step (j counted from the last scale), and the account's localized terms decay exponentially in that size. Summed over positions and steps the wrapping part is of order (2 L^m)^4 exp(-kappa 2 L^m / M), which is K-free and beats the factor L^(4i). What is NOT covered by this sentence: the large-field labels (a wrapping large-field region is allowed by the label sum), and the number E_K, whose torus dependence the account bounds only per site (row 1828, CA-II 141376-141386: bounded, not decaying). A per-site slack is fatal here exactly as in Remark 1 of row 1818: a slack delta per site moves the defect by delta times the volume. So (WRAP) needs E_K to be the sum of local unit-configuration values up to an absolute error, which is a statement about the account's bookkeeping of vacuum terms that I have not found in it.

### 4.4 Is the first form (the two purity tori) impossible? — NOT PROVED either way

I have no proof that an exact common representation on the purity tori cannot exist. What is established is weaker and is on file: the account does not contain it (rows 1825, 1828). Since Theorem CUB removes the need for it, I did not attack the first form.


## 5. Summary (07:50Z)

### 5.1 Answer

TERM-R is proved in part, in its second form. The consumer is changed and the change is kernel-checked: the mass gap now follows from a test on two UNTWISTED CUBIC tori, of lattice sides n_0 L^K and q n_0 L^K (Theorem CUB, `massGap_of_cubic`). With n_0 = 2 L^m and q = L^i >= 256 these are the account's own tori T_m and T_(m+i). On them the account has an exact mass identity with site normalisation 1 and a label sum (conditional on its open items). The clause "one K-free datum for both tori" is not proved; it is the open lemma (WRAP) of 4.3. So TERM-R is not closed.

### 5.2 Labels

| Statement | Label |
|---|---|
| Theorem CP (cubic defect, any factor q) | PROVED; Lean kernel-checked (`thermal_le_phiQ`) |
| Corollary CS (seed on the cube of side 2qn) | PROVED; Lean kernel-checked (`seed_of_phiQ`) |
| Lemma BR (untwisted thermal sum bounds the neutral tail) | PROVED; Lean kernel-checked (`neutralTail_of_wilsonThermal`) |
| Theorem CUB (changed consumer gives the mass gap) | PROVED; Lean kernel-checked (`massGap_of_cubic`, `su2_fixed_observable_gap_of_cubic`) |
| The two tori are the account's T_m, T_(m+i); exact mass, label sum, site-free non-wrapping data | CITED (CA-I lines in 4.1), conditional on the account's open items |
| (CT3) neutral projection | void after the change |
| (CT2) one K-free datum; (WRAP) | OPEN; plausibility ARGUED for small-field wrapping terms only |
| Cost of the change (flux sectors, factor 4 q^4 in the ideal gas) | ARGUED / GUIDE |
| First form (the two purity tori) impossible | NOT PROVED, not attacked |

All of this is the author's work in one session. No other model has read it. "Kernel-checked" means one compile on this machine, with the trusted base of 3.2.

### 5.3 What moved

- Of the three missing parts of row 1828 section D, parts (a) (non-cubic boxes, side not of the form 2 L^m) and (b) (eight twisted boxes) are off the path. Part (c) (torus-specific wrapping terms and vacuum number) remains, now on two periodic cubic tori.
- Questions (k2) and (k3) of row 1818 are no longer needed. (k1) is answered for the cubic tori by the account's label sum, in its schematic and conditional form. (k4) is unchanged.
- No endpoint of the band moved. (EB-cub) is the crux in K-free form, as (EB) was.
- For route K2 (row 1927 section 3.4): the entry is now "(WRAP) plus a seed with any rate for the class D_H on two periodic cubic tori", with the untwisted thermal sum as the readout. Theorem TR was not re-read against this readout here.

### 5.4 Tried and not done

- I did not attack (WRAP). The first step would be to read how the account defines E_K on T_m (CA-I, the section on the vacuum energy; CA-II 141276-141392) and to decide whether E_K minus the sum of local unit-configuration values is bounded by an absolute number, not per site.
- I did not generalise the Lean to a side h other than 2qn. By Corollary CS any q >= 2 works with a larger exponent; the Lean theorem asks q >= 256, so i = 1 needs L >= 257 and L = 13 needs i >= 3.
- Wrapping large-field labels are not covered by the plausibility argument of 4.3.

### 5.5 For the lead (ARGUED)

1. Check row: the two Lean files (reproduce the compile; read `CubicSeedAlong` against (CUB-SEED)), and the reading of CA-I in 4.1.
2. Next lemma: (WRAP), starting with the bookkeeping of E_K. If E_K has only a per-site bound, TERM-R fails at that point also for the cubic tori, and the failure is then exact: the vacuum number.
3. The ladder row TERM can be re-opened as TERM-cub with clauses (CT1), (CT2); (CT3) is dropped.

### 5.6 Limits, slips, credits

- Two clock times in the status log were typed by hand and were wrong; both are corrected from `date -u`. All other times are from `date -u` or the build log.
- The premise "the account's representation exists on T_m" is the account's conditional statement, not a proved theorem of this repository.
- Credits: Ethan Sussman and Levent Alpoge, with Claude and Codex as authors of their text (account, transfer operator, Lean release); Balaban (the method the account ports); Claude Fable 5.2 row 697 (Theorem D, Theorem S), Codex gpt-6-astra row 699 (Lemma E'), row 707 (shapes), the authors and checkers of Stages 0 to 4 and Purity (rows 1652-1670, 1675), rows 1818, 1825, 1828 (TERM and its reading test).

RESULT: TERM-R second form PROVED IN PART and kernel-checked in Lean (ym4d-term/GapChain/CubicDefect.lean, CubicSeed.lean; axioms propext, Classical.choice, Quot.sound): the consumer's mass gap follows from the defect q^4 log Z(N^4) - log Z((qN)^4) <= (q - 1)/81 of two untwisted cubic tori N = n_0 L^K, q >= 256, n_0 even, which are the account's tori T_m, T_(m+i); non-cubic boxes, twisted boxes and the neutral projection are off the path. OPEN: one K-free datum for both tori, lemma (WRAP) (wrapping terms and the vacuum number E_K, large-field wrapping labels), and the K-free seed (EB-cub); first form neither proved nor refuted; no band endpoint moved; unchecked by another model.
