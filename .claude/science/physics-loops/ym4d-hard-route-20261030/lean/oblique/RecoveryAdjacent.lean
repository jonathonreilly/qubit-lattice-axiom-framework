import RecoveryDeficit
import RecoveryPairs

/-! Test only one doubling. A small drop at the start of a
fixed interval controls all later drops within that interval. -/
noncomputable section
open MeasureTheory Real Finset StressCharge Filter Topology
namespace ObliqueWilson.Time.Shear.Probe.LocalTime
open Smear Polynomial
namespace Recovery

variable {α : Type*} [MeasurableSpace α] (p : FaceRay.Data α)
variable (L : Mesh) (X : Block L)

theorem interval (h : Decays p) (m j : ℕ) :
    fall p j m ≤ 17^m * fall p j 1 := by
  have nn (i : ℕ) : 0 ≤ fall p i 1 := by
    have l : R i ≤ R (i+1) := pow_le_pow_right₀ (by norm_num) (by omega)
    exact mul_nonneg (sq_nonneg _) (sub_nonneg.mpr (sixth p (R_pos i) l))
  induction m generalizing j with
  | zero => simpa [fall] using nn j
  | succ m ih =>
    rw [pow_succ (17:ℝ) m,Nat.add_comm m,split_fall]
    have a := (ih (j+1)).trans
      (mul_le_mul_of_nonneg_left (propagate p h j) (by positivity))
    have b := mul_le_mul_of_nonneg_right
      (show (1:ℝ) ≤ 17^m from one_le_pow₀ (by norm_num)) (nn j)
    linarith only [a,b]

def Adjacent : Prop :=
  (∃ B : ℝ, 0 < B ∧ ∀ᶠ j in atTop, testAt L X j 1 B) ∧
  ∀ ε : ℝ, 0 < ε → ∃ᶠ j in atTop, testAt L X j 1 ε

theorem flat_of_adjacent (d : Decays p) (g : Tables p L X) (ok : Aligned L)
    (sym : Symmetric L X) (h : Adjacent L X) : Flat p := by
  obtain ⟨⟨B,hB,t⟩,u⟩ := h
  have pos := (p.u 1).bounds.1
  refine ⟨⟨B*(p.u 1).V+1,by positivity,?_⟩,?_⟩
  · exact t.mono fun j hj => (transfer p L X g ok sym hj).trans (le_add_of_nonneg_right zero_le_one)
  intro m ε he
  have w : 0 < 17^m * ((p.u 1).V+1) := by positivity
  refine (u (ε/(17^m*((p.u 1).V+1))) (by positivity)).mono ?_
  intro j hj
  refine (interval p d m j).trans ((mul_le_mul_of_nonneg_left
    (transfer p L X g ok sym hj) (by positivity)).trans ?_)
  rw [div_mul_eq_mul_div,← mul_div_assoc,div_le_iff₀ w]
  linarith only [mul_pos (pow_pos (by norm_num : (0:ℝ) < 17) m) he]

#print axioms interval
#print axioms flat_of_adjacent
end Recovery
end ObliqueWilson.Time.Shear.Probe.LocalTime
