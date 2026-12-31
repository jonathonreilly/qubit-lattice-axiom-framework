import WilsonPlaneMonomial

/-! Uniform approximation of any coordinate word by the unnormalized
Wilson kernel. Adding a point controls the residual at that point. -/
noncomputable section
open Finset
namespace ObliqueWilson.Time.TraceApprox
open Overlap.Two Response

variable (β : ℝ) (w : List (Fin 4))

def candidates : Set ℝ := {a | ∃ (ι : Type) (_ : Fintype ι) (v : ι → SU) (c : ι → ℝ),
  deviation β v c w = a}

theorem add_point {ι : Type} [Fintype ι] (x : ι → SU) (u : ι → ℝ) (y : SU) (c : ℝ) :
    deviation β (extend x y) (extend u c) w =
      deviation β x u w - 2*c*(mono w y - reading β x u y) + c^2 * Real.exp β := by
  have h := increment β x u y c
  unfold distance at h
  unfold deviation
  simp only [Fintype.sum_option,extend] at h ⊢
  linarith only [h]

theorem dense_word (bp : 0 < β) {ε : ℝ} (ep : 0 < ε) :
    ∃ (ι : Type) (_ : Fintype ι) (v : ι → SU) (c : ι → ℝ),
      ∀ y, |mono w y - reading β v c y| ≤ ε := by
  have b : BddBelow (candidates β w) := by
    refine ⟨0,?_⟩
    rintro a ⟨ι,i,v,c,rfl⟩
    exact positive_deviation β v c bp w
  have z : (candidates β w).Nonempty :=
    ⟨_,Unit,inferInstance,(fun _ => 1),(fun _ => 0),rfl⟩
  have p : 0 < Real.exp β := Real.exp_pos _
  obtain ⟨a,⟨ι,i,v,c,rfl⟩,k⟩ := exists_lt_of_csInf_lt z
    (lt_add_of_pos_right (sInf (candidates β w)) (show 0 < ε^2/Real.exp β by positivity))
  refine ⟨ι,i,v,c,fun y => ?_⟩
  let d := mono w y - reading β v c y
  have r := csInf_le b (show deviation β (extend v y) (extend c (d/Real.exp β)) w ∈
    candidates β w from ⟨_,inferInstance,_,_,rfl⟩)
  rw [add_point] at r
  have u : d^2 / Real.exp β < ε^2 / Real.exp β := by
    have e : 2*(d / Real.exp β)*d - (d / Real.exp β)^2 * Real.exp β = d^2 / Real.exp β := by
      field_simp
      ring
    unfold d at *
    linarith only [e,k,r]
  exact le_of_sq_le_sq (by rw [sq_abs]; exact ((div_lt_div_iff_of_pos_right p).mp u).le) ep.le

#print axioms add_point
#print axioms dense_word
end ObliqueWilson.Time.TraceApprox
