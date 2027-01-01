import ArmFinalEntry
import ArmSlice

/-! Necessary extent of the corrections. For every distance
between four and the reference height, the sum indexed on a
corresponding pair of planes must have substantial second moment. -/
noncomputable section
open MeasureTheory YangMills.Wilson Finset
namespace ObliqueWilson.Time.Shear.Ward
open Fold Wave Response Columns Information Information.Junction Overlap.Two
attribute [local instance] Response.countable Response.prob
namespace Arm
variable {N : ℕ} [NeZero N] (β : ℝ)

open Smear Probe Probe.LocalTime StressCharge Filter
open Probe.LocalTime.Recovery
variable (L : Mesh)

def center (n : ℕ) (d : ℕ) : Obs G (side L n) :=
  L.Z n • tr (Time.point 5) (slide 2 d (stress (L.β n) (side L n)))

def shiftCut (n j r : ℕ) : Site (side L n) :=
  Pi.single 2 ((height L n j : ZMod (side L n)) - (r:ZMod (side L n)))

theorem displace (n j r : ℕ) :
    tr (shiftCut L n j r) (center L n r) = placedStress L n j := by
  rw [center,placedStress,map_smul]
  have a (f : Obs G (side L n)) :
      tr (shiftCut L n j r) (tr (Time.point 5) f) =
        tr (Time.point 5) (tr (shiftCut L n j r) f) := by
    rw [← tr_add,← tr_add,add_comm]
  rw [a,shiftCut]
  change _ • tr _ (slide 2 _ (slide 2 _ _)) = _
  rw [← slide_add,sub_add_cancel]

theorem shift_fixed (n j r : ℕ) :
    Fold.mirror (shiftCut L n j r) = shiftCut L n j r := by
  funext i
  have a : Fold.axis i = 2 ↔ i = 2 := by
    change Fold.axis i = Fold.axis 2 ↔ _
    exact Fold.axis.injective.eq_iff
  simp [Fold.mirror,shiftCut,Pi.single_apply,a]

variable {m n : ℕ} (room : Ready L (m+1) n) (A : Slab (side L n)) (l : A.a = 5)
  (op : A.opposed)
include room l op

theorem nearer {r : ℕ} (lo : 4 ≤ r) (hi : r ≤ step L n) :
    readings L n 0 ≤ Q (L.β n) ((Information.both A).given ct (L.β n) (center L n r)) := by
  have e : height L n 0 = step L n := by simp [Probe.height]
  have t := room.2 0 (Nat.zero_le _)
  rw [e] at t
  rw [readings,sample_eq,bare,e,center,map_smul,scaleQ,
    gram_eq _ (B:=L.B n+1) rfl lo (by omega) (stress_odd _).1 A l op,
    gram_stress,← two_mul]
  exact mul_le_mul_of_nonneg_left (Smear.time_mono _ (B:=L.B n+1) rfl _
    (stress_odd _) lo hi (by omega)) (sq_nonneg _)

theorem extent (v : Site (side L n) → Obs G (side L n))
    (c : Centered (L.β n) (Information.both A) v)
    (small : Q (L.β n) (placedStress L n m - ∑ x, v x) ≤ 3/4 * readings L n 0)
    {r : ℕ} (lo : 4 ≤ r) (hi : r ≤ step L n) :
    readings L n 0 ≤ 64 * Q (L.β n) (onCut (Information.both A) (shiftCut L n m r) v) := by
  let D := Information.both A
  let g := D.given ct (L.β n) (center L n r)
  let z := shiftCut L n m r
  have k : D.reads g := project_kept _ _ _ _ _
  have b : Q (L.β n) (tr z g) = Q (L.β n) g := Columns.invariant _ _ _ _
  have t : readings L n 0 ≤ Q (L.β n) (tr z g) :=
    (nearer L room A l op lo hi).trans_eq b.symm
  have a : bil (L.β n) (tr z g) (placedStress L n m) = Q (L.β n) (tr z g) := by
    rw [b,← displace L n m r,Columns.invariant]
    exact pair_project ct _ D g k (center L n r)
  exact t.trans (required (L.β n) D z k (shift_fixed L n m r) a c
    (small.trans (mul_le_mul_of_nonneg_left t (by norm_num))))

#print axioms displace
#print axioms shift_fixed
#print axioms nearer
#print axioms extent
end Arm
end ObliqueWilson.Time.Shear.Ward
