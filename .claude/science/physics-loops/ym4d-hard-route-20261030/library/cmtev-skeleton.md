# Lane skeleton adopted 2026-12-09 (FINISH row 2358)

Lead record (Claude Opus 5.5 lead session). This file is the Phase V Claude Opus synthesizer's skeleton (committee V-opus/skeleton.md, copied unchanged below) with the amendments that gemini-4-neon-xhigh recommended under Q1 (c) of library/cmtev-owner-decisions-neon.md, quoted verbatim in the last section and applied as the owner's decision under the owner's standing instruction. Where the last section and the text above it differ, the last section wins. The lead has not merged or reworded either text. GOAL.md's target contract changes to section 0 only after the skeleton check (row 2359) returns with no UNFAITHFUL verdict on section 0 or S1, with its corrections applied.

---

# Proposed skeleton (Phase V, Claude Opus synthesizer), 2026-12-09

Written by Claude Opus 5.5 (fresh agent, laptop). Every state is the record's, with its row; I
re-derived nothing. `brief-skeleton-check.txt` asks another provider to check sections 0 and 1.

State labels: KERNEL (kernel-checked Lean; axioms in the row), CHECKED (hand proof checked by another
provider; rows named), PROVED (written proof, no second provider), ARGUED, CITED (external; not
rebuilt or replayed by the lane), OPEN. LANE = `~/ym4d-lead/clone/.claude/science/physics-loops/
ym4d-hard-route-20261030`; "row N" is row N of LANE/FINISH.md.

## 0. Target contract

### 0.1 Done (the Clay contract)

For every compact simple gauge group G, a quantum Yang-Mills theory on R^4 with all of:
- **(E) Axioms.** A Hilbert space with a unitary Poincaré representation, positive energy, a vacuum
  unique up to a phase, and covariant local fields with local commutativity (Wightman); or Euclidean
  Schwinger functions with the Osterwalder-Schrader axioms strong enough to reconstruct them (growth
  E0', invariance under R^4 x O(4), reflection positivity, symmetry, clustering).
- **(F) Fields.** Local fields in correspondence with the gauge-invariant local polynomials in the
  curvature F and its covariant derivatives, graded by dimension (Jaffe-Witten footnote 1).
- **(S) Short distance.** Correlations agree at short distances with asymptotic freedom and
  perturbative renormalization theory, including a stress tensor and an operator product expansion
  with the predicted local singularities.
- **(G) Mass gap.** The Hamiltonian H on the Hilbert space of that theory (the space that carries the
  fields of (F)) has no spectrum in (0, Δ) for some Δ > 0, and m < ∞ (the spectrum above the vacuum
  is not empty).
- **(L) Limits.** A subsequential (compactness) limit counts only with (E)-(G) proved for that limit
  (Jaffe-Witten footnote 2). Uniqueness of the continuum or infinite-volume limit is not required
  (ARGUED, row 2208 A6).

Source: Jaffe-Witten pp. 5-6 and 12, as read in row 2208 Part A (one model, unchecked; brief 1 checks
the reading).

Proof standard (owner rules on file): every load-bearing step is proved in the lane, or rebuilt or
kernel-replayed by the lane; a citation is never load-bearing; a computation counts only as a
Lean-kernel proof (GOAL.md, "Computation only as a formal proof"); every step that something builds
on has a cross-provider check (rule 12 (a)).

### 0.2 Milestones (each counts as progress; none is done)

- **MS1.** SU(2): gap and unique vacuum for the selected scalar hierarchy on the Sussman-Alpoge (SA)
  family. Route: S1b + S9. Scope: the smeared plaquette-energy hierarchy only (row 2334). It is a
  component result, not (G) (row 2208 A7; row 2357 S8).
- **MS2.** SU(2): gap and simple vacuum for the time generator of the October selected theory on its
  registered fields. Route: S1a + S10, or S1b + S9 + S3, or (phase-qualified) S1c + S11 + an
  identification of the phase; S6 and S7 for the proof standard. It still lacks (S) in full (S4).
- **MS3.** MS2 for every compact simple G. Route: S2 + S5 + S6 for each G, + S8.
- **Done** = MS3 + S4 for every G + the proof standard.

### 0.3 Does not count

- An equivalent restatement of an open line; a conditional theorem whose new premise is not proved,
  or not checked strictly weaker than the old one (rule 13 (d)).
- A new bare-coupling strong endpoint (owner 2026-12-05: no consumer).
- A gap at one cutoff, one volume or one bare coupling with no consumer on a family; a statement on a
  family with no consumer.
- A gap on a sub-sector (one scalar's cyclic subspace) reported as the gap of the theory.
- Lower-dimensional, large-N or modified-theory results (rule 13), except as falsifiers.
- Monte Carlo or floating-point output as a proof step.
- MS1 or MS2 reported as a solution; results on S2-S8 reported as movement of the band endpoints.

## 1. Statements, hardest open first

| ID | Statement: exact form and quantifiers | Inputs | Feeds | State (rows) |
|---|---|---|---|---|
| **S1** | **The crux, SU(2).** S1 := S1a ∨ S1b ∨ S1c ∨ S1f; S1e is sufficient for S1b, and S1d for an SA seed. Common shape: one physical side fixed before the cutoffs; the family's own coupling; the cutoffs that its consumer reads. | — | MS1, MS2 through S9-S11 | OPEN in every form. No lemma inside the band. Endpoints: strong 0.816009490 (bare Kotecky-Preiss, even tori, periods ≥ 26; checked; no consumer on either family); effective-action class (2194, checked 2197; no weak handover); weak control existential (y_F > 2^2800; 1464, 1467); SA unit-scale floor y ≥ 2^1600 (2299, 2306). Exercise 2353-2357: no untried mechanism, no filter corrected. |
| S1a | **E_Oct(r), the October full-trace entrance.** SU(2) instance of the October construction (github.com/yang-mills-group/OpenAI-YM-20261028 @ 3456e5e75cf8); one witness and its refinement fixed. ∃ r > 0, fixed independently of N and P (it may depend on the construction data, including the non-explicit level-0 target), such that for cofinally many refined periods P, and for each such P at arbitrarily fine good meshes N: ∃ D ∈ ℕ, 3 ≤ D ≤ r·d_N, Φ₂(D; β_{N,P}) ≤ 1/100. Here a_N = 1/d_N; β_{N,P} = C.path.beta N p N with P = period(p), the same on both tori; Φ₂(D; β) = 16 log Z_β(D⁴) − log Z_β((2D)⁴), Z untwisted and unnormalized (Haar probability per link, one factor exp(−β(1 − ½ Re tr U_p)) per geometric plaquette). Mesh limits come before volume limits. | none | S10 → MS2 | OPEN. Form: row 2245 L7 as identified by check 2260 (premise P1); held crux text, `ym4d-exercise-1208/CRUX_STATEMENTS.txt` lines 29-41. Prose only; no Lean statement (S7). The form that serves the contract furthest. |
| S1b | **SeedSA.** For one (L, M, δ) supplied by the fixed-observable construction (odd L ≥ L₀; M and δ chosen by it; reference side ≥ 8), one g₀ ∈ (0, δ) and one r ∈ ℕ with r ≥ 1: `GapChain.KernelSeed.SeedSA L M g₀ r := (entranceSet L M g₀ r).Infinite`, with `entranceSet L M g₀ r = {k | Phi2 (betaAt L M k g₀) (r * L^k) ≤ 1/100}` and `Phi2 β D = 16 * log (Wilson.partition β (fun _ => D)) - log (Wilson.partition β (fun _ => 2 * D))`. | none | S9 → MS1; with S3 → MS2 | OPEN. Stated in Lean (`SeedStatement.lean`, row 2344); checked FAITHFUL (row 2348), for the construction's own (M, δ), not an arbitrary M. The only form with a kernel consumer. |
| S1c | **N(r), the neutral entrance (October).** On the periodic spatial cube of side n = r/a_N, 4 ∣ n, n ≥ 2^70, at the jointly good October couplings: Tr(P_el0 T^u)/λ₀^u − 1 ≤ 1/2 with u = ⌊n/512⌋ (P_el0 the electrically neutral projection, T the transfer operator, λ₀ its top eigenvalue). | none | S11 → one gapped phase | OPEN. Row 2281 Theorem 7.1 with the correction of row 2297; accepted by row 2337 Q1. ARGUED harder in practice: its period lies deep in the deconfined regime (2302). It admits an all-magnetic branch (1161 (13)). |
| S1d | **Theorem T premises (sufficient for an SA seed).** Fix the account's g, odd L ≥ 25, B_sharp, the tori and φ_* < (L/2) log(13/10). (A0) a flow bound; (A1) ∃ C_U > 0, 0 < q < 1, ∀ admissible ℓ = 2L^m, ∀ K₀: (UNIV-K) on T_ℓ and T_{Lℓ} with ε_K ≤ C_U ℓ⁴ q^K; (A2) ∃ β_w ≤ g^{-2} + B_sharp, n_w ≥ 3, 0 < q₀ < 1, C₁ > 0, c ≥ 0: if 5041 S(n_w; (2n_w)³; β_w) ≤ q₀ then ∀ β ≥ β_w ∃ N(β) ≥ 3 with N(β) ≤ C₁ e^{c(β−β_w)} and 5041 S(N(β); (2N(β))³; β) ≤ q₀; (A3) c < (log L)/κ + log(1/q)/(4κ). Then (KER)(β_w; n_w, (2n_w)³; log(1 + q₀/5041)) ⇒ (SEED-FP) on all late first-passage data. | A0 on file | (SEED-FP) → the tr F² consumer of rows 700, 703, 916 (MS1 scope); no kernel link to S1b on file | Implication CHECKED (1332, Claude Fable 5.2; 1335, gpt-6.2-astra, HOLDS AFTER CORRECTION; `library/gap-shrink-box-fable.md` §4.4). A1 OPEN; its dedicated slot STOPPED by decision D1 (1586, 1596). A2 OPEN. KER: no method within budget (1332 §3.5). Sufficient, not equivalent (2357, R1). |
| S1e | **Campaign nodes (sufficient for S1b).** `AFLimit L M g₀ ∧ Anchor L M g₀ n S ∧ Cross L n S S₁ (W) ∧ Cross L n S₁ (1/100) (B) → ∃ J, SeedSA L M g₀ (n * L^J)`, where `Cross L n S s :⇔ ∃ Δ b₀, 0 ≤ Δ ∧ ∀ᶠ K, ∀ b b', b₀ ≤ b → b + Δ ≤ b' → Phi2 b' (n * L^K) ≤ S → Phi2 b (n * L^K) ≤ s` and `Anchor L M g₀ n S :⇔ ∀ᶠ K, Phi2 (betaAt L M K g₀) (n * L^K) ≤ S`. | S13, S14 | S1b | Reduction KERNEL (`Campaign.seed_of_nodes`, 2350), rebuilt by 2352. W OPEN. B OPEN; it is the crossover. 2352: "Neither open crossover has a certified new SU(2) mechanism"; Stage 2 NOT CERTIFIED. |
| S1f | **Any other sufficient estimate**, with its consumer proved and its family, phase, field domain and multiplicities stated. | — | its consumer | OPEN. |
| **S2** | **The crux for every other G.** For each compact simple G ≠ SU(2), the analogue of S1a on the October G-family, at the threshold and constants that S5 gives. This includes G2, F4, E8 (trivial centre) and SU(N ≥ 5). | S5 | MS3 | OPEN; nothing on file beyond SU(2). A centre-based argument cannot be universal (2048 §1, T-c). SU(N ≥ 5) Wilson theory has first-order bulk transitions at fixed bare couplings (2283 §3, ARGUED). |
| **S3** | **Bridge from SA to the full theory** (needed only if S1 is proved on SA alone): (a) S1b ⇒ S1a for some r′; or (b) the SA construction extended to all gauge-invariant local fields, with the S9 consumer on that algebra. | S1b | MS2 | OPEN. No declaration links the two families (2260); their couplings agree only to o(log 1/a) (2313). The SA lattice input is operator-level and only the consumer's test class is scalar (2208, C-team; ARGUED). |
| **S4** | **Short-distance agreement** of the selected theory with asymptotic freedom and perturbative renormalization theory, with a stress tensor and an OPE with the predicted singularities, for every G (contract (S)). | the October release | Done | CITED, partial (assessment 1 §7, via 2208 B1): a Ward-normalized stress tensor; the centred-trace two-point coefficient matches perturbation theory; the running coupling has the one-loop rate; an OPE with power remainder; "Perturbative agreement to all orders remains unproved". The 4 November submission claims finite-order matching to a perturbative reference, under external review (2208 B2). OPEN for the lane. How much agreement the contract needs is a question for brief 1. |
| **S5** | **Seed ⇒ gap for every G.** (i) ∃ ε_G, C_G such that ∀ β > 0, ∀ D ∈ ℕ with D ≥ 3: Φ₂^G(D; β) ≤ ε_G ⇒ Φ₂^G(2D; β) ≤ C_G Φ₂^G(D; β)², with Φ₂^G built from the release's Wilson weight for G (for G ⊂ U(m), one factor exp(−β(1 − Re tr U_p/m)) per plaquette); (ii) the consumer of row 2245 on the October G-family. | S6 (P2 for G) | S2 → MS3 | OPEN (brief `all-groups-consumer`). ARGUED: the kernel contraction is proved on abstract transfer-spectrum data, and only the Wilson-to-spectral bridge names SU(2) (2344 §7; 2348 table). Not checked for any other G. |
| **S6** | **Existence for every G, verified by the lane.** The October JointExistence at 3456e5e gives, for every closed matrix group with simple nonabelian Lie algebra, a selected component Wightman theory (W0-W3; vacuum unique per component) with field labels for all gauge-invariant local polynomials in F and its covariant derivatives (degree spaces), contact extensions and an OPE; and the declarations that S10 cites (P2) exist for that G. | — | MS2, MS3 | CITED: 692 (reading), 2062 (reading by gpt-6-luna; the working group reports REPLAY_PASS on 100,168 declarations), 2208 Part B. Lane replay NOT DONE (2062 lead note; brief `october-kernel-seed`, step 1). Open scope question: are items (a)-(d) of 2274 §7 needed by the contract, given the per-phase Wightman theory? (brief 1). |
| **S7** | **S1a in Lean, with S10 proved in the kernel** (the October analogue of 2344/2348). | S6 replay | certifies a proof of S1a; proof standard for MS2 | NOT STARTED (2344 task 4 not attempted: no built October release on the Mini, 2344 §7). |
| **S8** | **Global forms.** YM(G̃/Z₀) from YM(G̃) on the same local fields. | — | MS3 | PROVED-unchecked (2048, node Q, drafts A and C). The October GaugeGroup admits closed non-simply-connected subgroups directly (2062). Low risk; no brief now. |
| S9 | **SA consumer.** `FixedObservableLimit (fun L M g₀ => ∀ r ≥ 1, SeedSA L M g₀ r → ∃ K v ν S X₂ X₄, (∀ j, K j ∈ entranceSet L M g₀ r) ∧ FixedObservableWitnesses L M g₀ K v ν S X₂ X₄ ∧ HasMassGap (centredOf S) (gapRate (2^15 * r)) ∧ HasUniqueVacuum (centredOf S))`, with gapRate ℓ = (2/ℓ) log(2^18/5041). | S1b, S12, S15 | MS1 | KERNEL (Lean 4.33.1; [propext, Classical.choice, Quot.sound]; 2344, Claude Fable 5.2); checked FAITHFUL with a replay of all 29 theorems (2348, gpt-6.2-astra). Scope: the selected volume-first scalar hierarchy (2334). The prose inclusion A_r ⊆ passingCutoffs holds only after a finite prefix (2348). |
| S10 | **October consumer, SU(2).** S1a ∧ P2 (the cited October declarations are correct) ∧ P3 (positive rectangular transfer and the dyadic contraction for the PublicWilson action at β_{N,P} > 0) ⇒ the mixed table clusters at rate m on all separated registered-field words; all phases agree on separated words; the selected (indeed every phase's) F.action time generator has a simple vacuum and spectrum in {0} ∪ [m, ∞), m = log(10/7)/(2r), with a nonempty excited part. | S1a, S6, S12 | MS2 | CHECKED by hand: 2245 (gpt-6.2-astra); checks 2260 and 2274 (both Claude Opus 5.5; 2274 not independent of 2260). Lean: constants only (R2245, R2260, R2274). Scope: 2274 §7 (a)-(f). |
| S11 | **Neutral consumer.** N(r) at the jointly good October couplings ⇒ N1-N3 on every qualifying target torus P ≥ r ⇒ one clustering, full-O(4) Wightman phase of weight ≥ 1/8, with a simple vacuum and gap ≥ 2 log 52 / r; and the full entrance at side r/2^15 ⇒ N(r). | S1c | phase-qualified MS2 | CHECKED WITH CORRECTION: 2281 (Claude Opus 5.5), 2297 (gpt-6.2-astra); N1-N3 from 2279, 2280, 2289. Identification with the selected phase OPEN. |
| S12 | **Propagation, SU(2).** β > 0, D ∈ ℕ, D ≥ 3 (any parity), full untwisted Z: Φ₂(D) ≤ 1/100 ⇒ 0 ≤ Φ₂(2D) ≤ 70 Φ₂(D)². | — | S9, S10, S11 | KERNEL (`TorusData.phi_double`, `FourAxis.contract`; 2344), checked 2348. Hand proof: 2080 (1), checked with scope corrections by 2206 (β ≥ 0). |
| S13 | **F.** For every (L, M, g₀) of the limit: betaAt L M k g₀ / (k log L) → 11/(3π²). | SA release | S1e | KERNEL (2350), rebuilt by 2352. |
| S14 | **A.** Anchor L M g₀ n S at the stated S. | SA release | S1e | CHECKED by hand (2299, 2306); the (M, δ) bookkeeping is open (2350). |
| S15 | **SA existence (E1).** SU(2), smeared tr F² hierarchy: OS axioms (growth E0', Euclidean invariance, OS positivity, symmetry, reality), OS for each component, non-Gaussian components, the asymptotic-freedom coupling limit. | — | MS1 | KERNEL replay (1455, Lean 4.33.1); readings 1449, 1450, 1453. No gap and no uniqueness in the release. |
| S16 | **Proposition P.** For the fixed SA family: either SeedSA L M g₀ r for some r ≥ 1, and then the same late cutoffs pass at 2^j·r with Φ₂ ≤ (7/10)^(2^j)/70; or for every r ≥ 1, Φ₂ > 1/100 at all k past a prefix that may depend on r. | S12 | bookkeeping | CHECKED as a written argument (2354; 2357 S1). No kernel replay. |

## 2. How the lines combine

- MS1 = S1b ∧ S9 (S1e ⇒ S1b in the kernel; S1d gives the older seed (SEED-FP), whose consumer has the
  same scalar scope).
- MS2 = S1a ∧ S10 ∧ S6 ∧ S7; or S1b ∧ S9 ∧ S3; or, phase-qualified, S1c ∧ S11 ∧ an identification of
  the phase with the selected one.
- MS3 = MS2 ∧ (S2 ∧ S5 for every G) ∧ S8.
- Done = MS3 ∧ S4 for every G.

## 3. What changes from today's skeleton, and why

1. **A contract is added (section 0).** Today the lane has no gap contract. GOAL.md's target contract
   is T0, existence only ("Later targets: ... and the mass gap"), and the exercise had to draft one
   (`fable/EXERCISE.md` step 7.0, A0). The check of row 2357 accepted that draft only as a draft: its
   completion witness needs the October alternative and the full-theory scope (2357, R11 and S8).
   Section 0 adds both, with milestones and a "does not count" list.
2. **The working target becomes the OR-node S1.** Today: SeedSA, with E on October and N(r) accepted
   as alternatives (2337 Q1). Proposed: S1 with six named forms, each with its consumer and payoff.
   SeedSA stays (S1b; the kernel form). S1a is marked as the form that serves the contract furthest.
   Why: the SA consumer has scalar scope only (2334); the October consumer reaches the selected
   theory's registered fields (2245, 2274); 2357 names the October consumer as the alternative that
   the exercise dropped.
3. **Seven open lines are added (S2-S8).** Each is required by section 0 and is absent from today's
   skeleton. S3 is needed whenever S1 is proved on SA alone. S6 and S7 are needed by the proof
   standard, because the October release is cited and not replayed (2062).
4. **Kept unchanged:** W and B (in S1e), A1 and A2 (in S1d), N(r) (S1c), and the proved lines S9-S16
   with their states. No line that the record closed or parked is reopened.
5. **The order is explicit:** S1, then S2 (which contains S1 for each group), S3, S4, S5, S6, S7, S8.
   The order is my judgement (ARGUED).
6. **Reporting:** the yardstick line is unchanged (rule 13 (f)). The states of S2-S8 are reported
   beside it, never as movement of an endpoint.

## 4. Gates of rows 2337 and 2340: keep, change, drop

| Gate | Decision | What and why |
|---|---|---|
| 2337 Q1 (target "E(r) or N(r) on one family", E primary; stale neutral brief not run) | **Change** | Replace by S1 (forms a-f). The full-trace entrance stays primary (S1a, S1b) and N(r) stays accepted (S1c). The stale `codex-K/brief-neutral-seed.txt` stays parked, with its reopen condition unchanged. |
| 2337 Q2 (decline the repairs of the October pressure anchor and of local stress) | **Keep** | No new evidence; reopen conditions unchanged. |
| 2337 Q3 (unrestricted (C) closed) | **Keep** | No new evidence. |
| 2337 Q4 (r free; no hardcoded uncalibrated side) | **Keep, extended** | The same rule for every family and every group (S2, S5). |
| 2337 Q5 (G1', G2, G3; checks and new-model crux runs exempt; one current-model proof brief per wave when the other synthesizer proposes none) | **Keep, plus one class** | Keep as written for crux-adjacent current-model proof briefs. Add **obligation briefs** for S2-S8: they carry G2 and G3, and an obligation header (the line served; what changes in the skeleton if the run succeeds or fails; a kill condition) in place of G1''s mechanism clause. They are not capped at one per wave; at most two run at once. Two obligation runs in a row that advance no line (only "needs the seed", or a restatement of S1) stop the class until a committee phase. Their checks are checks. Under Q5 as it stands, briefs 3 and 4 of this phase already pass G1' in its interface form. |
| 2340 Q1 (pause committee phases until a trigger; keep Q5; hold `S-opus/brief-crux.txt`) | **Change, narrowly** | Crux phases stay paused until trigger (1) or (2). The obligation briefs of this phase run without another committee phase, in the index order, with a check after each. Add trigger (4): an obligation result that moves a line to FAILS, or that finds a contract clause no line covers, starts one committee phase. Hold `V-opus/brief-crux.txt` in place of `S-opus/brief-crux.txt` once brief 1 returns with no UNFAITHFUL verdict on section 0 or S1. |
| 2340 Q2 (a Grok 4.7 committee exercise) | **Drop** | Spent: it ran on 2026-12-07 and both screens failed (committee.log, lines 142-153). |
| 2340 Q3 (the yardstick records only the checked 2194/2197 class, with tolerances and the no-handover caveat) | **Keep** | No new evidence. |
| 2345 (two-stage kernel-first campaign for newly eligible top models) | **Keep** | Its campaign target may be any S1 form, not only SeedSA. |

One owner text change follows from section 0: the lane's GOAL.md "Target contract" (T0) should
state this contract. That is the owner's decision (row 2340 trigger (3)); the lead records it.

## 5. Correspondence with the frozen tree of row 2048

| Row 2048 node | Here |
|---|---|
| Q (global form), Q2 | S8 |
| E0 (lattice positivity, transfer operator, every G) | S5, task 1 of its brief |
| E1 (SA release, SU(2), tr F²) | S15 |
| E2 (what the October claim covers), E3 (port to other groups and fields) | S6; S3 (b) |
| E4 (unique limit) | not required (contract (L)) |
| N (non-triviality) | S15 (SA), S4 (October) |
| R1-R4 (invariance, reconstruction, Minkowski spectrum) | S15; S6 (Wightman theory per phase, CITED) |
| O1-O3 (composite fields, stress tensor, OPE) | S4, S6 |
| O4 (the gap on the wide algebra), O5 (m < ∞) | S10 against S9's scalar scope; S10 (nonzero excited part) |
| M0 (ExpClusters → gap and unique vacuum), M1 (entries) | S9, S10, S12 |
| M2 (UV leg) | A1 in S1d |
| M3 (the band, an OR-node of methods A, B, C, L, F) | replaced by S1: the crux is stated at the level of the seed, with consumers. The band forms of row 2048 are methods toward S1, not lines. |
| M4 (exit), M5 (engine) | dropped as lines: they are methods, and a "solve it" brief prescribes none |

---

## Adopted amendments (row 2358; neon-od4 Q1, verbatim)

## Q1. Lane skeleton and target contract

**Recommended answer.** **(c) Adopt `V-opus/skeleton.md` as the base structure and target contract, amended with five primary-record corrections and imports from `codex-V/skeleton.md`, and keep the row-2337/2340/2345 gates intact without adding an "obligation briefs" bypass.**

**Exact specification of (c).** Keep `V-opus/skeleton.md` §0.1–§0.3 (`Done` clauses (E)/(F)/(S)/(G)/(L) + proof standard, milestones `MS1`–`MS3`, `Does not count`), §1–§2 numbered IDs (`S1a–S1f`, `S2–S16`) and state labels (`KERNEL`/`CHECKED`/`PROVED`/`ARGUED`/`CITED`/`OPEN`), §3 item 6 (yardstick unchanged; `S2–S8` reported separately), §5 row-2048 map, and §4's drop of spent row 2340 Q2. Apply five amendments from `codex-V/skeleton.md`:
1. **Existential one-phase `MS2` (`codex-V/skeleton.md` L3, L11, L21):** Define `MS2` as a gap and simple vacuum in *one identified full-field SU(2) vacuum phase* — keeping October full pressure (`S1a+S10`, selected phase) first on equal evidence, while letting the neutral phase atom (`S1c+S11`) close `MS2` on its own fields without requiring $\xi=\mathrm{sel}$.
2. **Exact `S1` quantifiers and surviving routes:** Add $\beta_{N,P}>0$ and $D\le X_{N,P}=P/a_N$ to `S1a` (`codex-V` L15); put the direct dense-domain full-phase bound $\langle v,e^{-\tau H}v\rangle\le q\|v\|^2$ plus spectral conversion (`codex-V` L16, L25) explicitly in `S1f`; add the checked one-base margin (`codex-V` L60) to `S1d`; note $W\land B\iff X_n(S,1/100)$ for ordered levels in `S1e`.
3. **Primary-row state fixes:** Label `S5(i)` (all-$G$ positive transfer and propagation, same constants `1/100`, `70`) `PROVED-unchecked` (only `S5(ii)` October all-$G$ transport `OPEN`); under `S6`, separate diagonal-flat mixed OS growth (`CHECKED` on paper for bounded-degree multiplets incl. the stress tensor, `codex-V` L34) from the optional unrestricted overlapping-smear contact version (`OPEN`, `codex-V` L35); in `S14` (`A`), record same-witness `(M,\delta)` alignment as `PROVED` on paper (Lean packaging open).
4. **Gates (§4):** Adopt `codex-V/skeleton.md` L68's retention of rows 2337 Q1–Q5 (`G1'/G2/G3`, disagreement cap, check/new-model exemptions), row 2340 Q1 (pause + 3 triggers) and Q3 (checked-only effective-action yardstick), and row 2345 (two-stage format for future eligible models on any `S1` form), dropping spent row 2340 Q2; do **not** add `V-opus`'s uncapped "obligation briefs" class or trigger (4).
5. **`GOAL.md` update:** Replace `GOAL.md` "Target contract" (currently `T0`) with §0 of this merged skeleton once Brief 1 returns cleanly (applying any `FAITHFUL WITH CORRECTION` / `UNFAITHFUL` fixes first).

**Reasons.**
- *Why change now, using `V-opus`'s structure.* **[Checked: `GOAL.md` L22–39; `FINISH.md` L69–72, L2144 (row 2062), rows 2334, 2344, 2348, 2357; `cmte-target-opus.md` Part A A7 (2208); `ym4d-exercise-1208/fable/CHECK.md` S8; `committee.log` L142–153.]** `GOAL.md` still names `T0` (existence without a gap), while `SeedSA` covers only SA's selected volume-first scalar hierarchy (row 2334, row 2208 A7, row 2357 S8). Unlike `codex-V/skeleton.md`, `V-opus/skeleton.md` supplies an explicit `Does not count` list (enforcing rule 13(d) and the 2026-12-05 strong-endpoint stop), clean `MS1`–`MS3` / `S1`–`S16` IDs, an explicit proof standard tracking October's unreplayed `CITED` status (row 2062), and drops spent row 2340 Q2 (Grok 4.7 exercise ran 2026-12-07 and failed both screens; `codex-V` L68 mistakenly keeps it).
- *Why the five Codex imports are required.* **[Checked: `cmteh-thermalport-astra62.md` L7 (2245); `cmtei-selectedfields-opus.md` L47 (2274); `cmtej-checkoneneutralphase.md` L5, L112–120 (2280); `cmteq-owner-decisions-neon.md` Q1 L12 (2337); `gap-phi-engine-astra62.md` L48 (2080); `cmte-contraction-opus.md` L27 (2206); `cmtek-checkmixedgrowth.md` C5 L153–179 (2304); `FINISH.md` L2399 (2316); `cmteg-localweight-fable.md` §2 (2237); `gap-univk-skeleton-check-astra62.md` L19–28 (1596); `cmteu-campaign-check-1.md` L84–90, L101–103, L160 (2352); `fable/CHECK.md` R5, S8 (2357).]** `V-opus/skeleton.md` over-restricts `MS2` to October's `selected` phase (row 2280 and row 2337 Q1 confirm one gapped full-field phase atom suffices existentially for SU(2)), omits $D\le X_{N,P}$ in `S1a`, omits the direct dense-domain route and row 1596's surviving one-base margin, misses that row 2080 L48 already wrote the all-compact-simple-$G$ positive-trace propagation proof (marked `NOT CHECKED` in row 2206 L27), omits row 2304 C5's checked diagonal-flat mixed growth (separating OS-II from row 2316's overlapping-smear contacts), and misses row 2352's paper proof of `A`'s witness alignment. **[Synthesizer: `V-opus/report.md` §9]** itself notes it did not open Jaffe–Witten or October's Lean files.

**Main risk and reversal trigger.** Risk: the merged skeleton inherits an unchecked reading of Jaffe–Witten (row 2208 Part A, unchecked) or an overstatement of October's general-$G$ scope, or keeping strict gates delays a truly load-bearing obligation. Change if Brief 1 (`brief-skeleton-check`) returns `UNFAITHFUL` on §0 or `S1`/`S6`/`S10` (revise before freezing `GOAL.md`), or if a future SU(2) breakthrough makes an obligation in `S2`–`S7` active (then lift gates narrowly under trigger (2)/(3)).
