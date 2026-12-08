# Row 2350: kernel-first campaign on the SU(2) seed. STAGE 1 (design) only

Author: Claude Fable 5.2 (fresh agent on the laptop; Lean 4.33.1 on the Mac mini). Date 2026-12-08.
Scope, from the logistics footer: stage 1 (a)-(e) only. Hard stop at the line "CHECKPOINT 1:". No stage 2 work.
Not checked by another model.

Labels. PROVED (kernel) = the Lean 4.33.1 kernel accepted the proof; the axiom list is in section 7.
PROVED (hand) = complete written argument in this file. CHECKED (by whom). ARGUED. GUESSED.
CITED (file, row). "Row N" = FINISH.md row N of the lane.

## 0. Result of stage 1 in five sentences

1. I chose one architecture: descent in the bare coupling on a fixed lattice ("coupling descent").
   Its nodes are four named Lean statements: A (anchor), F (growth of the calibrated coupling),
   W (crossover, weak part), B (crossover, band).
2. PROVED (kernel): F, A, W and B together imply the row 2344 seed `SeedSA L M g₀ (n L^J)` for some J,
   and then the SU(2) mass gap and unique vacuum of the row 2344 consumer. PROVED (kernel): F holds on
   the Sussman-Alpoge family (from the record's compiled asymptotic-freedom limit).
3. The node that fails on weak 4D U(1) and on free Maxwell is F. It is proved. The open node that
   carries the rest of the SU(2) input is B. B fails on the coexistence twins, on a spectator family
   and (heuristic) on weak 5D SU(2). B holds (ARGUED) on weak 4D U(1).
4. B is not the seed and is not one of the five restatements listed in G2. But I say it plainly:
   B is the order-one step, the record's input kind (K-II), written in the coupling coordinate. The
   transport itself is on file for the purity seed as route (T-down) (rows 720 Part 3, 1610-1646,
   stopped at row 1641). I have no mechanism for B that the record has not tried.
5. So the gate of row 2345 is met in its letter for "comparator-breaking" and "not a listed
   restatement", and in my own judgement it is NOT met for "untried mechanism". Section 6 gives the
   exact list of what is new and what is not.

## 1. Sources read

Read in full: the brief; `library/cmteu-kernel-seed.md` (row 2344); `library/cmte-pressure-opus.md`
(row 2214); `GapChain/SeedStatement.lean`, `Wilson.lean` lines 1-300, `Offset.lean` lines 690-828,
`PurIo.lean` lines 160-180 and 340-420, `Stage0.lean` lines 120-200, `SeedConsumer.lean` lines 100-175;
`Formulation/FixedObservableContinuum.lean` lines 40-70 of the built release (definition of
`FixedObservableLimit`).
Read in part (the parts cited below): `library/cmteu-kernel-seed-check.md` (row 2348; head and RESULT);
`library/cmteh-opencrux-fable.md` lines 150-228 (row 2259); `library/gap-direction7-fable.md` lines
113-256 by grep (row 1610); `library/gap-phys-seed.md` lines 355-377 (row 720);
`library/cmtek-checkuvanchor-astra62.md` lines 36-60 and 160-177 (row 2306);
`library/gap-obstruction-inventory.md` lines 1-60.
RESULT lines only (FINISH.md or the library file): rows 2243, 2254, 2261, 2262, 2263, 2264, 2266, 2273,
2281, 2282, 2283, 2292, 2297, 2298, 2299, 2310, 2317, 2325, 2326, 2328, 2329, 2330, 2333, 2334, 2336,
2338, 2339, 2343, 2346, 2347, 1948, 1953, 1617, 1641, 710, 728.
Not read: committee reports and committee folders (as the brief says). Rows 778-799 and 1025-1029
(twist and vortex free energies) were not opened; I rely on no method they cover.
Lane searches before any claim of novelty: section 6.

## 2. Requirements table (stage 1a)

What any proof of the target must do. "Source" says where the requirement comes from.

| Id | Requirement | Source |
|---|---|---|
| R1 | Cutoff-uniform: one integer side r, fixed before the cutoffs; all constants independent of k; the conclusion at infinitely many k. | Target; row 2214 P3 ("the physical side must be frozen in advance"). |
| R2 | The side is past the crossover. A proof that would also give the seed at a weakly coupled side is wrong. On SA the unit-scale inverse coupling is at least 2^1600. | Rows 2299, 2306 (checked); 2336, 2338, 2339 (argued). |
| R3 | It fails on weak 4D compact U(1) and on free Maxwell (positive transfer, reflection positivity, strong-coupling gap, no gap at weak coupling). | Brief; rows 2259 T2, 2262 guide. |
| R4 | It reads the dimension: it fails on weak 5D SU(2) (heuristic). | Brief; row 2259 T3. |
| R5 | It excludes coexistence. It must read the exact Wilson weight, not only group, dimension, reflection positivity, positive characters, one well and the small-field quadratic form. | Twins, rows 1948, 1953; inventory G2 (row 1915, checked 1917). |
| R6 | It controls the whole trace with multiplicities. Charged, conditional, wall or local data do not see a decoupled neutral spectator. | Row 2214 section 4; brief (spectator adds log[(1+x)^2/(1+x^2)]). |
| R7 | It controls the absolute normalization: a factor c per connected torus adds 15 log c. | Brief; row 2326. |
| R8 | It does not ask for more than a gapped field gives: a massive free field at fixed m r must pass every node. | Rows 2326, 2328, 2329. |
| R9 | It does not pass through a fixed intermediate bare coupling, unless it uses a quantitative SU(2) fact there (SU(N >= 5) has bulk transitions). | Row 2283 section 3 (argued). |
| R10 | Its open node is not the seed and not one of: (3.7)/L_low, (BI)/(BI-chi), H4/cylinder tail, covariance at physical separation, twist free energy at the box. | G2. |
| R11 | No sharp constant: a step that trades scale for coupling must tolerate a loss in the asymptotic-freedom coefficient. | Row 2259 section 6 (argued): an upward coupling step needs kappa = 1/g1 with no slack. |
| R12 | Every node is a Lean statement over the project's definitions (`Wilson.partition`, `betaAt`), and the nodes imply `SeedSA` in the kernel. | Brief, stage 1c. |
| R13 | The structure alone cannot bound the number of scale steps: transfer positivity, cubic symmetry and the defect value do not bound the number of doublings to the entrance. The bound must come from the Wilson action. | Row 2214 section 4, last row (PROVED there by the spectator). |
| R14 | No finite list of cutoff checks suffices; an exact computation can only serve an inductive or uniform statement. | Inventory G8 (row 1672, narrowed by check 1675). |
| R15 | Every upper bound on an excited trace names its source: a convergent expansion (parameter, coupling, scale), a gluing or variational principle (seam cost), or neither. | Brief, deliverable. |

## 3. Mechanism classes considered and the requirement each fails (stage 1b)

These entries are negative results or stops on file. I re-derived none of them; each is CITED.
I derived M9 to M11 again by hand before I found them on file (section 6).

| Id | Mechanism class | Fails | Evidence |
|---|---|---|---|
| M1 | Structure only: positive transfer, reflection positivity, chessboard, cubic symmetry, the value of the defect. | R13, R5, R6 | Row 2214 section 4 (spectator keeps d_2 >= 0.64 for any prescribed number of doublings); twins rows 1948, 1953. |
| M2 | Strong-coupling expansions: bare Kotecky-Preiss to beta <= 0.816; effective-action KP. | R1, R2 | Brief ("no source hands over an action in that format"); row 2194 checked by 2197. |
| M3 | Weak-coupling renormalization group of the release. | R2 | Rows 2299, 2306: it gives the anchor Phi_2 <= S_0 n^4 and stops at the floor 2^1600. Rows 2343, 2346, 2347: extensive bounds only beyond it. |
| M4 | Twist and vortex free energies; decimation. | R10, R6 | Listed restatement; pays the electric half at most (rows 2214 section 3, 2336). Rows 778-799, 1025-1029 not opened. |
| M5 | Collar interpolation (BI) and complete cuts (C). | R10, R8 | Rows 2326, 2331; row 2328 K1 for (C) as stated, scope fixed by row 2329. |
| M6 | A shape property of the one-plaquette law (log-concavity). | R4, R9 | Row 2283: K3; 5D SU(2) has the same law; SU(4..6) show no violation. |
| M7 | Genericity: differentiable pressure at calibrated couplings. | R3, R4 | Row 2259: K1 as a sufficient mechanism (U(1) meets every hypothesis). |
| M8 | Scale ladder at fixed coupling: Phi_2 as a running coupling, anchor plus a k-uniform number of doublings (Sigma). | none in statement; no method for its step | Rows 2214 section 5 and 2262: the step (Sigma-2) "has no proof", "not progress under rule 13 (d)". |
| M9 | Coupling step upward: carry the smallness of Phi_2 from beta_k to beta_(k+1) and repay by one scale step. | R11 | Row 2259 section 6: needs the sharp constant. |
| M10 | Coupling descent: start hot at the late coupling on the same lattice and lower the coupling (T-down). | none in statement; no method for its band step | Row 720 Part 3 (Proposition MB: (BASE-Phi), (MONO-Delta), (Z-UNB) give the seed); row 1610 (Theorem TR-down; crux C4 = (VIR-down) on the band); rows 1617-1640; stop at row 1641 ("no lower bound on the visible slope"). |
| M11 | A sign alone: Phi_2 nondecreasing in beta (MONO-Delta; "interaction measure >= 0"). | R5 (not a class property), and it gives boundedness, not the seed | Row 720: false for the 2D Ising model in the ordered phase (guide run with a hand leading term); with (BASE-Phi) it gives a bounded defect at all sides, and (Z-UNB) stays open. |
| M12 | Crossing, flux order, monotone (FKG-type) orderings. | no such structure | Rows 2261, 2263, 2264 ((G-SU2) fails on 4^4), 2292. |
| M13 | Width projections (heat-kernel or Wilson width). | R2 | Row 2298 (K3), checked 2310. |
| M14 | The neutral target N(r) in place of the seed. | same crux | Rows 2281, 2297: N forces the periodic or the all-magnetic branch; T3 fails. |
| M15 | Finite exact computation at fixed cutoffs. | R14, R1 | Inventory G8. |

Reading of the table. Every class that passes R3 to R9 in its statement (M8, M10) has one open step
of the same kind: a step at order-one effective coupling, the record's (K-II) (row 1386 as quoted in
row 1617). The two classes differ only in the coordinate: scale at fixed coupling (M8), or coupling at
fixed lattice (M10). I found no third class.

## 4. The chosen architecture (stage 1c)

### 4.1 Why this one

I chose M10, in a form for the full pressure defect Phi_2, on one fixed symmetric lattice. Reasons:

- Three things changed since rows 1610-1641. (i) The hot end is paid: rows 2299 and 2306 (checked)
  give the anchor Phi_2(n L^K; beta_K) <= S at every late cutoff K. In row 1610 the hot end (HOT), C2,
  was "NOT BUILT". (ii) The consumer of the full pressure seed is a kernel theorem (rows 2344, 2348),
  so the descent can act on Phi_2 itself, on the same lattice, with no moving time and no
  characteristic. (iii) The growth of beta_K is a compiled theorem of the record (`PurIo.lean`).
- In this coordinate the node that separates weak 4D U(1) is the growth of the calibrated bare
  coupling. It is PROVED (kernel) for the family. In the scale ladder M8 the same separation sits
  inside the open step.
- No sharp constant is needed (R11). The descent needs the coupling to gain a fixed amount Delta
  over a fixed number J of cutoff steps. Any positive slope of beta_K in K gives that for some J.
  The side is r = n L^J.
- The open node never visits a fixed intermediate bare coupling (R9): it is asked only for b >= b_0,
  with b_0 as large as one likes.

### 4.2 The idea in prose

Fix n and the lattice D = n L^K. It is the torus of physical side n at cutoff K, and the torus of
physical side n L^J at cutoff k = K - J. Only the coupling differs: beta_K against beta_k.
At beta_K the defect is bounded (anchor). Lower the coupling on this one lattice from beta_K to
beta_k. If the defect cannot stay between 1/100 and S over a coupling interval longer than Delta
(crossover of bounded width), and beta_K - beta_k >= Delta (growth), then the defect at beta_k is at
most 1/100. That is the seed at r = n L^J.

### 4.3 The nodes as Lean statements

File `GapChain/CampaignNodes.lean`; abstract forms in `GapChain/CampaignAbstract.lean`.
`Phi2`, `SeedSA`, `entranceSet` are the row 2344 definitions (checked FAITHFUL, row 2348).
`betaAt` is `Stage0.lean` line 151. Unfolded statements (each is a kernel theorem `..._iff ... := Iff.rfl`):

```
-- Node A (anchor at level S on the sides n L^K)
Anchor L M g₀ n S  ↔  ∀ᶠ K in atTop, Phi2 (betaAt L M K g₀) (n * L ^ K) ≤ S

-- Node F (growth of the calibrated inverse bare coupling)
AFLimit L M g₀  ↔  Tendsto (fun k : ℕ => betaAt L M k g₀ / ((k : ℝ) * Real.log L)) atTop
                     (𝓝 (11 / (3 * Real.pi ^ 2)))

-- Nodes W and B (crossover of bounded width in the coupling, from level S to level s)
Cross L n S s  ↔  ∃ Δ b₀ : ℝ, 0 ≤ Δ ∧ ∀ᶠ K in atTop, ∀ b b' : ℝ, b₀ ≤ b → b + Δ ≤ b' →
                     Phi2 b' (n * L ^ K) ≤ S → Phi2 b (n * L ^ K) ≤ s
--   W := Cross L n S S₁          (weak part: from the anchor level S down to a level S₁)
--   B := Cross L n S₁ (1/100)    (band: from S₁ to the entrance level)
```

`Cross` speaks about the SU(2) Wilson partition function only. It does not mention the family, the
calibration or `betaAt`. S₁ is a free parameter: it splits the window into the part where the box
coupling is still small (W) and the part where it is of order one (B).

### 4.4 The kernel theorems

PROVED (kernel), `CampaignNodes.lean`:

```
theorem GapChain.Campaign.seed_of_nodes {L M n : ℕ} {g₀ S S₁ : ℝ} (hL : 1 < L)
    (hF : AFLimit L M g₀) (hA : Anchor L M g₀ n S) (hW : Cross L n S S₁)
    (hB : Cross L n S₁ (1 / 100)) : ∃ J : ℕ, SeedSA L M g₀ (n * L ^ J)
```

PROVED (kernel), `CampaignArch.lean` (statement as written in the source; the kernel print is in section 7):

```
theorem GapChain.Offset.su2_gap_of_campaign_nodes :
    FixedObservableLimit (fun L M g₀ =>
      Campaign.AFLimit L M g₀ ∧
      ∀ (n : ℕ) (S S₁ : ℝ), 1 ≤ n → Campaign.Anchor L M g₀ n S → Campaign.Cross L n S S₁ →
        Campaign.Cross L n S₁ (1 / 100) →
        ∃ J : ℕ, KernelSeed.SeedSA L M g₀ (n * L ^ J) ∧
          ∃ K v ν S' X₂ X₄, (∀ j, (K j : ℕ) ∈ KernelSeed.entranceSet L M g₀ (n * L ^ J)) ∧
            FixedObservableWitnesses L M g₀ K v ν S' X₂ X₄ ∧
            HasMassGap (centredOf S') (gapRate (2 ^ 15 * (n * L ^ J))) ∧
            HasUniqueVacuum (centredOf S'))
```

In words: for every (L, M, g₀) of the fixed-observable limit, node F holds; and nodes A, W, B at one n
give the seed at the side n L^J and the SU(2) witnesses with HasMassGap and HasUniqueVacuum.

How the proof goes (all in the kernel):
- `AFOn.frequently_gain`: if beta_k / (k l) -> c with c, l > 0, then for every Delta there is J with
  beta_k + Delta <= beta_(k+J) at infinitely many k. (If not, beta would grow at most Delta per J
  steps along an arithmetic progression; J is chosen with (c/2) J l >= Delta + 1.)
- `AFOn.eventually_ge`: beta_k passes every bound b_0.
- `CrossOn.trans`: W and B compose (Delta = Delta_1 + Delta_2, b_0 = max).
- `seedOn_of_nodes`: at a late k with beta_k + Delta <= beta_(k+J), apply the anchor and the crossover
  at the cutoff K = k + J, with b' = beta_K and b = beta_k. The lattice n L^(k+J) is (n L^J) L^k.
- `tendsto_of_subseq_in_every_infinite`: a real sequence converges if every infinite index set holds
  a subsequence that converges to the same limit. With
  `PurIo.su2_fixed_observable_cutoffs_at_fixed_offset` this gives node F on the whole sequence.
- The consumer: the proof text of `Offset.su2_fixed_observable_gap_of_infinite_passing` is repeated
  inside `su2_gap_of_campaign_nodes`, without change, because that theorem hides its (M, delta) behind
  an existential; the proof text of row 2344's `su2_fixed_observable_gap_of_seed` follows it.

### 4.5 Status of the nodes

| Node | Status | Evidence |
|---|---|---|
| F `AFLimit L M g₀` | PROVED (kernel) for every (L, M, g₀) of the fixed-observable limit | first conjunct of `su2_gap_of_campaign_nodes` |
| A `Anchor L M g₀ n S` | PROVED (hand), CHECKED (row 2306, Codex), not in the kernel. One bookkeeping item is open: see below. | Rows 2299, 2306: for odd L >= L_0, a common table, M, delta, K_0; for every g₀ in (0, delta) there are n_*, S_0 with 0 <= Phi_2(n L^K; betaAt) <= S_0 n^4 for K >= K_0, L \| n, n >= n_*. |
| W `Cross L n S S₁` | OPEN. Weak-coupling statement (the box coupling stays small). No proof on file. | The analogue for the purity route is C3 of row 1610 ("NOT BUILT"). |
| B `Cross L n S₁ (1/100)` | OPEN. Order-one statement. SU(2)-input node. | The analogue is C4 of row 1610 ("OPEN. This is the crux."). |
| nodes => `SeedSA` => gap | PROVED (kernel) | `seed_of_nodes`, `su2_gap_of_campaign_nodes` |

Bookkeeping item for node A (ARGUED, not proved). Row 2306 proves the anchor "on one common existential
choice of continuum data" together with the public `FixedObservableContinuum` conclusion. The kernel
theorem above takes its (M, delta) from `PurIo.su2_fixed_observable_cutoffs_at_fixed_offset`, which
calls the root lemma with its own bound H. The root lemma takes any H (row 2306, L5), so one pair for
both is expected (H = the larger of the two). This was not written out and not checked. If it failed,
A would have to be re-proved at the PurIo pair; nothing else in the architecture would change.

## 5. The SU(2)-input nodes and the comparators (stage 1d)

The SU(2)-input nodes are F and B. A is a weak-coupling theorem of the release. W is expected to be a
weak-coupling statement (it holds, ARGUED, for weak U(1) too).

### 5.1 Node F: false on weak 4D U(1) and on free Maxwell

In Lean (the comparator is an abstract coupling sequence), PROVED (kernel):

```
theorem GapChain.Campaign.not_AFOn_of_bounded {β : ℕ → ℝ} {ℓ c B : ℝ} (hℓ : 0 < ℓ) (hc : 0 < c)
    (hB : ∀ k, β k ≤ B) : ¬ AFOn β ℓ c
theorem GapChain.Campaign.not_growth_of_bounded {β : ℕ → ℝ} {L : ℕ} {B : ℝ} (hL : 1 < L)
    (hB : ∀ k, β k ≤ B) : ¬ AFOn β (Real.log L) (11 / (3 * Real.pi ^ 2))
```

Exact argument for free Maxwell (PROVED, hand; one line). The noncompact Gaussian model is exactly
scale invariant: a response defined at a fixed physical scale on the lattice of mesh L^-k depends on
beta alone, up to lattice corrections that vanish as k grows. So the calibrated couplings converge to
a finite beta_*; they are bounded; F is false. For weak compact U(1) the same holds given the massless
photon with a finite renormalized charge (CITED as in the brief: Guth; Froehlich-Spencer; not re-read
here, so ARGUED).
Why SU(2) passes: the marginal coupling runs. The compiled theorem of the record gives
betaAt / (K log L) -> 11/(3 pi^2) > 0.

### 5.2 Node B: false on the coexistence twins, on a per-torus factor, on a spectator family

In Lean (abstract defect Phi and coupling sequence), PROVED (kernel):

```
theorem GapChain.Campaign.not_crossOn_of_floor {Φ : ℝ → ℕ → ℝ} {β : ℕ → ℝ} {L n : ℕ} {ℓ c S : ℝ}
    (hℓ : 0 < ℓ) (hc : 0 < c) (hF : AFOn β ℓ c) (hA : AnchorOn Φ β L n S)
    (hfloor : ∀ b D, 1 / 100 < Φ b D) : ¬ CrossOn Φ L n S (1 / 100)
theorem GapChain.Campaign.not_crossOn_add_const ... (hΦ : ∀ b D, 0 ≤ Φ b D) (hw : 1 / 100 < w)
    (hA : AnchorOn (fun b D => Φ b D + w) β L n S) :
    ¬ CrossOn (fun b D => Φ b D + w) L n S (1 / 100)
```

- Coexistence twins (rows 1948, 1953: 4D SU(2), reflection positive, close to Wilson at large beta,
  Phi_2 > 1/100 at every side). Exact argument: the conclusion of `CrossOn ... (1/100)` never holds
  for the twin, so the node is false as soon as its hypothesis is met once on every late lattice,
  that is as soon as the twin has an anchor and growing couplings. That the twin has both is ARGUED
  (it is built close to Wilson at large beta); I did not prove it. `not_crossOn_of_floor` is the
  kernel form of this argument.
- A factor c > 1 per connected torus (R7): Phi gains 15 log c > 1/100 for c >= 2. `not_crossOn_add_const`.
- Spectator family (R6, R13). For the product of Wilson with the two-level spectator of row 2214
  section 4 at rate gamma, the defect is Phi_2 + c_gamma(D), with c_gamma >= 0.64 * 16 on the sides
  where gamma D^4 is small. For each fixed gamma the node holds at late K (the spectator has died).
  No (Delta, b_0, K_0) serves all gamma. So a proof of B must bound these constants from the Wilson
  action; structure alone cannot (PROVED in row 2214; CITED).
- Weak 5D SU(2) (heuristic, GUESSED at the level of formulas). There the defect of a small box is
  about c log(b / D) and the theory stays deconfined above a fixed coupling. Phi(b', D) <= S allows
  b' up to D e^(S/c), and the defect at b' - Delta is still far above 1/100. B fails; F holds.
- Weak 4D U(1): B and W HOLD (ARGUED). In the Coulomb phase the defect is about (45/2) log b plus a
  term that does not depend on the side (my own Gaussian count, not checked: the torus of side D has
  3 D^4 - 3 quadratic modes, and 16 (3 D^4 - 3) - (48 D^4 - 3) = -45). So Phi(b', D) <= S forces b' <= B(S), and
  with Delta = B(S) the conclusion is asked only below the transition, where the model is confined.
  The kernel statement `crossOn_of_sideFree_mono` records the abstract point: for a side-free
  increasing defect, `CrossOn` from S to S holds with Delta = 0. So U(1) is separated by F alone.
- Massive free field at fixed m r (R8): read b as log(1/(m a)). The defect is a function of m D. All
  four nodes hold (A, F trivially; W, B because the defect falls with m D). ARGUED. The architecture
  does not ask for more than a gapped field gives.
- SU(N >= 5) (R9): the nodes are asked only at b >= b_0. No fixed intermediate bare coupling is
  visited. Nothing SU(2)-specific is needed at a bulk transition.
- Reading of the dimension (R4), a remark (ARGUED). The additive form "b' >= b + Delta" is tied to
  marginal running, where the bare inverse coupling is the logarithm of the scale. Where the
  coupling has a dimension the calibrated coupling grows geometrically in k and the width of the
  crossover in b is proportional to b; then F in this form and B in this form both fail. So the
  two nodes together read the dimension four.

### 5.3 Is B true for SU(2)? (ARGUED; a guide, not a proof step)

If Phi_2(D; b) = Psi(D / xi(b)) in the scaling region, with xi(b) growing at least like exp(kappa b)
for some kappa > 0, Psi <= 1/100 on [rho_*, infinity) and {Psi <= S₁} inside [rho_1, infinity), then B
holds with Delta = (1/kappa) log(rho_* / rho_1). Only a positive lower bound on the growth rate of xi
and a bounded ratio rho_* / rho_1 are used. No sharp constant enters (R11).

### 5.4 Planned split of B for stage 2 (not built; PROVED by hand only)

Put G(b) = Phi_2(D; b) on a fixed lattice. G'(b) = 96 D^4 (u_D(b) - u_2D(b)), with u_N the mean of
Re tr U_p / 2 on the torus of side N (CITED: row 2259 section 6; `gap-select-astra62.md` L771-774).
- B2 (slope): there are mu > 0 and b_0 such that at late K and b >= b_0,
  1/100 <= G(b) <= S₁ implies G'(b) >= mu.
- B1 (structure): B2 gives B with Delta = S₁ / mu. Proof (hand). Let b_0 <= b, b + Delta <= b',
  G(b') <= S₁. (i) G cannot cross the level 1/100 upward as b falls: at the first such point x one
  has G(x) = 1/100 and G'(x) <= 0, against B2. (ii) The same at the level S₁. (iii) So either G is
  at most 1/100 somewhere in [b, b'] and then at b; or G lies in (1/100, S₁] on all of [b, b'], and
  then G(b) <= S₁ - mu Delta <= 1/100.
B1 needs the derivative of `Wilson.partition` in beta in Lean (a dominated-derivative lemma); it is a
structural node. B2 is the open SU(2) input: a lower bound, of relative size D^-4, on the finite-size
shift of the plaquette mean between the tori of sides D and 2D, at every coupling and side where the
defect is between 1/100 and S₁. In the record's words it is a lower bound on the "action deficit"
(row 1641), for the symmetric torus.

## 6. What is new, what is on file (searches made)

Lane searches (grep over FINISH.md and library/): "T-down", "VIR-down", "MONO-Delta",
"interaction measure", "trace anomaly", "step scaling", "Bakry", "log-Sobolev", "Poincare inequal",
"orbit space", "Makeenko|loop equation|Schwinger-Dyson", "bootstrap", "Langevin", "Polchinski",
"paramagnet", "diamagnet", "Brascamp", "Ricci", "Dobrushin", "Mack-Petkova", "heat kernel", "Kogut".
Each method name from "step scaling" on has hits in between 43 and 357 library files. The first
four names hit the rows cited in section 3. I therefore claim no new mechanism.

On file already:
- The transport downward in the bare coupling on the trajectory's own lattice: row 1610 (T-down),
  Theorem TR-down; before it row 720 Part 3 (Proposition MB). Stopped at row 1641.
- The derivative identity and the remark that a monotone defect would turn the seed into asymptotic
  scaling of the sublevel boundary: rows 2214 section 5 (c), 2259 section 6.
- The sign statement alone (MONO-Delta) and its failure for the ordered Ising model: row 720.
- The scale ladder with the anchor: rows 2262, 2299.

Not on file as far as these searches show (rows >= 2200 have no hit for "T-down", "VIR-down",
"MONO-Delta"):
- The descent stated for the full pressure defect Phi_2 on a fixed symmetric lattice, with the
  checked anchor of rows 2299/2306 as its hot end. (Row 720 lacked the anchor: its (BASE-Phi) was
  open. Row 1610 used the purity seed, a moving time and an unbuilt hot end.)
- The node `Cross`: a crossover of bounded width in the coupling, uniform in the lattice, with no
  monotonicity asked. It replaces the pair (MONO-Delta), (Z-UNB) of row 720 by one statement, and it
  is weaker than the slope statement (VIR-down): B2 implies B, not conversely.
- The observation that in this form no sharp constant is needed, and that node F, the only node
  false on weak U(1), is already a compiled theorem.
- The kernel theorems of section 4.4 and 5.

Honest size of this. These are a cleaner statement and a kernel-checked consumer for a route that
the record stopped for lack of a method at its band step. The band step is still open and I bring
no method for it. By G2's own standard ("a node that equals the seed or a listed restatement is not
progress"), B is not such a node; by the standard of check 1677 quoted in the inventory ("a strictly
stronger input with no method is not progress"), it is not progress either.

Gate header.
- G1'. Named Lean statements: section 4.3. Failing on weak 4D U(1) / Maxwell: F (section 5.1).
  Failing on other comparators: B (section 5.2).
- G2. B is not the seed: given A and F it implies the seed, and it asks a statement uniform in all
  couplings b >= b_0 and all late lattices, off the family. It is not one of the five listed
  restatements: it is not a statement at one box and one coupling. It is the order-one step.
- G3. The side is r = n L^J. n: any multiple of 8L above the n_* of row 2306. J: the J of
  `AFOn.frequently_gain` for the Delta of W and B together, any J with
  (11/(6 pi^2)) J log L >= Delta + 1.

## 7. Lean folder, build commands, axioms

Record read at `~/ym4d-lead/clone` commit 405e0f1d08dc.

Files (laptop copy: `cmteu-campaign/GapChain/`; Mac mini: `/Volumes/SANDISK SSD/lean-replay/r2350/src/GapChain/`):

| File | SHA-256 prefix | Content |
|---|---|---|
| `CampaignAbstract.lean` | 6e80566f10924bdb | `AnchorOn`, `AFOn`, `CrossOn`, `SeedOn` for an arbitrary defect and coupling sequence; the abstract architecture theorem; the comparator theorems. Imports `GapChain.SeedStatement` only. |
| `CampaignNodes.lean` | 2ca9f45d69aabe37 | `Anchor`, `AFLimit`, `Cross` over `Phi2` and `betaAt`; `seed_of_nodes`. |
| `CampaignArch.lean` | d7742baf58b14ff5 | `su2_gap_of_campaign_nodes`: node F proved, nodes give seed and gap, one `FixedObservableLimit`. Imports `SeedConsumer`, `CampaignNodes`. |
| `CampaignCheck.lean` | ab44a281c4f3d085 | `#print`, `#check`, `#print axioms`. Proves nothing. |
| `build.sh`, `try.sh` | | Row 2344's scripts with the folder name changed to r2350. `try.sh` was not used. |
| `base/` | | Byte copies of the 22 committed sources that were rebuilt (19 base modules, 3 `Seed*` modules). Not new; may be dropped. |
| `logs/` | | `build.log` and the Lean output of the four new modules and of `Seed*`, `Offset`, `PurIo`. |

Toolchain (queried in the release folder): `Lean (version 4.33.1, arm64-apple-darwin24.6.0, commit
819816b2e0a3bf405af45ae5c7af2491d8f5bee6, Release)`. Release `~/ym4d-papers/sa-ym4-lean-full` at
3932084a9b82fc79466b4a2faad9ec032b637445. Mathlib 0df444a360eaa60ab8c11dca51a86af692955474.

Recipe: row 2344's. For each module M, from the release folder, with S = the r2350 folder:

```
nice -n 15 ~/.elan/bin/lake env sh -c 'LEAN_PATH="$LEAN_PATH:$S/out" lean -R "$S/src" \
  -o "$S/out/GapChain/M.olean" -i "$S/out/GapChain/M.ilean" "$S/src/GapChain/M.lean"'
```

Commands run (one module at a time; each launch only at 40 percent free memory or more):

```
./build.sh SequenceLemma LemmaM1 TheoremS Wilson Transfer Periodic Trace Assembly Stage0 Stage2 \
           Stage3 Stage3b Stage4 Final Purity PurIo Offset CubicDefect CubicSeed \
           SeedStatement SeedContraction SeedConsumer            # 06:44:36Z-07:16:07Z, own base build
./build.sh CampaignAbstract                                      # 07:16:14Z-07:18:33Z
./build.sh CampaignNodes CampaignArch                            # 07:18:45Z-07:23:35Z
./build.sh CampaignCheck                                         # 07:23:57Z-07:26:11Z
```

- The 19 base modules and the 3 row 2344 modules are the committed sources. The SHA-256 of the
  concatenation of the 19 base files on the Mini equals that of the clone (prefix 4fc53dc0d6f0fab9,
  the value row 2344 reports). The three `Seed*` files have the hashes row 2344 reports.
- Every module compiled with exit code 0 at the first launch. No source was edited after a failed
  compile; there was none. The four new logs hold no warning and no error.
- Free memory at the launches: 52 to 60 percent (`logs/build.log`). Nothing was written into the
  built release or into another row's folder. No two Lean jobs ran at once.
- Source scan: `grep -n "sorry\|admit\|native_decide\|implemented_by\|^axiom\|unsafe" Campaign*.lean`
  returns nothing.
- The base module `Stage0` holds the release-skeleton `sorry` declarations that earlier receipts
  report. No theorem below depends on them: no axiom list contains `sorryAx`.

### Verbatim `#print axioms` output

`logs/CampaignAbstract.log` (complete file):

```
'GapChain.Campaign.tendsto_of_subseq_in_every_infinite' depends on axioms: [propext, Classical.choice, Quot.sound]
'GapChain.Campaign.AFOn.eventually_lower' depends on axioms: [propext, Classical.choice, Quot.sound]
'GapChain.Campaign.AFOn.eventually_ge' depends on axioms: [propext, Classical.choice, Quot.sound]
'GapChain.Campaign.AFOn.frequently_gain' depends on axioms: [propext, Classical.choice, Quot.sound]
'GapChain.Campaign.CrossOn.trans' depends on axioms: [propext, Classical.choice, Quot.sound]
'GapChain.Campaign.seedOn_of_nodes' depends on axioms: [propext, Classical.choice, Quot.sound]
'GapChain.Campaign.not_AFOn_of_bounded' depends on axioms: [propext, Classical.choice, Quot.sound]
'GapChain.Campaign.not_crossOn_of_floor' depends on axioms: [propext, Classical.choice, Quot.sound]
'GapChain.Campaign.not_crossOn_add_const' depends on axioms: [propext, Classical.choice, Quot.sound]
'GapChain.Campaign.crossOn_of_sideFree_mono' depends on axioms: [propext, Classical.choice, Quot.sound]
```

`logs/CampaignNodes.log` (complete file):

```
'GapChain.Campaign.seed_of_nodes' depends on axioms: [propext, Classical.choice, Quot.sound]
'GapChain.Campaign.not_growth_of_bounded' depends on axioms: [propext, Classical.choice, Quot.sound]
```

`logs/CampaignArch.log` (complete file):

```
'GapChain.Offset.su2_gap_of_campaign_nodes' depends on axioms: [propext, Classical.choice, Quot.sound]
```

`logs/CampaignCheck.log`, the axiom lines (the last two are the record theorems relied on):

```
'GapChain.Campaign.anchor_iff' depends on axioms: [propext, Classical.choice, Quot.sound]
'GapChain.Campaign.afLimit_iff' depends on axioms: [propext, Classical.choice, Quot.sound]
'GapChain.Campaign.cross_iff' depends on axioms: [propext, Classical.choice, Quot.sound]
'GapChain.Campaign.seed_of_nodes' depends on axioms: [propext, Classical.choice, Quot.sound]
'GapChain.Offset.su2_gap_of_campaign_nodes' depends on axioms: [propext, Classical.choice, Quot.sound]
'GapChain.KernelSeed.su2_fixed_observable_gap_of_seed' depends on axioms: [propext, Classical.choice, Quot.sound]
'GapChain.PurIo.su2_fixed_observable_cutoffs_at_fixed_offset' depends on axioms: [propext, Classical.choice, Quot.sound]
```

`logs/CampaignCheck.log`, the top theorem as the kernel prints it (verbatim):

```
GapChain.Offset.su2_gap_of_campaign_nodes : YangMills.FixedObservableLimit fun L M g₀ =>
  GapChain.Campaign.AFLimit L M g₀ ∧
    ∀ (n : ℕ) (S S₁ : ℝ),
      1 ≤ n →
        GapChain.Campaign.Anchor L M g₀ n S →
          GapChain.Campaign.Cross L n S S₁ →
            GapChain.Campaign.Cross L n S₁ (1 / 100) →
              ∃ J,
                GapChain.KernelSeed.SeedSA L M g₀ (n * L ^ J) ∧
                  ∃ K v ν S' X₂ X₄,
                    (∀ (j : ℕ), ↑(K j) ∈ GapChain.KernelSeed.entranceSet L M g₀ (n * L ^ J)) ∧
                      GapChain.FixedObservableWitnesses L M g₀ K v ν S' X₂ X₄ ∧
                        GapChain.HasMassGap (YangMills.Construction.LimitTheorem.centredOf S')
                            (GapChain.gapRate (2 ^ 15 * (n * L ^ J))) ∧
                          GapChain.HasUniqueVacuum (YangMills.Construction.LimitTheorem.centredOf S')
```

The definitions as the kernel prints them are in `logs/CampaignCheck.log`, lines 1-24.

### Points for the statement check

1. `n = 0` makes A, W and B true for a trivial reason (the torus of side 0 has `Phi2 = 0`).
   `Campaign.seed_of_nodes` has no hypothesis on n and then gives the empty statement `SeedSA ... 0`.
   The top theorem `su2_gap_of_campaign_nodes` asks `1 ≤ n`. Use the top theorem.
2. `Cross L n S s` is asked on the lattices `n L^K` only, at late K, at all real couplings
   `b ≥ b₀` and `b' ≥ b + Δ`. The existential `b₀` may be large; it cannot make the node empty,
   because the conclusion is asked at every `b ≥ b₀`.
3. `AFLimit` uses the whole sequence of cutoffs k in ℕ, with Lean's `x / 0 = 0` at k = 0. A limit
   does not see one index.
4. The top theorem's L₀ is `max L₀' 13`, with L₀' the bound of the PurIo theorem. Its (M, δ) are
   those of `PurIo.su2_fixed_observable_cutoffs_at_fixed_offset`. See the bookkeeping item of
   node A in section 4.5.
5. Node F is proved from a statement about subsequences. The step to the whole sequence is
   `tendsto_of_subseq_in_every_infinite`.
6. The comparator theorems are about abstract pairs (defect, coupling sequence). No U(1) model,
   twin or spectator is defined in the project. The link from each abstract hypothesis to the named
   model is an argument in section 5, with its label.

## 8. Remaining deliverable items

- Upper bounds on an excited trace, and their sources (R15). The only upper bound on Phi_2 at the
  seed side in this architecture is the composition: (a) the anchor at the late coupling, whose
  source is the release's convergent expansion in the unit-scale coupling x_K >= 2^1600 with the
  volume-growth theorem (rows 2299, 2306); it is extensive in n, S = S_0 n^4, and not small;
  (b) the transport W, B in the bare coupling on the fixed lattice. Its source is neither a
  convergent expansion nor a gluing or variational principle. It would be a lower bound on the
  finite-size shift of the plaquette mean (section 5.4). No source for it is identified.
- Family: Sussman-Alpoge (primary). Side: r = n L^J (section 6, G3). Cutoffs: the infinitely many k
  with beta_(k+J) - beta_k >= Delta (all late k if the increments of beta are uniformly positive,
  which the compiled limit does not give). Phase: bare couplings b >= b_0 only (weak bare coupling,
  any box coupling). Field domain: the full untwisted periodic partition function; the consumer
  gives the gap for the selected centred plaquette-energy scalar hierarchy (row 2334 scope).
  Multiplicities: the full traces, all eight electric sectors, every level with its multiplicity,
  because the nodes are statements about `Wilson.partition` itself.
- Kill kinds. None is recorded by this run. No node was refuted. No K1.
- The first unproved step, exactly: node B, `GapChain.Campaign.Cross L n S₁ (1/100)`:

      ∃ Δ b₀, 0 ≤ Δ ∧ ∀ᶠ K in atTop, ∀ b b', b₀ ≤ b → b + Δ ≤ b' →
        Phi2 b' (n * L ^ K) ≤ S₁ → Phi2 b (n * L ^ K) ≤ 1 / 100

  for one n and one S₁ for which W and A hold. It is not the seed, not the low-energy weight at one
  box, not a covariance at physical separation and not a twist free energy at the box. It is
  equivalent in content (ARGUED, given F and scaling) to the k-uniform count of doublings (Sigma-2)
  of row 2262 and to the band step C4 of row 1610: the crossover at order-one coupling. Node W, and
  the bookkeeping item of node A, are also unproved; they are weak-coupling items.

## 9. Log of status changes

- Node F: stated; PROVED (kernel) 07:23Z as the first conjunct of `su2_gap_of_campaign_nodes`.
- Node A: stated; hand proof on file (rows 2299, 2306, checked); not in the kernel; one bookkeeping item open.
- Node W: stated; open.
- Node B: stated; open.
- Implication nodes => `SeedSA` => gap: PROVED (kernel) 07:21Z and 07:23Z.
- Comparator statements (abstract): PROVED (kernel) 07:18Z.
- No node refuted. No redesign used (0 of 3).
- No numerical run was made. No Lean 4.36.0 job was needed: no proof step uses a finite computation.

## 10. My own assessment for the lead (not a decision)

Row 2345 unlocks stage 2 only if the check "certifies a faithful target and a non-restatement,
comparator-breaking SU(2)-input node with an untried mechanism".
- Faithful target: the target is row 2344's `SeedSA`, unchanged, and the consumer is in the kernel.
- Comparator-breaking: F (proved) breaks weak U(1) and Maxwell; B breaks twins, per-torus factors,
  the spectator family and (heuristic) 5D.
- Non-restatement: B is not the seed and not a listed restatement. It is strictly stronger than
  the seed given A and F, and it is the order-one step in another coordinate.
- Untried mechanism: NO, in my judgement. The descent is route (T-down) of the record. What this
  run adds is its full-pressure form with a paid hot end, the weaker node `Cross`, and the kernel
  proofs. I have no method for B, and section 3 records that the methods on file do not reach it.
If stage 2 were run on this architecture, its first two tasks would be structural (B1 of section
5.4 in the kernel; node A's bookkeeping item), then W, and it would then stand at B2 with no tool.

STATUS: 1 proved, 0 refuted, 3 open nodes (A has a checked hand proof but no kernel proof; W; B); the implication nodes => SeedSA => gap is proved in the kernel; open SU(2)-input nodes: B (`GapChain.Campaign.Cross L n S₁ (1/100)`).

CHECKPOINT 1: architecture "coupling descent on a fixed lattice" for the SA family. Nodes: F `GapChain.Campaign.AFLimit L M g₀` (betaAt/(k log L) -> 11/(3 pi^2)): PROVED in the kernel; SU(2)-input; false on free Maxwell and weak 4D U(1) (bounded calibrated coupling; kernel form `not_AFOn_of_bounded`, model link exact for Maxwell, ARGUED for compact U(1)). A `GapChain.Campaign.Anchor L M g₀ n S` (Phi2 <= S on the sides n L^K at their own late couplings): hand proof on file, CHECKED by row 2306, not in the kernel, one bookkeeping item open (the (M, delta) of the PurIo theorem); not an SU(2)-separating node. W `GapChain.Campaign.Cross L n S S₁` (bounded crossover width in the bare coupling, weak part): OPEN; weak-coupling item; holds (ARGUED) on weak U(1). B `GapChain.Campaign.Cross L n S₁ (1/100)` (bounded crossover width, band): OPEN; SU(2)-input; false on the coexistence twins of rows 1948/1953 and on any per-torus factor (kernel form `not_crossOn_of_floor`, `not_crossOn_add_const`; that the twins keep an anchor and growing couplings is ARGUED), not uniform over the spectator family of row 2214 (CITED), false on weak 5D SU(2) (heuristic); holds (ARGUED) on weak 4D U(1) and on a massive free field. Kernel: `GapChain.Campaign.seed_of_nodes` (F, A, W, B give `SeedSA L M g₀ (n L^J)`) and `GapChain.Offset.su2_gap_of_campaign_nodes` (one FixedObservableLimit: F holds, and A, W, B with n >= 1 give the seed and the SU(2) witnesses with HasMassGap and HasUniqueVacuum); axioms [propext, Classical.choice, Quot.sound]. Side r = n L^J. Honest limits: B is not the seed and not a listed restatement, but it is the order-one step (K-II) in the coupling coordinate, the full-pressure form of route (T-down) (rows 720, 1610-1646, stopped at 1641); this run brings no untried mechanism for B.

RESULT: Stage 1 done; stopped at checkpoint 1; no stage 2 work. PROVED (Lean 4.33.1 kernel, axioms [propext, Classical.choice, Quot.sound], no sorry, own base build in r2350): the four-node architecture F, A, W, B implies the row 2344 seed `SeedSA L M g₀ (n L^J)` for some J (`Campaign.seed_of_nodes`) and, in one FixedObservableLimit with n >= 1, the SU(2) witnesses with a mass gap at gapRate(2^15 n L^J) and a unique vacuum (`Offset.su2_gap_of_campaign_nodes`); node F, the growth betaAt/(k log L) -> 11/(3 pi^2) on the whole cutoff sequence, holds for every (L, M, g₀) of that limit; abstract comparator statements: bounded couplings falsify F, a defect floor above 1/100 (twins, per-torus factor) falsifies the crossover node, a side-free increasing defect satisfies it. Not proved: node A in the kernel (hand proof rows 2299/2306, checked; one bookkeeping item on (M, delta) open), node W, node B. Failed: I found no mechanism for B that the record has not tried; coupling descent is route (T-down) of rows 720 and 1610-1646, and the requirements table has no third mechanism class. No counterexample, no K1, no node refuted, no redesign used. First unproved step: node B, `GapChain.Campaign.Cross L n S₁ (1/100)`: there are Delta >= 0 and b_0 such that on every late torus of side n L^K, Phi2 <= S₁ at a coupling b' gives Phi2 <= 1/100 at every coupling b with b_0 <= b <= b' - Delta. It is not the seed, not the low-energy weight at one box, not a covariance at physical separation and not a twist free energy at the box; it is the crossover at order-one coupling, equivalent in content (ARGUED) to the k-uniform count of doublings of row 2262 and to the band step C4 of row 1610.
