import GapChain.SeedConsumer
import GapChain.OneFoldSA

/-!
# The consumer of the one-fold seed (row 2431)

`OneFoldSA L M g₀ r` (file `OneFoldSA.lean`): for infinitely many cutoffs `k`,
`2 log Z(D × (2D)³) − log Z((2D)⁴) ≤ 1/100` at `D = r L^k` and `β = betaAt L M k g₀`.
This file proves that it gives the conclusion of row 2344's
`su2_fixed_observable_gap_of_seed` at the doubled side `2r`.

The proof is that of `su2_fixed_observable_gap_of_seed` (`SeedConsumer.lean`, row 2344,
Claude Fable 5.2, checked in row 2348) with one inserted step, `entrance_of_fold`.
The transfer operator, the Peter–Weyl trace and the continuum witnesses are those of Ethan
Sussman and Levent Alpoge, with Claude and Codex as authors of their text.
-/

set_option autoImplicit false
set_option Elab.async false
noncomputable section

open Filter Set YangMills YangMills.Construction
open TransferOperators SpinHarmonics SeparatedTuples LimitTheorem
open GapChain.Stage3
open GapChain.Wilson (Dir Sides)

namespace GapChain.KernelSeed

/-- For every `(L, M, g₀)` of the fixed-observable limit and every integer `r ≥ 1`: the
one-fold seed `OneFoldSA L M g₀ r` gives SU(2) witnesses on cutoffs in the fold set, a mass
gap at `gapRate (2^15 (2r))` and a unique vacuum. -/
theorem su2_fixed_observable_gap_of_oneFold :
    FixedObservableLimit (fun L M g₀ =>
      ∀ r : ℕ, 1 ≤ r → OneFoldSA L M g₀ r →
        ∃ K v ν S X₂ X₄, (∀ j, (K j : ℕ) ∈ foldSet L M g₀ r) ∧
          FixedObservableWitnesses L M g₀ K v ν S X₂ X₄ ∧
          HasMassGap (centredOf S) (gapRate (2 ^ 15 * (2 * r))) ∧
          HasUniqueVacuum (centredOf S)) := by
  obtain ⟨L₀, h⟩ := Offset.su2_fixed_observable_gap_of_infinite_passing
  refine ⟨max L₀ 3, fun L hodd hL => ?_⟩
  obtain ⟨M, δ, hside, hδ, hroots, hP⟩ := h L hodd ((le_max_left ..).trans hL)
  have hL3 : 3 ≤ L := (le_max_right ..).trans hL
  refine ⟨M, δ, hside, hδ, hroots, fun g₀ hg r hr hseed => ?_⟩
  obtain ⟨k₀, hk₀⟩ := eventually_atTop.mp hroots
  have hA : (foldSet L M g₀ r \ {k | k < max k₀ 1}).Infinite :=
    hseed.sdiff (Set.finite_lt_nat _)
  have hsub : foldSet L M g₀ r \ {k | k < max k₀ 1} ⊆
      PurIo.passingCutoffs L M g₀ (2 ^ 15 * (2 * r)) := by
    rintro k ⟨hk, hkN⟩
    have hkN' : max k₀ 1 ≤ k := not_lt.mp hkN
    have hg0 : 0 < renormalizedBareCoupling L M k g₀ :=
      (hk₀ k ((le_max_left ..).trans hkN') g₀ hg).1.1
    have hβ : 0 < betaAt L M k g₀ := inv_pos.mpr (sq_pos_of_pos hg0)
    have hk1 : k ≠ 0 := by
      have : 1 ≤ k := (le_max_right ..).trans hkN'
      omega
    have hD : 3 ≤ r * L ^ k :=
      hL3.trans ((le_self_pow₀ (by omega : 1 ≤ L) hk1).trans (Nat.le_mul_of_pos_left _ hr))
    have hk' : Fold (betaAt L M k g₀) (r * L ^ k) ≤ 1 / 100 := hk
    have hent : k ∈ entranceSet L M g₀ (2 * r) := by
      show Phi2 (betaAt L M k g₀) (2 * r * L ^ k) ≤ 1 / 100
      rw [Nat.mul_assoc]
      exact entrance_of_fold hβ hD hk'
    have hD2 : 3 ≤ 2 * r * L ^ k := by
      rw [Nat.mul_assoc]
      omega
    exact passing_of_entrance hβ hD2 hent
  obtain ⟨K, v, ν, S, X₂, X₄, hmem, hw, hgap, hvac⟩ :=
    hP g₀ hg (2 ^ 15 * (2 * r)) _ (Nat.mul_pos (by norm_num) (by omega))
      ⟨32 * (2 * r), by ring⟩ hA hsub
  exact ⟨K, v, ν, S, X₂, X₄, fun j => (hmem j).1, hw, hgap, hvac⟩

end GapChain.KernelSeed

#print axioms GapChain.KernelSeed.su2_fixed_observable_gap_of_oneFold
