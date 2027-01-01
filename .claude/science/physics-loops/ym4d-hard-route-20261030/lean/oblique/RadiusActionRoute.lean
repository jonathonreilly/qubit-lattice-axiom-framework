import RadiusSiteTail

/-! Enumerate walks on the periodic lattice with a prescribed starting site. Count each origin only once even for walks that return. -/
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

abbrev Walk (k : ℕ) := Fin k → Fin 4 × Bool

def jump (N : ℕ) (e : Fin 4 × Bool) : Site N :=
  Pi.single e.1 (if e.2 then 1 else -1)

variable {k : ℕ} (x : Site N) (w : Walk k)
def visit (i : ℕ) :=
  x + ∑ j ∈ range i, if h : j < k then jump N (w ⟨j,h⟩) else 0

def track := (range (k+1)).image (visit x w)

omit [NeZero N] in
theorem visit_start : visit x w 0 = x := by simp [visit]

omit [NeZero N] in
theorem visit_next (i : Fin k) :
    visit x w (i.val+1) = visit x w i + jump N (w i) := by
  simp only [visit,sum_range_succ,dif_pos i.isLt,add_assoc]

omit [NeZero N] in
theorem visits_all (e : Set.InjOn (visit x w) ↑(range (k+1))) :
    (track x w).card = k+1 := by rw [track,card_image_of_injOn e,card_range]

theorem choices (k : ℕ) : (Fintype.card (Walk k) : ℝ) ≤ Real.exp (3*k) := by
  have z : (8:ℝ) ≤ Real.exp 3 := by
    have h := pow_le_pow_left₀ (by norm_num : (0:ℝ) ≤ 2)
      (by linarith only [Real.exp_one_gt_d9] : 2 ≤ Real.exp 1) 3
    rw [← Real.exp_nat_mul] at h
    norm_num at h
    exact h
  rw [mul_comm,Real.exp_nat_mul]
  simpa [Walk] using pow_le_pow_left₀ (by norm_num : (0:ℝ) ≤ 8) z k

def excess (m : ℕ) (r : ℝ) : Set (Field G N) :=
  {U | m ≤ (track x w).card ∧ 32 * (3500+r) * (track x w).card ≤ β * portion (track x w) U}

theorem track_tail (per : N = 2*B) (bp : 0 ≤ β) (side : β/2 ≤ 2^N)
    (m : ℕ) {r : ℝ} (rp : 0 ≤ r) :
    (law G N β).real (excess β x w m r) ≤ Real.exp (-r*m) := by
  by_cases e : m ≤ (track x w).card
  · exact (measureReal_mono (fun _ a => a.2)).trans
      ((joint_tail β (track x w) per bp side r).trans
        (Real.exp_le_exp.mpr (mul_le_mul_of_nonpos_left
          (Nat.cast_le.mpr e) (neg_nonpos.mpr rp))))
  simp [excess,e,(Real.exp_pos _).le]

#print axioms visit_start
#print axioms visit_next
#print axioms visits_all
#print axioms choices
#print axioms track_tail
end Board
end ObliqueWilson.Time.Staple.Radius
