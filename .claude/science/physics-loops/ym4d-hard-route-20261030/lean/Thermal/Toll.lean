import Thermal.Alternating

namespace GapChain.Thermal
open Wilson
noncomputable section

variable {R : Box}

theorem shift_sum (f : Vertex R → ℝ) (i : Fin 3) :
    (∑ x, f (spatialStep x i)) = ∑ x, f x := by
  let e : Vertex R ≃ Vertex R := Equiv.piCongrRight fun j =>
    if j = i then finRotate (spatialSides R j) else Equiv.refl _
  have he (x : Vertex R) : spatialStep x i = e x := by
    funext j
    by_cases h : j = i <;> simp [spatialStep,e,h]
  simp_rw [he]
  exact e.sum_comp f

theorem total_toll {δ : ℝ} (hf : ∀ a b c d : SU2,
    δ ≤ loss a b + loss c d + loss a c + (2-loss b d))
    (he : 2 ∣ spatialSides R 0) (hn : 2 ≤ spatialSides R 0) (g : Gauges R) :
    δ/2 * Fintype.card (Vertex R) ≤
      temporalAction ((1:Slice R),gaugeAction R (twist R,g)) := by
  have hh := Finset.sum_le_sum (s := Finset.univ) (fun x _ => square_toll hf he hn g x)
  simp only [Finset.sum_const,Finset.card_univ,nsmul_eq_mul,Finset.sum_add_distrib] at hh
  rw [shift_sum (fun z => toll g (z,0)) 1,shift_sum (fun z => toll g (z,1)) 0] at hh
  have hp : 0 ≤ ∑ x, toll g (x,2) :=
    Finset.sum_nonneg fun _ _ => sub_nonneg.mpr (halfTrace_le_one _)
  change _ ≤ ∑ e, toll g e
  rw [Fintype.sum_prod_type]
  simp only [Fin.sum_univ_three,Finset.sum_add_distrib]
  linarith

#print axioms shift_sum
#print axioms total_toll
end
end GapChain.Thermal
