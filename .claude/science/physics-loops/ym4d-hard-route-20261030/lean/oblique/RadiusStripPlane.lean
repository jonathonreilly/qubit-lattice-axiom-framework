import RadiusStripFace

/-! Sum cells in a plane, and use nonnegativity to retain one plaquette from each pair. -/
noncomputable section
open MeasureTheory YangMills.Wilson Finset
namespace ObliqueWilson.Time.Staple.Radius
open Fold Wave Information Response Shear
open Strip _root_.ObliqueWilson.Time.Staple.Binary
attribute [local instance] Response.countable Response.prob
variable {N : ℕ} [NeZero N] (β : ℝ) {f : Obs G N}

namespace Board
open Columns
variable {B : ℕ}

variable {ι : Type} (s : Finset ι) (p : ι → Face N) (c : ℝ)

def cells (t : ZMod N) (U : Field G N) := c * ∑ i ∈ s, cell (p i) t U

theorem cells_fits (per : N = 2*B) (h : ∀ i ∈ s, (p i).val.1 2 = 0) :
    Fits B (cells s p c) := by
  have f (i) (hi : i ∈ s) := cell_fits (h i hi) per
  constructor
  · exact fun t => continuous_const.mul (continuous_finsetSum s fun i hi => (f i hi).cont t)
  · exact fun t r U => congrArg (c * ·) (sum_congr rfl fun i hi => (f i hi).slide t r U)
  · exact fun t U => congrArg (c * ·) (sum_congr rfl fun i hi => (f i hi).refl t U)
  · exact fun k hk U V e =>
      congrArg (c * ·) (sum_congr rfl fun i hi => (f i hi).read k hk U V e)

omit [NeZero N] in
theorem cells_le (cp : 0 ≤ c) (U : Field G N) :
    c * (∑ i ∈ s, energy G U (p i)) ≤ cells s p c 0 U := by
  apply mul_le_mul_of_nonneg_left _ cp
  apply sum_le_sum
  intro i _
  have e : tile (p i) 0 U = energy G U (p i) := by
    simp only [tile,shiftAt,addSite,Pi.single_zero,zero_add]
  rw [cell,e]
  exact le_add_of_nonneg_right (Line.pos_face _ _)

theorem cells_sum (U : Field G N) :
    ∑ t, cells s p c t U = (2*c) * ∑ t, ∑ i ∈ s, tile (p i) t U := by
  have e (i : ι) : ∑ t, cell (p i) t U = 2 * ∑ t, tile (p i) t U := by
    have h : ∑ t, tile (p i) (t+(1-disp (p i))) U = ∑ t, tile (p i) t U :=
      Equiv.sum_comp (Equiv.addRight _) (fun t => tile (p i) t U)
    simp only [cell,sum_add_distrib,h,two_mul]
  unfold cells
  rw [← mul_sum,sum_comm,sum_comm (f:=fun t i => tile (p i) t U)]
  simp only [e,← mul_sum]
  ring

theorem plane_bound (per : N = 2*B) (h : ∀ i ∈ s, (p i).val.1 2 = 0) (cp : 0 ≤ c) :
    (N:ℝ) * lm β (fun U => c * ∑ i ∈ s, energy G U (p i)) ≤
      lm β (fun U => (2*c) * ∑ t, ∑ i ∈ s, tile (p i) t U) := by
  have a := cells_fits s p c per h
  have b := along_line β a per
  simp_rw [cells_sum] at b
  exact le_trans (mul_le_mul_of_nonneg_left (lm_le β
    (continuous_const.mul (continuous_finsetSum _ fun i _ => face_cont G ct (p i)))
    (a.cont 0) (cells_le s p c cp)) (by positivity)) b

#print axioms cells_fits
#print axioms cells_le
#print axioms cells_sum
#print axioms plane_bound
end Board
end ObliqueWilson.Time.Staple.Radius
