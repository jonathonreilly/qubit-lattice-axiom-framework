Provenance: Claude Opus 5.5 (claude-opus-5-5), 2026-12-09, FINISH row 2361; repair of row 2359 corrections; not an audit. Editor only: applies the corrections of library/cmtev-skeleton-check.md (row 2359) to library/cmtev-skeleton.md (row 2358) with its adopted amendments folded in. No new estimate or claim.

# Lane skeleton, revision r1 (FINISH row 2361)

Base: the skeleton adopted in row 2358 (`library/cmtev-skeleton.md`): the Phase V Claude Opus synthesizer's skeleton (committee V-opus/skeleton.md) with the five amendments that gemini-4-neon-xhigh recommended under Q1 (c) of library/cmtev-owner-decisions-neon.md, applied as the owner's decision under the owner's standing instruction. In this revision the five amendments are folded into the body; no separate amendment section remains. The corrections of the skeleton check of row 2359 (`library/cmtev-skeleton-check.md`, OpenAI Codex gpt-6.2-astra xhigh) are applied. GOAL.md's target contract changes to section 0 only after the skeleton check returns with no UNFAITHFUL verdict on section 0 or S1, with its corrections applied (rows 2358 and 2359). Row 2359 returned UNFAITHFUL on section 0 and on S1e and S1f, and records that this condition is unmet. This revision has not been checked.

---

# Skeleton (Phase V base, with amendments and row 2359 corrections)

Base text written by Claude Opus 5.5 (fresh agent, laptop). Every state is the record's, with its row; the
base author re-derived nothing. `brief-skeleton-check.txt` asked another provider to check sections 0 and 1
(row 2359).

State labels: KERNEL (kernel-checked Lean; axioms in the row), CHECKED (hand proof checked by another
provider; rows named), PROVED (written proof, no second provider), ARGUED, CITED (external; not
rebuilt or replayed by the lane), OPEN. LANE = `~/ym4d-lead/clone/.claude/science/physics-loops/
ym4d-hard-route-20261030`; "row N" is row N of LANE/FINISH.md.

## 0. Target contract

### 0.1 Done (the Clay contract)

For every compact simple gauge group G, a quantum Yang-Mills theory on R^4 with all of:
- **(E) Axioms.** The Wightman axioms in their full strength: a Hilbert space with a unitary Poincaré
  representation; the spectrum condition (positive energy); a unique invariant vacuum (unique up to a
  phase); tempered fields on a common dense cyclic domain, covariant, with positivity and local
  commutativity. Or a Euclidean construction sufficient to recover them. Euclidean Schwinger functions
  with the Osterwalder-Schrader axioms (growth E0', invariance under R^4 x O(4), reflection positivity,
  symmetry, clustering) are one sufficient reconstruction route; this list is not an abridged axiom set.
- **(F) Fields.** For each dimension bound d, the space of local fields of dimension ≤ d corresponds to
  the space of gauge-invariant local polynomials of dimension ≤ d in the curvature F and its covariant
  derivatives (filtered by dimension; renormalization and mixing allowed). A canonical homogeneous basis
  or a polynomial-by-polynomial bijection is not required (Jaffe-Witten footnote 1).
- **(S) Short distance.** Correlations agree at short distances with asymptotic freedom and
  perturbative renormalization theory, including a stress tensor and an operator product expansion
  with the predicted local singularities.
- **(G) Mass gap.** The Hamiltonian H on the Hilbert space of that theory (the space that carries the
  fields of (F)) has no spectrum in (0, Δ) for some Δ > 0. Let m be the supremum of such Δ; require
  m < ∞. With a positive gap this means that there is positive-energy spectrum (the spectrum above the
  vacuum is not empty); it requires neither an isolated first particle nor an eigenvalue at the threshold.
- **(L) Limits.** A subsequential (compactness) limit counts only with (E)-(G) proved for that limit
  (Jaffe-Witten footnote 2). Uniqueness of the continuum or infinite-volume limit is not required
  (ARGUED, row 2208 A6).

Source: Jaffe-Witten pp. 5-6 and 12, as read in row 2208 Part A; checked against the official problem
by row 2359 (Codex), FAITHFUL WITH CORRECTION; its corrections are applied above.

Proof standard (owner rules on file; these are owner requirements additional to Jaffe-Witten): every
load-bearing step is proved in the lane, or rebuilt or kernel-replayed by the lane; a citation is never
load-bearing; a computation counts only as a Lean-kernel proof (GOAL.md, "Computation only as a formal
proof"); every step that something builds on has a cross-provider check (rule 12 (a)).

### 0.2 Milestones (each counts as progress; none is done)

- **MS1.** SU(2): gap and unique vacuum for the selected scalar hierarchy on the Sussman-Alpoge (SA)
  family. Route: S1b + S9. Scope: the smeared plaquette-energy hierarchy only (row 2334). It is a
  component result, not (G) (row 2208 A7; row 2357 S8).
- **MS2.** SU(2): gap and simple vacuum for the time generator in one identified full-field SU(2)
  vacuum phase, on its fields. Routes, October full pressure first on equal evidence: S1a + S10 (the
  selected phase); or S1b + S3 (a), then S10; or S1b + S9 + S3 (b); or S1c + S11 (the neutral phase
  atom, on its own fields, without ξ = sel). Verify the October declarations used on an October route. For the S1a spectral implication, either S7 or a complete checked hand proof meets the proof standard. It still lacks
  (S) in full (S4).
- **MS3.** MS2 for every compact simple G (for each G, one identified full-field vacuum phase). Route:
  S2 + S5 + S6 for each G. For a quotient group, S8 (descent from a cover) is an alternative to the
  direct route, not an additional step.
- **Done** = for every compact simple G there exist one construction, one admissible limit and one
  identified full-field vacuum phase ξ in which (E), (F), (S) and (G) all hold: MS3 with S4 proved at
  the same phase ξ as the gap, for every G, + the proof standard. Ultraviolet agreement in one phase and
  a gap in another do not give Done. On the neutral route the missing short-distance clauses are proved
  at its atom; proving that the atom is sel is not needed.

### 0.3 Does not count

- An equivalent restatement of an open line; a conditional theorem whose new premise is neither proved
  nor checked strictly weaker than the old one (rule 13 (d)).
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
| **S1** | **The crux, SU(2).** S1 := S1a ∨ S1b ∨ S1c ∨ S1f; S1e is sufficient for S1b, and S1d for an SA seed. Each disjunct has its own conclusion: S1b → MS1 (through S9); S1a → MS2 (through S10); S1c → MS2, one identified phase (through S11); S1f → the scope its proof delivers. The OR alone supplies neither both milestones nor a full-field gap. Common shape of the lattice forms: one physical side fixed before the cutoffs; the family's own coupling; the cutoffs that its consumer reads. A direct continuum S1f needs no lattice side or cutoff quantifier. | — | per disjunct, as stated: MS1 through S9; MS2 through S10 or S11 | OPEN in every form. No lemma inside the band. Endpoints: strong 0.816009490 (bare Kotecky-Preiss, even tori, periods ≥ 26; checked; no consumer on either family); effective-action class (2194, checked 2197; no weak handover); weak control existential (y_F > 2^2800; 1464, 1467); SA unit-scale floor y ≥ 2^1600 (2299, 2306). Exercise 2353-2357: no certified untried mechanism in the search performed (the search did not exhaust possible mechanisms); no filter corrected. |
| S1a | **E_Oct(r), the October full-trace entrance.** SU(2) instance of the October construction (github.com/yang-mills-group/OpenAI-YM-20261028 @ 3456e5e75cf8); one witness and its refinement fixed. ∃ r > 0, fixed independently of N and P (it may depend on the construction data, including the non-explicit level-0 target), such that for cofinally many refined periods P, and for each such P at arbitrarily fine good meshes N: β_{N,P} > 0 and ∃ D ∈ ℕ, 3 ≤ D ≤ min(r·d_N, X_{N,P}), Φ₂(D; β_{N,P}) ≤ 1/100. Here a_N = 1/d_N; X_{N,P} = P/a_N; β_{N,P} = C.path.beta N p N with P = period(p), the same on both tori; Φ₂(D; β) = 16 log Z_β(D⁴) − log Z_β((2D)⁴), Z untwisted and unnormalized (Haar probability per link, one factor exp(−β(1 − ½ Re tr U_p)) per geometric plaquette). Mesh limits come before volume limits. | none | S10 → MS2 | OPEN. Form: row 2245 L7 as identified by check 2260 (premise P1); held crux text, `ym4d-exercise-1208/CRUX_STATEMENTS.txt` lines 29-41. Prose only; no Lean statement (S7). The form that serves the contract furthest. |
| S1b | **SeedSA.** For one (L, M, δ) supplied by the fixed-observable construction (odd L ≥ L₀; M and δ chosen by it; reference side 2L^M ≥ 8), then one g₀ ∈ (0, δ) and one r ∈ ℕ with r ≥ 1, all chosen before k: `GapChain.KernelSeed.SeedSA L M g₀ r := (entranceSet L M g₀ r).Infinite`, with `entranceSet L M g₀ r = {k \| Phi2 (betaAt L M k g₀) (r * L^k) ≤ 1/100}` and `Phi2 β D = 16 * log (Wilson.partition β (fun _ => D)) - log (Wilson.partition β (fun _ => 2 * D))`. | none | S9 → MS1; with S3 → MS2 | OPEN. Stated in Lean (`SeedStatement.lean`, row 2344); checked FAITHFUL (row 2348), for the construction's own (M, δ), not an arbitrary M. It requires infinitely many passing k, not every late k. The only primitive entrance with a kernel consumer; S1e has a composed kernel consumer. |
| S1c | **N(r), the neutral entrance (October).** With the order of S1a (one witness and refinement fixed; then one admissible r > 0; then cofinally many refined periods and, at each, arbitrarily fine jointly good meshes), with n = r/a_N an integer, 4 ∣ n, n ≥ 2^70 on those pairs: on the periodic spatial cube of side n, at the jointly good October couplings, Tr(P_el0 T^u)/λ₀^u − 1 ≤ 1/2 with u = ⌊n/512⌋ (P_el0 the electrically neutral projection, T the transfer operator, λ₀ the full top eigenvalue of T on that very box; the trace sums the neutral powers with multiplicities; all twists and rectangles at the same β). | none | S11 → MS2 (one identified phase) | OPEN. Row 2281 Theorem 7.1 with the correction of row 2297; accepted by row 2337 Q1. ARGUED harder in practice in the scale guide's finite range: there its period lies deep in the deconfined regime (2302); a blanket deconfined-regime claim for every admissible r exceeds the scale guide. It admits an all-magnetic branch (1161 (13)). |
| S1d | **Theorem T premises (sufficient for an SA seed).** Fix the account's g, odd L ≥ 25, B_sharp, the tori and a working tolerance φ_* with 0 < φ_* < (L/2) log(13/10). (A0) a flow bound: every admitted β lies between g^{-2} + B_sharp and g^{-2} + (K+1)κ; (A1) ∃ C_U > 0, 0 < q < 1, ∀ admissible ℓ = 2L^m, ∀ K₀: (UNIV-K) on T_ℓ and T_{Lℓ}, with the same predecessor and extensive counterterm on both tori, with ε_K ≤ C_U ℓ⁴ q^K; (A2), triggered at its own (β_w, n_w, q₀): ∃ β_w ≤ g^{-2} + B_sharp, n_w ≥ 3, 0 < q₀ < 1, C₁ > 0, c ≥ 0: if 5041 S(n_w; (2n_w)³; β_w) ≤ q₀ then ∀ β ≥ β_w ∃ N(β) ≥ 3 with N(β) ≤ C₁ e^{c(β−β_w)} and 5041 S(N(β); (2N(β))³; β) ≤ q₀; (A3) c < (log L)/κ + log(1/q)/(4κ) (strict). Then (KER)(β_w; n_w, (2n_w)³; log(1 + q₀/5041)) ⇒ (SEED-FP) on one side for all late first-passage data. One-base alternative (row 1596): for one admissible side ℓ, with Φ_ℓ(K, β) = L⁴ log Z_{K,β}(T_ℓ) − log Z_{K,β}(T_{Lℓ}) for the bare zero-source Wilson masses, M_K = sup_{β ∈ W_K} Φ_ℓ(K, β), a nonempty base with finite M₀ = M_{K₀} and m = sup_{K ≥ K₀} M_K − M₀: M₀ + m ≤ φ_* and Φ_ℓ(K, β) ≤ M₀ + m for all K ≥ K₀, β ∈ W_K give the first-passage conclusion. | A0 on file | (SEED-FP) → the tr F² consumer of rows 700, 703, 916 (MS1 scope; that implication retains the account hypotheses); no kernel link to S1b on file; not a proved identification with S1b's reference-response trajectory | Implication CHECKED (1332, Claude Fable 5.2; 1335, gpt-6.2-astra, HOLDS AFTER CORRECTION; `library/gap-shrink-box-fable.md` §4.4): sufficiency only, no converse established. One-base alternative: the sufficient implication CHECKED (1596); OPEN on the Wilson data. A1 OPEN; its dedicated slot STOPPED by decision D1 (1586, 1596). A2 OPEN. KER: no method within budget (1332 §3.5). Theorem T gives a sufficient condition for (SEED-FP) on one fixed physical side for all late admitted first-passage data. No converse has been established on the Wilson family. Application to the scalar continuum theory retains the account hypotheses. Identification with S1b’s reference-response trajectory remains open. |
| S1e | **Campaign nodes (sufficient for S1b).** On the common construction data (L, M, g₀), with L > 1 and n ∈ ℕ, n ≥ 1: `AFLimit L M g₀ ∧ Anchor L M g₀ n S ∧ Cross L n S S₁ (W) ∧ Cross L n S₁ (1/100) (B) → ∃ J, SeedSA L M g₀ (n * L^J)`, where `Cross L n S s :⇔ ∃ Δ b₀, 0 ≤ Δ ∧ ∀ᶠ K, ∀ b b', b₀ ≤ b → b + Δ ≤ b' → Phi2 b' (n * L^K) ≤ S → Phi2 b (n * L^K) ≤ s` and `Anchor L M g₀ n S :⇔ ∀ᶠ K, Phi2 (betaAt L M K g₀) (n * L^K) ≤ S`. The anchor and both crossovers hold eventually on their stated lattices; the fixed-J increase in β holds frequently, which gives infinitely many seed cutoffs. For ordered levels 1/100 ≤ S₁ ≤ S, W ∧ B ⇔ the single crossover X_n(S, 1/100) := Cross L n S (1/100). | S13, S14 | S1b | Reduction KERNEL (`Campaign.seed_of_nodes`, 2350), rebuilt by 2352. W and B are hypotheses, not kernel conclusions. W OPEN. B OPEN; it is the crossover. 2352: "Neither open crossover has a certified new SU(2) mechanism"; Stage 2 NOT CERTIFIED. |
| S1f | **Direct full-phase bound, or any other sufficient estimate.** Fix one identified nontrivial full-field phase with H ≥ 0 and HΩ = 0. Require ∃ τ > 0, ∃ q ∈ (0, 1), ∀ v in a norm-dense linear subspace of Ω⊥: ⟨v, exp(−τH) v⟩ ≤ q‖v‖². The bound extends to Ω⊥ by continuity; spectral calculus gives H ≥ −log(q)/τ on Ω⊥, and conversely a gap Δ gives the bound with q = exp(−τΔ). The vacuum is excluded (v = Ω fails), q = 1 gives no gap, and a nonzero excitation is also needed for finite mass. Any other sufficient estimate counts with its consumer proved and its family, phase, field domain and multiplicities stated. | — | its consumer (direct route: the spectral conversion on that phase) | OPEN. The spectral conversion is a written argument; proving the bound for Yang-Mills is OPEN. |
| **S2** | **The crux for every other G.** For each compact simple G ≠ SU(2), the analogue of S1a on the October G-family, at the threshold and constants that S5 gives. This includes G2, F4, E8 (trivial centre) and SU(N ≥ 5). | S5 | MS3 | OPEN: the proposed direct all-G pressure entrances; no calibrated entrance shown here for the other groups. There is an all-G finite propagation argument (S5 (i)) and there are conditional quotient results (S8). The other-group entrance is one sufficient strategy. A centre-based argument cannot be universal (2048 §1, T-c). SU(N ≥ 5) Wilson theory has first-order bulk transitions at fixed bare couplings (2283 §3, ARGUED); that discussion does not refute a positive-scale estimate on the selected weak family. |
| **S3** | **Bridge from SA to the full theory** (needed only if S1 is proved on SA alone). OPEN alternatives: (a) transport S1b to S1a (for some r′) on a specified October witness and refinement, then use S10; this needs neither identity of the continuum theories nor S9; or (b) on common SA witnesses, construct the full field algebra (compatible mixed-field limits on one extraction, reconstruction on the full polynomial domain) and extend the spectral estimate to a total set for it. | S1b; (a) then S10; (b) with S9 | MS2 | OPEN. No declaration links the two families (2260); their couplings agree only to o(log 1/a) (2313). Equal leading slopes fix neither an offset nor the good sets, limiting state or operator domains. The existing S9 theorem ends at the scalar sector. The SA lattice input is operator-level and only the consumer's test class is scalar (2208, C-team; ARGUED). |
| **S4** | **Short-distance agreement** of the theory, in the same identified phase ξ as the gap (the actual MS3 phase), with asymptotic freedom and perturbative renormalization theory, with a stress tensor and an OPE with the predicted singularities, for every G (contract (S)). On the neutral route the missing clauses are proved at its atom. | the October release | Done | CITED, partial for every G (assessment 1 §7, via 2208 B1): a Ward-normalized stress tensor; the selected centred-trace leading coefficient matches perturbation theory; a one-loop effective-coupling limit; an OPE with a degree-truncation power remainder uniform in the viewer (arbitrarily high degree of the OPE cutoff gives no loop-order matching); "Perturbative agreement to all orders remains unproved". The first open comparison is the predicted short-distance behaviour of the general fields and coefficients in the chosen gapped phase. Row 2280 transfers a particular trace coefficient to the neutral atom, not the full perturbative identification. The 4 November submission establishes comparison at every finite order to a specified reference; the identification of that reference with conventional Yang-Mills perturbation theory remains under external review (2208 B2); it does not upgrade October. OPEN for the lane. How much agreement the contract needs was a question for brief 1; row 2359 §1: Jaffe-Witten does not state the perturbative order. |
| **S5** | **Seed ⇒ gap for every G.** (i) ∃ ε_G, C_G such that ∀ β > 0, ∀ D ∈ ℕ with D ≥ 3: Φ₂^G(D; β) ≤ ε_G ⇒ Φ₂^G(2D; β) ≤ C_G Φ₂^G(D; β)², with Φ₂^G built from the release's Wilson weight for G (for G ⊂ U(m), one factor exp(−β(1 − Re tr U_p/m)) per plaquette); (ii) the consumer of row 2245 on the October G-family. | S6 (P2 for G) | S2 → MS3 | (i) PROVED-unchecked: row 2080 wrote the all-compact-simple-G positive transfer and propagation, with the same constants ε_G = 1/100 and C_G = 70 for every G (normalized Haar, β ≥ 0, integer D ≥ 3); the general-G application is marked NOT CHECKED in row 2206. (ii) OPEN (brief `all-groups-consumer`): the transport to the concrete October all-G actor; positivity and group-independent finite algebra do not prove the continuum transport or the entrance. ARGUED: the kernel contraction is proved on abstract transfer-spectrum data, and only the Wilson-to-spectral bridge names SU(2) (2344 §7; 2348 table). Not checked for any other G. |
| **S6** | **Existence for every G, verified by the lane.** The October release at 3456e5e makes two statements, for every closed matrix group with simple nonabelian Lie algebra. (1) Public `JointExistence` gives the selected reconstruction, the OPE, Wilson convergence to the mixed table and the trace test. (2) The same underlying `constructed` witness supplies contact devices and all-character Wightman theories (W0-W3; vacuum unique per component); the assessment identifies the degree spaces (field labels for all gauge-invariant local polynomials in F and its covariant derivatives) using that stronger witness. Also: the declarations that S10 cites (P2) exist for that G. | — | MS2, MS3 | CITED by the lane: 692 (reading), 2062 (reading by gpt-6-luna; the working group reports REPLAY_PASS on 100,168 declarations, external), 2208 Part B. Diagonal-flat mixed OS growth for each fixed finite bounded-degree multiplet, including the stress tensor: CHECKED on paper (2304 C5; constants may depend on the multiplet). Unrestricted overlapping-smear contact version (optional): OPEN (2316). Lane replay OPEN (not done: 2062 lead note; brief `october-kernel-seed`, step 1); replaying the public existential endpoint alone would not certify all declarations used by S10. Open scope question: are items (a)-(d) of 2274 §7 needed by the contract, given the per-phase Wightman theory? (brief 1). Row 2359 §2: none is an additional Jaffe-Witten requirement on this Wightman route. |
| **S7** | **S1a in Lean, and S1a ⇒ the selected spectral conclusion (S10) proved in the kernel,** with P2/P3 supplied or exposed as premises (the October analogue of 2344/2348). | S6 replay | certifies the conditional consumer S10; a proof of S1a still requires the entrance inequality. A chosen kernel implementation for the proof standard of MS2; the owner also accepts complete checked hand arguments (GOAL.md, "Computation only as a formal proof") | OPEN; formalization not started (2344 task 4 not attempted: no built October release on the Mini, 2344 §7). |
| **S8** | **Global forms.** Given a gapped cover theory YM(G̃) with the required local curvature fields in covariant multiplets closed under adjoints, take their vacuum-cyclic closure: the spectral bound restricts to it, and a retained nonzero excitation keeps the mass finite (YM(G̃/Z₀) on those local fields). The flat central-plaquette change of variables identifies normalized local moments in the trivial bundle sector; it gives no identity for unrestricted quotient Wilson pressures. Direct application of October to a quotient and descent from a cover are alternative routes. | — | MS3 (an alternative for quotient groups, not an additional step on the direct all-G route) | CHECKED with correction by Codex (row 2059, item 3) on the combined draft (2048, node Q, drafts A and C), using Carbon's continuum argument and Astra's regulator argument; no second independent check of Astra's own regulator derivation. The October GaugeGroup admits closed non-simply-connected subgroups directly (2062). Low risk; no brief now. |
| S9 | **SA consumer.** `FixedObservableLimit (fun L M g₀ => ∀ r ≥ 1, SeedSA L M g₀ r → ∃ K v ν S X₂ X₄, (∀ j, K j ∈ entranceSet L M g₀ r) ∧ FixedObservableWitnesses L M g₀ K v ν S X₂ X₄ ∧ HasMassGap (centredOf S) (gapRate (2^15 * r)) ∧ HasUniqueVacuum (centredOf S))`, with gapRate ℓ = (2/ℓ) log(2^18/5041). | S1b, S12, S15 | MS1 | KERNEL (Lean 4.33.1; [propext, Classical.choice, Quot.sound]; 2344, Claude Fable 5.2); checked FAITHFUL with a replay of all 29 theorems (2348, gpt-6.2-astra). Scope: the selected volume-first scalar hierarchy (2334). The prose inclusion A_r ⊆ passingCutoffs holds only after a finite prefix (2348). |
| S10 | **October consumer, SU(2).** S1a ∧ P2 (the cited October declarations are correct) ∧ P3 (positive rectangular transfer and the dyadic contraction for the PublicWilson action at β_{N,P} > 0) ⇒ the mixed table clusters at rate m on all separated registered-field words; all phases agree on separated words; the selected (indeed every phase's) F.action time generator has a simple vacuum and spectrum in {0} ∪ [m, ∞), m = log(10/7)/(2r), with a nonempty excited part. | S1a, S6, S12 | MS2 | CHECKED by hand: 2245 (gpt-6.2-astra); checks 2260 and 2274 (both Claude Opus 5.5; 2274 not independent of 2260). Lean: constants only (R2245, R2260, R2274). Scope: 2274 §7 (a)-(f). |
| S11 | **Neutral consumer.** N(r) at the jointly good October couplings, with the named twisted-transfer, finite propagation and October phase inputs ⇒ N1-N3 on every qualifying target torus P ≥ r at one common m = 2 log 52 / r ⇒ one clustering, full-O(4)-covariant Wightman phase of weight ≥ 1/8, with a simple vacuum, a nonzero excitation and gap ≥ 2 log 52 / r. Reverse input comparison: with a·D = r/2^15 the exact dyadic proof gives the full entrance at side r/2^15 ⇒ N(r); with only a·D ≤ r₀ in S1a, choose an integer R ≥ r₀ and use the nondyadic estimate to obtain N(2^15 R) on the fine tail. | S1c | MS2 (one identified phase, on its own fields) | CHECKED WITH CORRECTION: 2281 (Claude Opus 5.5), 2297 (gpt-6.2-astra); N1-N3 from 2279, 2280, 2289. Identification with the selected phase OPEN; it is not needed for MS2. |
| S12 | **Propagation, SU(2).** β > 0, D ∈ ℕ, D ≥ 3 (any parity), full untwisted Z: Φ₂(D) ≤ 1/100 ⇒ 0 ≤ Φ₂(2D) ≤ 70 Φ₂(D)². | — | S9, S10, S11 | KERNEL (`TorusData.phi_double`, `FourAxis.contract`; 2344), checked 2348. Hand proof: 2080 (1), checked with scope corrections by 2206 (β ≥ 0). |
| S13 | **F.** For each admissible L there exist common (M, δ) such that for every g₀ ∈ (0, δ): betaAt L M k g₀ / (k log L) → 11/(3π²) along the whole sequence k. An arbitrary M that satisfies a separate existential statement is not licensed. | SA release | S1e | KERNEL (2350), rebuilt by 2352 (the architecture extracts a convergent subsequence inside every infinite set). The release's original six-witness conclusion itself gives the limit along K(j). |
| S14 | **A.** On a common construction choose g₀, then an admissible sufficiently large n (a multiple of 8L suffices), before k: there is a finite S = S₀n⁴, independent of k, with Anchor L M g₀ n S, i.e. Φ₂(betaAt L M k g₀, n L^k) ≤ S eventually in k. No estimate puts S at 1/100 or at a freely prescribed intermediate level. | SA release | S1e | CHECKED by hand (2299, 2306; Fable, checked by Astra). The same-witness (M, δ) alignment on the campaign's witnesses: PROVED on paper (2352); its Lean packaging is open (2350). |
| S15 | **SA existence (E1).** SU(2), smeared tr F² hierarchy: the scalar limit satisfies growth E0', Euclidean invariance, reflection positivity, symmetry and reflection reality; its canonical components satisfy OS, including clustering, for every ξ; the nonzero smooth connected fourth-cumulant (non-Gaussian) witness holds only almost surely in ξ; the asymptotic-freedom coupling law holds along the extracted cutoffs. | — | MS1 | KERNEL replay (1455, Lean 4.33.1, for the two named headline declarations); readings 1449, 1450, 1453. Component vacuum uniqueness is available; uniqueness of the mixture vacuum, uniqueness of the limit and a positive mass gap do not follow. No gap in the release. |
| S16 | **Proposition P.** For the fixed SA family: either SeedSA L M g₀ r for some r ≥ 1, and then there is one infinite set A′ of passing indices, after deleting a finite prefix, such that for every k ∈ A′ and every j ≥ 0, Φ₂ ≤ (7/10)^(2^j)/70 at 2^j·r (no cofinite success is claimed); or for each positive integer r there is K(r) beyond which every index fails at r (Φ₂ > 1/100). | S12 | bookkeeping | CHECKED by Codex on Fable's hand proof, as a written argument (2354; 2357 S1). P has no kernel replay of its own. |

## 2. How the lines combine

- MS1 = S1b ∧ S9 (S1e ⇒ S1b in the kernel, for L > 1 and n ≥ 1; S1d gives the older seed (SEED-FP),
  whose consumer has the same scalar scope).
- MS2 (one identified full-field SU(2) phase) = S1a ∧ S10 ∧ S6 ∧ (S7 or a complete checked hand proof); or S1b ∧ S3 (a), then the S1a line; or S1b ∧ S9 ∧ S3 (b); or S1c ∧ S11 (the neutral atom
  on its own fields; no identification with the selected phase needed).
- MS3 = for every G, MS2 for G by S2 ∧ S5 ∧ S6; for a quotient group, S8 (descent from a cover) is an
  alternative route.
- Done = for every G, one construction, one admissible limit and one identified full-field phase ξ with
  (E), (F), (S) and (G) at ξ: MS3 ∧ S4 at the same ξ, for every G.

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
3. **Seven open lines are added (S2-S8).** They are absent from today's skeleton. The operative rule is to verify the inputs and prove the implication on the route used. S7 is the kernel implementation of the October implication. A proof of S1a remains necessary on that route. S3 is conditional on the SA route and S8 is an alternative for quotients.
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
| 2337 Q5 (G1', G2, G3; checks and new-model crux runs exempt; one current-model proof brief per wave when the other synthesizer proposes none) | **Keep** | Keep as written: G1', G2, G3, the cap of one current-model proof brief when the synthesizers disagree, and the exemptions for checks and new-model crux runs. No "obligation briefs" class is added. Under Q5 as it stands, briefs 3 and 4 of this phase already pass G1' in its interface form. |
| 2340 Q1 (pause committee phases until a trigger; keep Q5; hold `S-opus/brief-crux.txt`) | **Keep** | Crux phases stay paused until one of the three triggers. No trigger (4) is added. Hold `V-opus/brief-crux.txt` in place of `S-opus/brief-crux.txt` once brief 1 returns with no UNFAITHFUL verdict on section 0 or S1. |
| 2340 Q2 (a Grok 4.7 committee exercise) | **Drop** | Spent: it ran on 2026-12-07 and both screens failed (committee.log, lines 142-153). |
| 2340 Q3 (the yardstick records only the checked 2194/2197 class, with tolerances and the no-handover caveat) | **Keep** | No new evidence. |
| 2345 (two-stage kernel-first campaign for newly eligible top models) | **Keep** | Its campaign target may be any S1 form, not only SeedSA. |

One owner text change follows from section 0: the lane's GOAL.md "Target contract" (T0) should
state this contract, once the skeleton check returns with no UNFAITHFUL verdict on section 0 or S1 and
its FAITHFUL WITH CORRECTION and UNFAITHFUL fixes are applied first. That is the owner's decision (row
2340 trigger (3)); the lead records it. Row 2359 returned UNFAITHFUL verdicts on section 0 and S1; this
revision applies its corrections and has not itself been checked.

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

## Repair record (row 2361): one row per check item

Check lines are lines of `library/cmtev-skeleton-check.md`. "Primary" names a source this repair read itself; "—" means the checker's corrected statement was used as given.

| Check line | Item | Verdict | Change made (old → new, short) | Primary checked |
|---|---|---|---|---|
| 11 | Contract overall | UNFAITHFUL (Done, line 55) | See line 28 row. | — |
| 13 | §0.1 | FAITHFUL WITH CORRECTION | Clause fixes below; proof standard → "owner requirements additional to Jaffe-Witten"; source line "one model, unchecked; brief 1 checks the reading" → "checked by row 2359, FAITHFUL WITH CORRECTION, corrections applied". | — |
| 17 | Groups and existence | FAITHFUL | None. | — |
| 18 | Axioms (E) | FAITHFUL WITH CORRECTION | Abridged list → Wightman axioms in full strength (spectrum condition, unique invariant vacuum, tempered fields on a common dense cyclic domain, covariance, positivity, locality) or a Euclidean construction recovering them; the OS list → "one sufficient reconstruction route". | — |
| 19 | Local fields (F) | FAITHFUL WITH CORRECTION | "graded by dimension" correspondence → spaces of dimension ≤ d correspond for each d (filtered; renormalization and mixing allowed; no basis-by-basis bijection). | — |
| 20 | Short distance (S) | FAITHFUL | None. | — |
| 21 | Gap and Hilbert space | FAITHFUL | None. | — |
| 22 | Finite mass (G) | FAITHFUL WITH CORRECTION | "m < ∞ (spectrum above vacuum not empty)" → m := sup of admissible Δ, m < ∞; positive-energy spectrum; no isolated particle or threshold eigenvalue required. | — |
| 23 | Compactness (L) | FAITHFUL | None. | — |
| 24 | Uniqueness (L) | FAITHFUL | None. | — |
| 28 | §0.2 / Done | UNFAITHFUL | "Done = MS3 + S4 for every G + proof standard" → ∀G ∃ one construction, one admissible limit, one identified full-field phase ξ with (E), (F), (S), (G) at ξ; S4 at the same ξ; neutral route proves (S) at its atom. MS2 → one identified phase, neutral atom without ξ = sel (amendment 1). MS3 → same existential per G; S8 → alternative for quotients, not an extra step (also in §2). | — |
| 30 | §0.3 lines 59-60 | UNFAITHFUL | "not proved, or not checked strictly weaker" → "neither proved nor checked strictly weaker". Other exclusions kept. | FINISH.md line 70, rule 13 (d): "progress only if its new input is proved, or a check shows it strictly weaker" (confirms). |
| 36-43 | §2 October scope table | findings, no verdict | Only the 2274 §7 (a)-(d) finding is used: appended to S6's scope question as row 2359's answer. | — |
| 45 | S4 | FAITHFUL WITH CORRECTION | "of the selected theory" → "in the same identified phase ξ as the gap (actual MS3 phase)"; state reworded to the check's list (leading coefficient, one-loop limit, degree-truncated OPE gives no loop-order matching); November → "comparison at every finite order to a specified reference, identification under review; does not upgrade October"; row 2280 note; brief-1 question answered from check §1. | — |
| 47 | S6 | FAITHFUL WITH CORRECTION | One statement → two (public `JointExistence`; same `constructed` witness for contact devices, all-character Wightman theories, degree spaces); labels CITED / diagonal-flat growth CHECKED on paper / overlapping-smear contact OPEN (amendment 3) / lane replay OPEN; public-endpoint replay insufficient for S10. | — |
| 49 | S8 | UNFAITHFUL | "YM(G̃/Z₀) from YM(G̃) on the same local fields; PROVED-unchecked" → restricted descent via vacuum-cyclic closure of covariant adjoint-closed multiplets; no identity for unrestricted quotient Wilson pressures; CHECKED with correction by Codex (row 2059); alternative route; Feeds → "alternative for quotients". | FINISH row 2059 ("item 3 HOLDS WITH CORRECTION (covariant local vacuum fields)"); `library/gap-skeleton-combined-check-astra62.md` item 3 (confirms). |
| 51 | S10 | FAITHFUL | None. | — |
| 59 | S1 | FAITHFUL WITH CORRECTION | Added per-disjunct conclusions, "OR alone supplies neither both milestones nor a full-field gap", "direct continuum S1f needs no lattice side"; "no untried mechanism" → "no certified untried mechanism in the search performed (not exhaustive)". | — |
| 60 | S1a | FAITHFUL as amended | Amendment 2 folded: added β_{N,P} > 0 and D ≤ min(r·d_N, X_{N,P}), X_{N,P} = P/a_N. | `committee/codex-V/skeleton.md` L15 (source of the amendment). |
| 61 | S1b | FAITHFUL WITH CORRECTION (state commentary) | "The only form with a kernel consumer" → "the only primitive entrance with a kernel consumer; S1e has a composed kernel consumer"; "reference side ≥ 8" → "2L^M ≥ 8"; order "before k"; "infinitely many k, not every late k". (The set-builder bar is escaped for the table.) | — |
| 62 | S1c | FAITHFUL WITH CORRECTION | Added S1a's quantifier order with one admissible r, n = r/a_N integer, 4 ∣ n, n ≥ 2^70; λ₀ = top eigenvalue on that very box, multiplicities, same β; "deep in the deconfined regime" → limited to the scale guide's finite range. | — |
| 63 | S1d | FAITHFUL WITH CORRECTION | φ_* < … → 0 < φ_* < …; A0 → the β window; A1 → same predecessor and counterterm on both tori; A2 triggered at its own (β_w, n_w, q₀); A3 strict; "SEED-FP on all late first-passage data" → "on one side"; Feeds: account hypotheses retained, not an identification with S1b's trajectory; state: sufficiency only, no converse. Amendment 2: one-base alternative added (CHECKED 1596; OPEN on Wilson data). | `library/gap-univk-skeleton-check-astra62.md` lines 19-28 (definitions of Φ_ℓ, M_K, M₀, m); `codex-V/skeleton.md` L60. |
| 64 | S1e | UNFAITHFUL | Added "on common construction data, L > 1, n ≥ 1"; eventually / frequently; "W and B are hypotheses, not kernel conclusions"; amendment 2: W ∧ B ⇔ X_n(S, 1/100) for 1/100 ≤ S₁ ≤ S. | `ym4d-cmteu-campaign/GapChain/CampaignNodes.lean` `seed_of_nodes`: hypothesis `1 < L`, no `n ≥ 1` (confirms the gap). |
| 65 | S1f | UNFAITHFUL | "Any other sufficient estimate …" → one identified nontrivial full-field phase, H ≥ 0, HΩ = 0; ∃τ > 0, q ∈ (0,1), ∀v in a dense subspace of Ω⊥: ⟨v, e^{−τH}v⟩ ≤ q‖v‖²; conversion and converse; vacuum excluded, q = 1 excluded, nonzero excitation; "other estimates" clause kept. State: conversion written, Yang-Mills bound OPEN. | `codex-V/skeleton.md` L16, L25 (source of amendment 2). |
| 66 | S2 | FAITHFUL WITH CORRECTION | "nothing on file beyond SU(2)" → "no calibrated entrance shown here for the other groups"; all-G propagation and conditional quotient results named; entrance is one sufficient strategy; 2283 does not refute a positive-scale estimate. | — |
| 67 | S3 | FAITHFUL WITH CORRECTION | (a) "S1b ⇒ S1a" → transport on a specified October witness, then S10, needing neither identity of theories nor S9; (b) → full field algebra on common SA witnesses, total set, plus line-80 requirements; offset/good-set remark. Consequence: MS2 route "S1b + S9 + S3" → "S1b + S3 (a) + S10, or S1b + S9 + S3 (b)" (§0.2, §2). | — |
| 68 | S5 | FAITHFUL as amended | Amendment 3 folded: (i) PROVED-unchecked (row 2080; constants 1/100, 70 for every G; NOT CHECKED in 2206); (ii) OPEN with the check's reason. Statement text unchanged. | — |
| 69 | S7 | FAITHFUL WITH CORRECTION | "S1a in Lean, with S10 proved in the kernel" → S1a as a proposition and S1a ⇒ selected spectral conclusion, P2/P3 supplied or exposed; Feeds: certifies conditional consumer, S1a still needs the entrance; chosen implementation, hand arguments accepted; "NOT STARTED" → "OPEN; formalization not started". MS2 and §2: "S7 (or a complete checked hand argument)". | GOAL.md lines 10-19 ("written mathematical argument that a person can check … or a computation that is itself a formal proof"; confirms). |
| 70 | S9 | FAITHFUL | None. | — |
| 71 | S11 | FAITHFUL WITH CORRECTION | Added the named inputs, common m, nonzero excitation; reverse comparison split (dyadic at a·D = r/2^15; nondyadic N(2^15 R), R ≥ r₀); "Identification … OPEN" → "… OPEN; not needed for MS2"; Feeds → MS2 (one identified phase). | FINISH rows 2280, 2281, 2297: the check's "rows 2280 and 2297" are the Astra checks of 2279 and 2281; the skeleton's row list already matches, so unchanged. |
| 72 | S12 | FAITHFUL | None. | — |
| 73 | S13 | FAITHFUL WITH CORRECTION | "For every (L, M, g₀) of the limit" → ∀ admissible L ∃ common (M, δ) ∀ g₀ ∈ (0, δ), whole sequence; arbitrary M not licensed; subsequence extraction; K(j) note. | — |
| 74 | S14 | FAITHFUL WITH CORRECTION | "Anchor at the stated S" → order g₀, n (multiple of 8L), before k; S = S₀n⁴ eventually; not 1/100 or a free level; "(M, δ) bookkeeping open" → alignment PROVED on paper (2352), Lean packaging open (amendment 3). | — |
| 75 | S15 | UNFAITHFUL | "OS for each component, non-Gaussian components, AF coupling limit; no gap and no uniqueness" → OS incl. clustering for every ξ; non-Gaussian witness only almost surely in ξ; AF along extracted cutoffs; component vacuum uniqueness available, mixture/limit uniqueness and gap do not follow; KERNEL for the two named headline declarations. | — |
| 76 | S16 | FAITHFUL WITH CORRECTION | "the same late cutoffs pass" → one infinite set A′ after a finite prefix, every k ∈ A′ and j ≥ 0; no cofinite success; negative branch K(r) for each r; "CHECKED by Codex on Fable's hand proof". | — |
| 80 | §4 Missing statement | CHECKED (completeness) | Common-witness requirement added to S4, MS3 and Done; S3 (b) extras added; nonzero excitation kept on the direct route (S1f). | — |
| 82-86 | §4 Equivalent statements | CHECKED, no correction verdict | Only the ordered-level identity (amendment 2) used, in S1e. No other change. | — |
| 88 (1) | Amendment 1 | FAITHFUL, same-phase repair at Done | Folded into MS2, §2; repair at Done applied. | `codex-V/skeleton.md` L3, L11, L21. |
| 88 (2) | Amendment 2 | FAITHFUL WITH CORRECTION | Folded into S1a, S1d, S1e; S1f with the check's constants and Ω⊥ domain. | as above. |
| 88 (3) | Amendment 3 | FAITHFUL at the indicated scopes | Folded into S5, S6, S14. | — |
| 88 (4) | Amendment 4 | FAITHFUL | §4: Q5 "Keep, plus one class" → "Keep" (no obligation briefs); 2340 Q1 "Change, narrowly" → "Keep" (three triggers, no trigger (4); V-opus brief-crux hold kept with its condition). Q2 drop kept. | `codex-V/skeleton.md` L68 (retains the triggers and replaces the held crux text with the Phase V brief). |
| 88 (5) | Amendment 5 | FAITHFUL as conditional instruction | Header and §4 end: GOAL.md change only after a clean check with fixes applied; row 2359's verdict recorded; condition unmet. | — |
| 92 | §5 Hardness order | ARGUED, no correction verdict | None ("hardest open first" and §3 item 5 kept; item 5 already labels the order ARGUED). | — |

OPEN: (1) §5 hardness remark (check line 92) not applied: no UNFAITHFUL or FAITHFUL WITH CORRECTION verdict, and it gives no replacement order. (2) S7 correction makes S7 optional for the proof standard; MS2 and §2 now say "S7 (or a complete checked hand argument)", but §3 item 3 ("S6 and S7 are needed by the proof standard") is the base author's rationale and was left verbatim. Whether to edit it is the lead's call. (3) Amendment 4 names what to keep, but it does not say that unnamed text is dropped. I kept §3 items 1-5 and the 2337 Q1 and Q4 rows ("Keep, extended") as printed. codex-V L68 does not extend Q4. (4) S4 and S6 had questions for brief 1. I kept them and added row 2359's answers next to them: check §1 says Jaffe-Witten states no perturbative order; check §2 says none of 2274 §7 (a)-(d) is an additional requirement. Those §1/§2 findings carry no line verdict, so the lead may prefer to drop the added answers. (5) The check's remark on §0.3 (rule 12 (a, b) lets reductions run ahead) is context, not a correction text, and was not added. (6) GOAL.md stays T0. Row 2358's condition needs a clean re-check of this revision, which this row did not run.

---

Lead note (FINISH row 2363, 2026-12-09): row 2362 (`library/cmtev-skeleton-recheck.md`, gpt-6.2-astra xhigh) found section 0 FAITHFUL WITH CORRECTION (wording only) and S1 UNFAITHFUL at S1d's final sentence only. The lead replaced, verbatim from row 2362's corrected texts and nothing else: S1d's final sentence; the MS2 proof-standard sentence; the §2 MS2 alternative "(S7 or a complete checked hand proof)"; and §3 item 3's necessity sentences (row 2362's OPEN-item 2 wording). With these, row 2358's condition (no UNFAITHFUL verdict on section 0 or S1, corrections applied) is met; section 0 is the target contract in GOAL.md.
