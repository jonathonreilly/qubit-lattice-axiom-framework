import StapleWalls
import ArmTimeRadius

/-! Predicting on a single later plane. Both planes of the
earlier cut separate the observable from that plane. -/
noncomputable section
open MeasureTheory YangMills.Wilson Finset
namespace ObliqueWilson.Time.Staple
open Fold Wave Information Response Columns Shear
attribute [local instance] Response.countable Response.prob
variable {N : ℕ} [NeZero N] (β : ℝ) {f : Obs G N}
open Shear.Ward.Arm.Mixing

def plane (N : ℕ) [NeZero N] (d : ℕ) := times N (· = d)

theorem on_plane (x : Site N) (d : ℕ) :
    (plane N d).has x ↔ (x 2).val = d := at_time _ _

variable {B r t : ℕ} (per : N = 2*B) (lo : 4 ≤ r) (rt : r ≤ t) (room : 2*t ≤ B)
  (h : f ∈ oddSlab) (small : |β| ≤ 1/64000)

include per lo rt room h small in
theorem near_bound :
    Q β ((plane N t).given ct β f) ≤ rate (t-r)^2 * V β f (2*r) := by
  have hi : r+4 ≤ B := by omega
  let L := slab per lo hi
  have l : L.a = r := rfl
  have u : L.b = B+r := rfl
  have incl : (plane N t).sub L.closed := by
    intro i e
    rw [on_plane] at e
    rw [L.in_closed]
    omega
  let A := both L
  let g := A.given ct β f
  have z : (∫ U, g U ∂law G N β) = 0 := by
    have a := Shear.Ward.Arm.Mixing.centered β h 0
    rw [slide_zero] at a
    exact (A.mean ct β f).trans a
  have left (i) (a : A.has i) : L.depth.r i ≤ 3 :=
    ((L.wall i).mpr ((at_both L i).mp a)).le
  have right (i) (a : (plane N t).has i) : (t-r)+3 ≤ L.depth.r i := by
    rw [on_plane] at a
    change _ ≤ L.level _
    unfold Slab.level
    split_ifs <;> omega
  refine (through β _ (behind per lo hi h) _ incl).trans ?_
  rw [← walls β per lo hi h,← Nat.add_sub_cancel (t-r) 3]
  exact centered_strip ct β (su_bound 2 (by decide)) small L.depth left right
    (project_kept _ _ _ _ _) z

#print axioms near_bound
end ObliqueWilson.Time.Staple
