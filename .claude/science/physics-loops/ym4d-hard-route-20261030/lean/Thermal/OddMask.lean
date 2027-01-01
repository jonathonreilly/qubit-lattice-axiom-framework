import Thermal.OddRing
import Thermal.MaskErase

namespace GapChain.Thermal
open Wilson Wilson.Periodic Kernel MeasureTheory
noncomputable section

variable {I J X : Type*} {m : ℕ}
variable [TopologicalSpace X] [CompactSpace X] [MeasurableSpace X]
  [BorelSpace X] [SecondCountableTopology X]
variable (μ : Measure X) [IsProbabilityMeasure μ]
variable (K : I → PairFn X) (W : J → C(X,ℝ))

theorem odd_domination [Fintype I] [Fintype J] (o : I) (d : I → ℕ)
    (hd : ∀ i, d i = 0 ↔ i = o) (h : ∀ i, InCone (K i)) (hle : ∀ i, InCone (K o - K i))
    (hw : ∀ j r, 0 ≤ W j r) (w : OddIndex m → I) (v : OddIndex m → J) :
    ∃ u : OddIndex m → J,
      weightedRing μ K W w v ≤ weightedRing μ K W (fun _ : OddIndex m => o) u := by
  classical
  have hex (q : OddIndex m → I) : ∃ y : OddIndex m → J, ∀ x,
      weightedRing μ K W q x ≤ weightedRing μ K W q y := by
    obtain ⟨y,_,hy⟩ := Finset.univ.exists_max_image (weightedRing μ K W q)
      ⟨v,Finset.mem_univ _⟩
    exact ⟨y,fun x => hy x (Finset.mem_univ _)⟩
  choose g hg using hex
  let F (q : OddIndex m → I) := weightedRing μ K W q (g q)
  have hrot (q : OddIndex m → I) (r : OddIndex m) : F q ≤ F (fun i => q (r+i)) :=
    (rotate_weighted μ K W q (g q) r).symm.le.trans (hg _ _)
  have hs (q : OddIndex m → I) (r : OddIndex m) : F (fun i => q (r+i)) = F q := by
    refine le_antisymm ?_ (hrot q r)
    simpa only [← add_assoc,add_neg_cancel,zero_add] using hrot (fun i => q (r+i)) (-r)
  refine ⟨g (fun _ => o),(hg _ _).trans (odd_maximum o d hd F hs ?_ w)⟩
  intro A B a
  obtain ⟨x,y,j,hxy⟩ := split_odd_values (g (oddWord A B a))
  refine le_trans ?_ (add_le_add (hg _ (oddValues x x j)) (hg _ (oddValues y y j)))
  unfold F
  rw [hxy]
  exact odd_reflection μ K W h hw o hle A B a x y j

variable {R : Box} {β u : ℝ}

theorem odd_temporal (s : OddIndex m → Finset (Edge R)) (W : OddIndex m → C(Slice R,ℝ))
    (hw : ∀ j r, 0 ≤ W j r) (hb : 0 < β) (hu : 0 < u) (h1 : u ≤ 1) :
    ∃ v : OddIndex m → OddIndex m,
      u^(2 * ∑ i, (s i).card) *
        (∫ U, density β U * Real.exp (((1-u)*β) * temporalPatchLoss s U) *
          sliceWeights W id U ∂haar (sides (m+1+(m+1)+1) R)) ≤
        ∫ U, density β U * sliceWeights W v U ∂haar (sides (m+1+(m+1)+1) R) := by
  let K := markedBond (R := R) β u
  have hp (p) := (markedBond_order (R := R) hb hu h1 p).1
  have hle (p) : InCone (K ∅ - K p) := by
    unfold K
    rw [markedBond_empty]
    exact (markedBond_order hb hu h1 p).2
  obtain ⟨v,h⟩ := odd_domination (sliceHaar R) K W ∅ Finset.card
    (fun _ => Finset.card_eq_zero) hp hle hw s id
  refine ⟨v,?_⟩
  unfold K at h
  rw [← temporal_patch_mean,← temporal_patch_mean] at h
  simpa [temporalPatchLoss] using h

theorem odd_zero (hb : 0 < β) (hu : 0 < u) (h1 : u ≤ 1)
    {P : FaceMask (sides (m+1+(m+1)+1) R)} (hp : maskSymm P) :
    ∃ Q : FaceMask (sides (m+1+(m+1)+1) R), maskSymm Q ∧ maskMean β u P ≤ maskMean β u Q ∧
      ∀ i, i = 0 ∨ unmarked P i → unmarked Q i := by
  obtain ⟨v,h⟩ := odd_temporal (m := m) (temporalMask P) (spatialTilt β u P)
    (fun _ _ => (Real.exp_pos _).le) hb hu h1
  refine ⟨copyLayers P v,copy_symm hp v,?_,copy_unmarked P v⟩
  rw [mask_integral β hu P,copy_mean]
  exact h

#print axioms odd_domination
#print axioms odd_temporal
#print axioms odd_zero
end
end GapChain.Thermal
