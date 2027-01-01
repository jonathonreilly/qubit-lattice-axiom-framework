import RadiusSiteBill

/-! Rotate a selected axis into time and use one reflected cell for the full energy at an origin. -/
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

variable (j : Fin 4) (x : Site N) (c : ℝ)
def sitesAt (N : ℕ) [NeZero N] (j : Fin 4) := box N (univ.erase j)

theorem zero_plane (e : x ∈ sitesAt N j) : x j = 0 :=
  mem_box.mp e _ (notMem_erase _ _)

theorem plane_sum (u : Site N → ℝ) :
    ∑ t : ZMod N, ∑ y ∈ sitesAt N j, u (Pi.single j t + y) = ∑ y, u y := by
  rw [sitesAt,box_step (notMem_erase _ _),insert_erase (mem_univ _),box_full]

def siteCell : SumField N :=
  cells univ (fun i => renamed j (located x i)) c

theorem site_fits (per : N = 2*B) (e : x ∈ sitesAt N j) :
    Fits B (siteCell j x c) := by
  apply cells_fits _ _ _ per
  intro i _
  simp [renamed,located,Columns.site,zero_plane j x e]

omit [NeZero N] in
theorem local_shift (t : ZMod N) (U : Field G N) :
    ∑ i, tile (renamed j (located x i)) t U = localAction (Pi.single j t+x) (field j U) := by
  simp only [turn_tile]
  rfl

omit [NeZero N] in
theorem site_le (cp : 0 ≤ c) (t : ZMod N) (U : Field G N) :
    c * localAction (Pi.single j t+x) (field j U) ≤ siteCell j x c t U := by
  rw [← local_shift]
  apply mul_le_mul_of_nonneg_left _ cp
  apply sum_le_sum
  intro i _
  exact le_add_of_nonneg_right (Line.pos_face _ _)

theorem site_sum (U : Field G N) :
    ∑ t, siteCell j x c t U =
      ∑ t : ZMod N, 2*c * localAction (Pi.single j t+x) (field j U) := by
  unfold siteCell
  rw [cells_sum,← mul_sum]
  simp only [local_shift]

#print axioms zero_plane
#print axioms plane_sum
#print axioms site_fits
#print axioms local_shift
#print axioms site_le
#print axioms site_sum
end Board
end ObliqueWilson.Time.Staple.Radius
