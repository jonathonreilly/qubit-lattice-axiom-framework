import Thermal.RibbonExchange

namespace GapChain.Thermal
open Wilson MeasureTheory
noncomputable section
variable {N : Sides} {d : ℕ}

theorem ribbon_int {X : Type} [TopologicalSpace X] [CompactSpace X] [MeasurableSpace X]
    [BorelSpace X] {μ : Measure X} [IsFiniteMeasure μ] {F : X → ℝ} (hc : Continuous F) :
    Integrable F μ :=
  hc.integrable_of_hasCompactSupport (HasCompactSupport.of_compactSpace _)

theorem ribbon_cancel (E : Finset (Site N)) {F D : Config N × Config N → ℝ}
    (hf : Continuous F) (hd : Continuous D)
    (hw : ∀ z, F (exchange E z) = -(F z * Real.exp (-D z)))
    (hx : ∀ z, D (exchange E z) = -D z) :
    (∫ z, F z ∂twinHaar N) = ∫ z, F z * unpaired (D z) ∂twinHaar N := by
  have hc : Continuous (fun z => F z * unpaired (D z)) := hf.mul (unpaired_cont.comp hd)
  have h := exchange_integral E (hf.sub hc)
  have he (z) :
      F (exchange E z) - F (exchange E z) * unpaired (D (exchange E z)) =
        -(F z - F z * unpaired (D z)) := by
    rw [hw,hx]
    linear_combination -F z * unpaired_match (D z)
  simp only [Pi.sub_apply,he,integral_neg] at h
  rw [integral_sub (ribbon_int hf) (ribbon_int hc)] at h
  linarith

theorem ribbon_sieve (S : Fin d → Finset (Site N)) {F : Config N × Config N → ℝ}
    (D : Fin d → Config N × Config N → ℝ)
    (hf : Continuous F) (hd : ∀ i, Continuous (D i))
    (hw : ∀ i z, F (exchange (S i) z) = -(F z * Real.exp (-D i z)))
    (hx : ∀ i j z, D j (exchange (S i) z) = if j = i then -D j z else D j z)
    (s : Finset (Fin d)) :
    (∫ z, F z ∂twinHaar N) =
      ∫ z, F z * ∏ i ∈ s, unpaired (D i z) ∂twinHaar N := by
  induction s using Finset.induction_on with
  | empty => simp
  | @insert i s hi ih =>
    rw [ih]
    have hc : Continuous (fun z => F z * ∏ j ∈ s, unpaired (D j z)) :=
      hf.mul (continuous_finsetProd _ fun j _ => unpaired_cont.comp (hd j))
    refine (ribbon_cancel (S i) hc (hd i) ?_ (fun z => by rw [hx,if_pos rfl])).trans ?_
    · intro z
      have he : ∏ j ∈ s, unpaired (D j (exchange (S i) z)) =
          ∏ j ∈ s, unpaired (D j z) := by
        refine Finset.prod_congr rfl fun j hj => ?_
        rw [hx,if_neg (show j ≠ i by rintro rfl; contradiction)]
      rw [hw,he]
      ring
    apply integral_congr_ae
    exact ae_of_all _ fun z => by dsimp only; rw [Finset.prod_insert hi]; ring

#print axioms ribbon_int
#print axioms ribbon_cancel
#print axioms ribbon_sieve
end
end GapChain.Thermal
