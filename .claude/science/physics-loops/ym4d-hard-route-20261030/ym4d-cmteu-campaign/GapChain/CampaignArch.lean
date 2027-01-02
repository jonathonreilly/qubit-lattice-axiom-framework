import GapChain.SeedConsumer
import GapChain.CampaignNodes

/-!
# Row 2350, stage 1: the architecture on the Sussman-Alpoge family, with its consumer

One `FixedObservableLimit` statement carries, for the same `(L, M, δ)`:
* node F (`Campaign.AFLimit`), proved here from
  `PurIo.su2_fixed_observable_cutoffs_at_fixed_offset` (every infinite set of cutoffs holds a
  subsequence with `betaAt / (K log L) → 11 / (3 π²)`, so the whole sequence converges);
* the implication: nodes A, W, B give the seed `SeedSA L M g₀ (n L^J)` and then the SU(2)
  witnesses with a mass gap and a unique vacuum (the consumer of row 2344).

The block marked "Offset body" is the proof text of
`Offset.su2_fixed_observable_gap_of_infinite_passing` (lean/gapchain/GapChain/Offset.lean),
copied without change. It is repeated here because that theorem hides its `(M, δ)` behind an
existential, so its conclusion cannot be combined with node F after the fact.
-/

set_option autoImplicit false
set_option Elab.async false
noncomputable section

open Filter MeasureTheory Set YangMills YangMills.Construction
open YangMills.Formulation YangMills.ContinuumLimit
open TheStatementsProvedTogether PeriodicLattice LimitTheorem
open scoped Topology

namespace GapChain.Offset

open SeparatedTuples
open InfiniteLattice (AmbientSpace)
open ConfigSpace SchwartzOps
open scoped ENNReal ComplexConjugate

/-- **Row 2350, architecture with consumer.** For every `(L, M, g₀)` of the fixed-observable
limit: node F holds; and nodes A (anchor at level `S` on the sides `n L^K`), W (crossover
from `S` to `S₁`) and B (crossover from `S₁` to `1/100`) give, for some `J`, the seed at the
side `n L^J` and SU(2) witnesses with a mass gap and a unique vacuum. -/
theorem su2_gap_of_campaign_nodes :
    FixedObservableLimit (fun L M g₀ =>
      Campaign.AFLimit L M g₀ ∧
      ∀ (n : ℕ) (S S₁ : ℝ), 1 ≤ n → Campaign.Anchor L M g₀ n S → Campaign.Cross L n S S₁ →
        Campaign.Cross L n S₁ (1 / 100) →
        ∃ J : ℕ, KernelSeed.SeedSA L M g₀ (n * L ^ J) ∧
          ∃ K v ν S' X₂ X₄, (∀ j, (K j : ℕ) ∈ KernelSeed.entranceSet L M g₀ (n * L ^ J)) ∧
            FixedObservableWitnesses L M g₀ K v ν S' X₂ X₄ ∧
            HasMassGap (centredOf S') (gapRate (2 ^ 15 * (n * L ^ J))) ∧
            HasUniqueVacuum (centredOf S')) := by
  obtain ⟨L₀, head⟩ := PurIo.su2_fixed_observable_cutoffs_at_fixed_offset
  refine ⟨max L₀ 13, fun L hodd hlarge => ?_⟩
  have hL : Conventions.IsAdmissibleBlockingFactor L := ⟨hodd, (le_max_right ..).trans hlarge⟩
  have hL13 : 13 ≤ L := (le_max_right ..).trans hlarge
  obtain ⟨M, δ, hM, hδ, hroots, hsel⟩ := head L hodd ((le_max_left ..).trans hlarge)
  refine ⟨M, δ, hM, hδ, hroots, fun g₀ hg => ?_⟩
  -- Node F on the whole sequence of cutoffs.
  have hAF : Campaign.AFLimit L M g₀ := by
    refine Campaign.tendsto_of_subseq_in_every_infinite
      (f := fun k : ℕ => betaAt L M k g₀ / ((k : ℝ) * Real.log L)) (fun A hA => ?_)
    obtain ⟨K, J, _, r, p, Bs, c₅, lam, CT, G, Nw, _, _, hK, _, hmem, _, _, _, _, _, hbs⟩ :=
      hsel g₀ hg A hA
    exact ⟨K, hK, hmem, hbs⟩
  -- The Offset consumer at this `(L, M, g₀)`.
  have hoff : ∀ (ℓ : ℕ) (A : Set ℕ), 0 < ℓ → 1024 ∣ ℓ → A.Infinite →
      A ⊆ PurIo.passingCutoffs L M g₀ ℓ →
        ∃ K v ν S X₂ X₄, (∀ j, (K j : ℕ) ∈ A) ∧
          FixedObservableWitnesses L M g₀ K v ν S X₂ X₄ ∧
          HasMassGap (centredOf S) (gapRate ℓ) ∧ HasUniqueVacuum (centredOf S) := by
    clear hAF
    intro ℓ A hℓ hd hA hpass
    -- BEGIN Offset body (copied)
    obtain ⟨K, J, _, r, p, Bs, c₅, lam, CT, G, Nw, rfl, hc, hK, hJ, hmem, hadd, hroot, hfp, _,
      hgs, hbs⟩ := hsel g₀ hg A hA
    let L := p.side
    let β j := betaAt L M (K j) g₀
    have hβ j : 0 < β j := inv_pos.mpr (sq_pos_of_pos (hroot j).1.1)
    have h3 : 3 ≤ L := by have := hL.2; change 13 ≤ L at this; omega
    have hmono : StrictMono fun j => (J j : ℕ) := fun _ _ hij => hJ hij
    -- Export at the passage cutoffs using the bare couplings of the original cutoffs.
    obtain ⟨φ, m, μ, S, X₂, X₄, hφ, _, hμ, hm, _, hconv, _, hx₂, h₂, hx₄, h₄,
      ⟨D, T, hD, hT, hgr, heu, hos, hps, hr, hcum⟩, B, C, hC, hB, hcomp, hng⟩ :=
      su2_continuum_limit_of_frequent_passage os_axioms_for_components hL hc J β
        hmono.tendsto_atTop hβ (Frequently.of_forall hfp)
    obtain ⟨e, v, he, hv, hvtop⟩ := shift_volumes (by omega : 1 ≤ L) r (fun i => (m i : ℕ)) hm
    let t := φ ∘ e
    let K' := K ∘ t
    have ht : StrictMono t := hφ.comp he
    have ha := TestFunctions.PairTransport.meshSize_natCast_pos (by omega : 0 < L) r
    let S' := scaleFamily ha S
    -- Each inner volume limit uses all separated tests on its defining subsequence.
    choose ν hν hmatch using fun i => match_volume_state hL (J (t i)) (K' i) r
      (hadd (t i)) (hβ (t i)) (μ (e i)) (hμ (e i))
    have hi n hn (X : TestSpaces.SepTupleOfCard n) :
        Tendsto (fun i => InfiniteLattice.smearedEnergyCumulant (ν i) X.1) atTop (𝓝 (S' n hn X : ℂ)) :=
      ((hconv n hn (scaleTuple ha X)).2.1.comp he.tendsto_atTop).congr fun i =>
        ((hmatch i n hn X).trans (stateAtOffset_cumulant (by omega : 0 < L) (hadd (t i))
          (μ (e i)) (hμ (e i)).1 hn X)).symm
    have hf n hn (X : TestSpaces.SepTupleOfCard n) :
        Tendsto (fun i => SchwingerFunctions.connectedSchwingerR4 L (v i) (K' i) (β (t i)) X.1)
          atTop (𝓝 (S' n hn X : ℂ)) := by
      apply ((hconv n hn (scaleTuple ha X)).2.2.comp he.tendsto_atTop).congr
      intro i
      change SchwingerFunctions.connectedSchwingerR4 L (m (e i)) (J (t i)) (β (t i)) _ = _
      change _ = SchwingerFunctions.connectedSchwingerR4 L (v i) (K (t i)) (β (t i)) _
      rw [← hadd, ← hv]
      exact (torus_cumulant_at_offset h3 (v i) (J (t i)) r (β (t i)) X.1).symm
    -- Reassemble the release at the fine mesh before applying the purity estimate.
    have hw : FixedObservableWitnesses L M g₀ K' v ν S'
        (scaleTuple (inv_pos.mpr ha) X₂) (scaleTuple (inv_pos.mpr ha) X₄) := by
      refine ⟨hK.comp ht, fun i => hroot (t i), hgs.comp ht.tendsto_atTop, hν, hvtop,
        hbs.comp ht.tendsto_atTop, fun n hn X => ⟨?_, hi n hn X, hf n hn X⟩,
        fun n X => ⟨volume_moments_tendsto hL K' ν (fun i => (hν i).1) S' hi n X,
          su2_moments_tendsto hL (.of_forall fun i => (v i).pos) (.of_forall fun i => hβ (t i)) hf n X⟩,
        fun i => (hx₂ i).comp (contDiff_const_smul _), ?_,
        fun i => (hx₄ i).comp (contDiff_const_smul _), ?_, ?_, ?_⟩
      · obtain ⟨i, hs, hsep, Z, hZ⟩ := (hconv n hn X).1.exists
        filter_upwards [hvtop.eventually_ge_atTop (torusSide L (m i))] with j hj
        exact ⟨hs, hsep, Z, fun k => ⟨fun x hx y hy => ((hZ k).1 x hx y hy).trans
          (div_le_div_of_nonneg_right hj (by norm_num)), (hZ k).2⟩⟩
      · simpa only [S', scaleFamily, scaleTuple_inverse] using h₂
      · simpa only [S', scaleFamily, scaleTuple_inverse] using h₄
      · rw [show centredOf S' = scaleFunctional ha (centredOf S) from centred_scale ha S]
        exact ⟨scaleConstants (meshSize L (r : ℤ)) D, scaleFlat ha T, scaleConstants_valid hD,
          scale_representative ha hT, scale_growth ha hD hgr, scale_euclidInvariant ha heu,
          scale_osPositive ha hos, scale_permSymmetric ha hps, scale_reflectionReal ha hr,
          fun n hn X => (connected_scale ha _ X).trans (hcum n hn (scaleTuple ha X))⟩
      · rw [show centredOf S' = scaleFunctional ha (centredOf S) from centred_scale ha S]
        refine ⟨scaleDecomposition ha B, scaleConstants (meshSize L (r : ℤ)) C, scaleConstants_valid hC, canonical_scale ha hB,
          fun ξ => ?_, hng.mono fun _ h => nonGaussian_scale ha h⟩
        obtain ⟨U, hu, hos⟩ := hcomp ξ
        exact ⟨scaleFlat ha U, scale_representative ha hu, scale_OS ha hC hos⟩
    exact ⟨K', v, ν, S', _, _, fun i => hmem (t i), hw, Purity.massGap_of_purity hL hw.inputs
      ⟨hℓ, hd, Frequently.of_forall fun i => hpass (hmem (t i))⟩⟩
    -- END Offset body
  refine ⟨hAF, fun n S S₁ hn hAn hW hB => ?_⟩
  obtain ⟨J, hseed⟩ := Campaign.seed_of_nodes (by omega) hAF hAn hW hB
  refine ⟨J, hseed, ?_⟩
  -- From here: the proof text of `KernelSeed.su2_fixed_observable_gap_of_seed` at `r = n L^J`.
  have hr : 1 ≤ n * L ^ J := Nat.mul_pos hn (pow_pos (by omega) J)
  obtain ⟨k₀, hk₀⟩ := eventually_atTop.mp hroots
  have hA' : (KernelSeed.entranceSet L M g₀ (n * L ^ J) \ {k | k < max k₀ 1}).Infinite :=
    hseed.sdiff (Set.finite_lt_nat _)
  have hsub : KernelSeed.entranceSet L M g₀ (n * L ^ J) \ {k | k < max k₀ 1} ⊆
      PurIo.passingCutoffs L M g₀ (2 ^ 15 * (n * L ^ J)) := by
    rintro k ⟨hk, hkN⟩
    have hkN' : max k₀ 1 ≤ k := not_lt.mp hkN
    have hg0 : 0 < renormalizedBareCoupling L M k g₀ :=
      (hk₀ k ((le_max_left ..).trans hkN') g₀ hg).1.1
    have hβ : 0 < betaAt L M k g₀ := inv_pos.mpr (sq_pos_of_pos hg0)
    have hk1 : k ≠ 0 := by
      have : 1 ≤ k := (le_max_right ..).trans hkN'
      omega
    have hD : 3 ≤ n * L ^ J * L ^ k :=
      (by omega : 3 ≤ L).trans ((le_self_pow₀ (by omega : 1 ≤ L) hk1).trans
        (Nat.le_mul_of_pos_left _ hr))
    exact KernelSeed.passing_of_entrance hβ hD hk
  obtain ⟨K, v, ν, S', X₂, X₄, hmem, hw, hgap, hvac⟩ :=
    hoff (2 ^ 15 * (n * L ^ J)) _ (Nat.mul_pos (by norm_num) hr) ⟨32 * (n * L ^ J), by ring⟩
      hA' hsub
  exact ⟨K, v, ν, S', X₂, X₄, fun j => (hmem j).1, hw, hgap, hvac⟩

end GapChain.Offset

#print axioms GapChain.Offset.su2_gap_of_campaign_nodes
