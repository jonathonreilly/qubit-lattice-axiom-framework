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

**What it costs (ARGUED).** (i) The untwisted thermal sum holds the seven electric flux sectors, which P_0 removed. So (CUB-SEED) asks for a positive torelon energy at the chosen size, not only a neutral gap. (ii) Phi_q(n) counts the winding in all four directions with the volume of q^4 small tori (row 707 section 2: the symmetric defect overstates the thermal sum; here by a factor of order q^3). In a gapped, confining theory theta_(n^3)(n) decays exponentially in n, so both costs are paid by a larger n_0. They change the size, not the kind of statement. (iii) The number of sectors read drops from two purity tori (eight twists each) to two periodic tori.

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
