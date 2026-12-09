# Phase I report (Claude Opus synthesizer)

## 0. Provenance
- **Record read:** clone `a6fc4f5da` (2026-12-05 21:23 -0500). LANE = `~/ym4d-lead/clone/.claude/science/physics-loops/ym4d-hard-route-20261030`.
- **Rows read:** 2243-2259 (all seventeen notes in `LANE/library/cmteh-*.md`), FINISH rule 13, the yardstick line, and my Phase H files. I read Carbon's B and C files by search only.
- **Authors:**
  - Codex gpt-6.2-astra max wrote 2243, 2245, 2247, 2248, 2252 and 2253, and the checks 2254 and 2255.
  - Claude Opus 5.5 wrote 2244, 2246, 2249, 2250, 2251, 2256 and 2257.
  - Codex gpt-6-luna wrote the reading 2258. Claude Fable 5.2 wrote 2259.
- **Checks:** only 2254 (Codex, of Opus row 2241) and 2255 (Codex, of Fable row 2235) are checks. Row 2248 re-derives one formula of row 2235 by its own route. No other Phase H result has a second reader.
- **This synthesis is one reader.** I re-derived no proof. Each claim keeps its author's label unless I say otherwise.

## 1. Result
- **No endpoint moved.** Strong endpoint: 0.8160. Weak floor: existential, above 2^2800.
- **The routes converge.** Each side now ends at the same object: a neutral decorrelation at physical size, on finite boxes, at the calibrated coupling. This is a finite-volume form of the gap at one physical length.
- **The consumer is complete on paper (row 2245, unchecked).** The entrance at the actual couplings, on one physical side r, gives the October theory a gap of at least log(10/7)/(2r). If a check holds this, the problem reduces to one inequality: the entrance.
- **The entrance needs a box gap (row 2252, unchecked).** Any exit from small stiffness needs the crossing bound (9). Within relaxation-time factors, (9) is a neutral gap in physical units on the four boxes (2D)^i D^(3-i). It is also necessary for the entrance.
- **Stiffness supplies at most the charged half.** This follows from Theorem K (row 2241, checked in 2254 in its profile-wide scope) and row 2252.
- **The charged half has one open lemma (row 2257, unchecked).** The slab-to-torus bridge is proved for Z_2 and U(1). For SU(2), only the Ginibre step fails: (G-SU2)/(FU-B).
- **The scale gap is explicit.** Weak-coupling control reaches beta^(1/400) lattice units (row 2246). Physical size is exp(c beta). Nothing on file crosses that range.

## 2. What the results settle

### 2.1 Consumer (2245, Codex, unchecked)
- PROVED, conditional on the full entrance at the actual couplings (one r, cofinal periods, jointly good meshes), with these consequences:
  - simple top and gap >= log(10/7)/(2r);
  - exponentially small excited weight;
  - centered word bounds with four-copy control;
  - mesh-first limits, and equal phase means;
  - October spectrum {0} ∪ [m, ∞).
- First unproved input: the entrance (§7, L252-268). A neutral seed, a lone diagonal sequence, or two-copy control alone does not suffice.

### 2.2 Neutral half (2252, Codex on my brief, unchecked)
- PROVED:
  - Log-affinity separates both twins (rows 1948, 1953). The fundamental-adjoint plane passes only at beta_A = 0.
  - (8): loops with private links have a near-Haar law at calibrated couplings.
  - (8a): the centre-twist bound survives conditioning.
  - The countable test family (7) suffices.
  - (9) is equivalent to the neutral box gap, (10)-(11), and is necessary for the entrance.
  - Strong-coupling control holds on [0, 0.816], even D >= 26.
- Not covered: short loops, repeated-link words, and overlapping families with few private links (L139-146).

### 2.3 Self-reproducing block test (2247, Codex, unchecked)
- PROVED:
  - If the staple-moment response is <= 1/64 on each half-slab, the joined slab passes. The neutral excited trace is then <= 1/7688, with full multiplicity. With a charged budget of 1/6000, the total is < 1/3000 on all four boxes.
  - Dobrushin passes the test for beta <= 1/36.
  - The ordered spectral tail is <= 1/65536 at every cutoff.
  - A six-link odd word is invisible to chi.
- Open: (14), the single-link response <= 1/(192 N^3) at physical size.
- This is the only test on file that reproduces itself, so it is a candidate induction step.

### 2.4 Direct full pressure (2243, Codex, unchecked)
- PROVED:
  - The sheet-wiring identity, with exact cancellation of faces that have trivial holonomy.
  - Mask prices tend to 0, and the high-occupation bound holds.
  - (13) refutes the positive-part bound. I propose K1 for that inequality.
- The masks are not selective, since the twin also passes. A matched-head occupation moment does separate the twin.
- Open: (12). My reading: (12) is the entrance for the remainder, not a weaker input (rule 13 (d)).

### 2.5 Form L (2244, 2256, both Opus, unchecked)
- Both rows prove that no product reference, dressed or running-coupling, reaches the ball at order g^0. They use different tests: kappa_T >= 2/81 in 2244, and kappa >= 1/(4√3) in 2256.
- U(1) and 5D fail at the same leaf, so the obstruction is not selective. Open input: (CV).
- I propose K3. A cross-provider check comes first.
- Escape: finite-range Gaussian registers (row 2045 (8); row 2256 §8).
- If the check holds, Carbon's Track IIA in dressed-product form is dead.

### 2.6 Window stiffness (2248, 2253, 2255)
- Charge formula: checked (2255), and corroborated by 2248's independent coefficient 16 d n u^{3n}.
- The fixed-box short step is dead at small stiffness. Only wide boxes remain.
- Row 2253 PROVED the floor bound (8). It proved (S) only for weak spatial plaquettes, a modified measure. GUIDE: 15 of 18 favourable (not a proof).
- Open: (M) on [1, 11/10] in 2253, and the signed sharing (13) in 2248.

### 2.7 Charged bridge (2257, Opus, unchecked)
- PROVED:
  - The slab identity, corrected to deficit 2 p_half <= 2(n/d)H. My W5 lacked the factor 2.
  - The slab twist equals the torus twist conditioned on a flat slice.
  - The bridge for Z_2 and U(1), via flux subadditivity, Ginibre and a Laplace limit.
- For SU(2), the open step is (G-SU2)/(FU-B). GUIDE: 0 failures in 40 points (2D). Row 2258 found no SU(2) Ginibre inequality.

### 2.8 Weak-coupling reach (2246, Opus, unchecked)
- PROVED |H_r - beta - F_r| <= beta^(-4/25) on r <= n <= beta^(1/400).
- The decrement is wholly non-Abelian.
- Missing: the volume-uniform signed covariance (§4.3). Its reach is beta^(1/400) against the needed exp(c beta).

### 2.9 Lines closed or parked
- **Signed caps (2249):** K3 proposed. Activities tend to 4, and off-diagonal histories beat the saving by (9/4)^N.
- **Cross-period response (2250):** parked. Row 2245 needs the entrance at the same coupling only.
- **Ward normalization (2251):** K3 proposed. Lattice Ward operators are reflection-null, and the anisotropy source is not a Lie derivative. Parked with field work.
- **Open crux (2259):** no mechanism. GEN filters M1 only, and a beta-step needs 1/g_1 with no slack. Replaced by box-gap.
- **Reading (2258):** no charged-to-neutral theorem, no slab-to-torus inequality, no SU(2) Ginibre inequality.
- **Checks 2254 and 2255:** Theorem K holds profile-wide, but item 6 (the homogeneous and all-pin extension) fails. The charge formula holds, with the W_s correction.

### 2.10 Record errors
- 2235 L51: W_s was omitted (corrected in 2255).
- My W5: the factor 2 was missing (corrected in 2257).
- 2241: items 5, 6 and 8 overreach (2254).
- 1952 L140: the sign is reversed.
- 2241 L79: says "section 6"; it should say §7.

## 3. Consensus now
- **C1.** If 2245 holds, everything reduces to the entrance at one r, the calibrated couplings, and infinitely many cutoffs. Field, stress, calibration and multi-channel work is downstream.
- **C2.** The open steps (12), (9), (14) and (M) are forms of one difficulty: control from beta^(small power) to exp(c beta) lattice units.
- **C3.** The thermal fraction has two halves. Stiffness can supply at most the charged half.
- **C4.** A proof must fail for U(1) Coulomb, 5D weak SU(2) and the twins. The selective features on file are log-affinity, the matched-head moment and the commutator vertices. The odd word shows that plaquette monitors are blind to some states.
- **C5.** Positive-part bounds, masks, product references, cluster forms at beta_K and Ward-only normalization each fail in a proved way.
- **C6.** Strong-coupling passes carry no information about the window.
- **C7.** The SU(2) steps that are missing are exactly the ones that do not transfer from U(1).

## 4. Disagreement that remains
- **D1. Source of the neutral half:**
  - (a) a direct box bound, (9) or (14);
  - (b) a multiscale recursion (cf. the owner's retarget to effective-action KP, row 2194);
  - (c) form L with new variables.
  - My view: (a) and (b) are one problem from two ends, and 2247's test is the link. Form L (c) is behind both.
- **D2. Source of the charged half:** stiffness plus (G-SU2), or torus-direct flux suppression.
- **D3. Stiffness descent on the window:** one more round. Stop it if (G-SU2) fails.
- **D4. Field work timing:** Carbon's Track I would start it now. I defer it (owner decision R3).
- **D5. Whether this wave is progress:** 2245 and 2252 claim equivalences, not weaker inputs. Under rule 13 (d) they count as decisions, not progress.

## 5. Line accounting (kill kinds are my proposals; the lead labels them)

| Line | Rows | State | Next |
|---|---|---|---|
| Consumer | 2245 | Conditional, unchecked | check-thermalport |
| Neutral exit / box gap | 2241, 2252, 2247 | Reduced to (9) or (14) | checks of 2252 and 2247, then box-gap |
| Direct pressure | 2243 | K1 for the positive-part bound; (12) is the entrance | folded into box-gap |
| Charged bridge | 2257 | Open at (G-SU2) | su2-flux-order |
| Window step | 2235, 2253, 2248 | Open at (M), (13) | window-covariance (last round) |
| Weak reach | 2226, 2246 | Reaches beta^(1/400) | scale-reach |
| Form L | 2244, 2256 | K3 proposed | check-formL, then formL-noise |
| Signed caps | 2249 | K3 proposed | Repair eligible; lowest promise; not briefed |
| Period response | 2250 | Open, off the critical path | Parked |
| Ward normalization | 2251 | K3 proposed | Parked |
| Open crux (GEN) | 2259 | No mechanism | Replaced by box-gap |

## 6. Next probes
The order and providers are in `index.md`. Box-gap runs twice, once per provider, and the two runs do not read each other.

Why this order:
- The consumer check comes first, because every attack depends on it.
- The crux runs at once on both providers.
- The checks of 2252 and 2247 come next, because the box-gap brief cites them.
- (G-SU2) is the most concrete open lemma, and it settles D2.
- The form-L check precedes its repair.

Decision rules are listed in `index.md`.

## 7. Charter answers (updated)
- **Shape:** UV control exists at Gaussian order. A consumer from a finite-size criterion to the gap exists on paper. The problem is one finite-size criterion at physical size and the calibrated couplings.
- **Essential difficulty:** neutral control across beta^(small) to exp(c beta) lattice units, with a tool that fails for U(1), 5D and the twins.
- **Routes:**
  - the direct box gap;
  - a multiscale recursion built on a self-reproducing test;
  - (G-SU2) or torus-direct flux suppression for the charged half;
  - form L only after a repair.
- **First steps:** the ten briefs.
- **Early signs a route is wrong:**
  - it passes U(1), 5D or a twin;
  - its first open step is the entrance again;
  - it needs a constant with no slack;
  - its reach in scale stays polynomial in beta.
- **What not to spend effort on:**
  - restatements, positive-part bounds and masks;
  - cluster forms at beta_K;
  - calibration transport;
  - Ward-only stress normalization and other field work before the entrance;
  - bare-beta KP increments.

## 8. Not checked in this synthesis
- I re-derived no proof from rows 2243-2259.
- My reading of (12) as the entrance is based on L176-181 of 2243. I did not check its constants.
- The kill kinds are my proposals.
- I read Carbon's files by search only.
- I did not read codex-I.
