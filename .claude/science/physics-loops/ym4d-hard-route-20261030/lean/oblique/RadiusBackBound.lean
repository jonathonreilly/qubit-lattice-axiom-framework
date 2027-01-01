import RadiusBackGrowth

/-! Use the same normalization at all couplings. The inverse distance estimate at a chosen earlier reading controls the product of reference distance and reference signal. -/
noncomputable section
open MeasureTheory YangMills.Wilson Finset
namespace ObliqueWilson.Time.Staple.Radius
open Fold Wave Information Response Shear
open Strip _root_.ObliqueWilson.Time.Staple.Binary
attribute [local instance] Response.countable Response.prob
variable {N : ℕ} [NeZero N] (β : ℝ) {f : Obs G N}

namespace Averages
open Drift

open Shear.Smear Shear.Probe Shear.Probe.LocalTime StressCharge Filter Topology
open Shear.Probe.LocalTime.Recovery Shear.Ward.Arm Shear.Ward.Arm.Distant
variable {α : Type*} [MeasurableSpace α] (p : FaceRay.Data α) (L : Mesh)


def sizeAt (n : ℕ) := max 1 (L.β n)
def ref (n : ℕ) := sizeAt L n ^ 2 * unitLag L n (step L n)

theorem size_pos (n : ℕ) : 0 < sizeAt L n :=
  one_pos.trans_le (le_max_left _ _)

theorem offset_bound {a : ℕ → ℕ} {t : ℝ} (ht : 0 < t) (h : Located L a t) :
    ∀ᶠ n in atTop, (a n:ℝ) * (sizeAt L n^2 * unitLag L n (a n)) ≤ 33177600 := by
  have z := L.fine.mul_const (2*(7:ℝ))
  rw [zero_mul] at z
  have f := fit L h ht
  unfold Located at h
  filter_upwards [f,z.eventually_lt h ht] with n hn b
  have u : (7:ℝ) < a n := lt_of_mul_lt_mul_left
    (lt_of_mul_lt_mul_left b (L.pos n).le) (by norm_num : (0:ℝ) ≤ 2)
  have w : 7 < a n := by exact_mod_cast u
  let Y := sizeAt L n • clover (side L n)
  have q : Columns.Q (L.β n) Y ≤ 4147200 := by
    unfold Y
    rw [Columns.scaleQ,sizeAt]
    rcases le_total 1 (L.β n) with c|c
    · rw [max_eq_right c]
      exact coupling_bound _ (B:=L.B n+1) rfl (L.bp n)
    rw [max_eq_left c,one_pow,one_mul]
    linarith only [Shear.moment (L.β n) (side L n)]
  have e : Y ∈ oddSlab := oddSlab.smul_mem _ Shear.odd
  have d := Shear.distance (L.β n) (B:=L.B n+1) rfl e
    (by omega : 8 ≤ 2*a n) (by omega)
  have v : 0 ≤ Columns.chi (L.β n) (L.B n+1) 2 Y :=
    div_nonneg (Columns.nonneg _ _) (Nat.cast_nonneg _)
  push_cast at d
  have r : V (L.β n) Y (2*a n) = sizeAt L n ^ 2 * unitLag L n (a n) := rescale _ _ _ _
  rw [← r]
  let m := V (L.β n) Y (2*a n)
  linarith only [v,d,q,mul_le_mul_of_nonneg_left (le_abs_self m) (Nat.cast_nonneg (α:=ℝ) (a n)),
    mul_nonneg (sub_nonneg.mpr u.le) (abs_nonneg m)]

#print axioms size_pos
#print axioms offset_bound
end Averages
end ObliqueWilson.Time.Staple.Radius
