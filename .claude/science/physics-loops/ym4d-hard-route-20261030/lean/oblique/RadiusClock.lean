import RadiusDrop

/-! Use a pin twice as far as the test distance. The radial
bound leaves strict room for the passage to finite volume. -/
noncomputable section
open MeasureTheory YangMills.Wilson Finset
namespace ObliqueWilson.Time.Staple.Radius
open Fold Wave Information Response Columns Shear
open Strip _root_.ObliqueWilson.Time.Staple.Binary
attribute [local instance] Response.countable Response.prob
variable {N : ℕ} [NeZero N] (β : ℝ) {f : Obs G N}

namespace CloverPath
open Sweep

open Shear.Smear Shear.Probe Shear.Probe.LocalTime StressCharge Filter Topology
open Shear.Probe.LocalTime.Recovery Shear.Ward.Arm Shear.Ward.Arm.Distant
variable {α : Type*} [MeasurableSpace α] (p : FaceRay.Data α) (L : Mesh)

theorem tick (n k : ℕ) :
    lag L (Circle.localBlock L) n k =
      (L.Z n * L.β n)^2 * unitLag L n (k * Shear.Probe.step L n) := by
  let F := (L.Z n * L.β n) • Columns.expand (fun x => if x = 0 then 1 else 0)
    (clover (side L n))
  let t := k * Shear.Probe.step L n
  change Shear.Probe.pair (L.β n) (fun _ : Fin 1 => F) (fun _ : Fin 1 => F) (t+t) = _
  rw [Shear.Probe.pair,Fin.sum_univ_one,Fin.sum_univ_one]
  simp only [Fin.val_zero,add_zero]
  change V (L.β n) F (t+t) = _
  unfold F
  rw [at_origin,← two_mul,Shear.Ward.Arm.rescale]
  rfl

theorem twice (j : ℕ) (a : 0 < (p.u (R j)).V) :
    4 * (p.u (R (j+1))).V < (p.u (R j)).V := by
  have v := Shear.Smear.half p (R_pos (j+1))
  rw [R_succ,mul_div_cancel_left₀ _ (by norm_num : (2:ℝ) ≠ 0),mul_pow] at v
  rw [R_succ]
  apply lt_of_mul_lt_mul_left _ (pow_nonneg (R_pos j).le 4)
  linarith only [v,mul_pos (pow_pos (R_pos j) 4) a]

theorem pin (g : Tables p L (Circle.localBlock L)) (ok : Shear.Probe.LocalTime.Aligned L)
    (live : 0 < (p.u 1).V) (j : ℕ) (a : 0 < (p.u (R j)).V) :
    ∀ᶠ n in atTop, 4 * unitLag L n (2 * height L n j) < unitLag L n (height L n j) := by
  have e := (Recovery.normalize (still p) origin L _ (point_grids p L _ g)
    (by rwa [point_value p one_pos])).1
  have v := Recovery.dyadic p L _ g ok (Circle.reversal L) live
  filter_upwards [e,((v (j+1)).const_mul 4).eventually_lt (v j) (twice p j a)] with n pos h
  change 4 * (Recovery.scale p L _ n * mass L n (j+1)) <
    Recovery.scale p L _ n * mass L n j at h
  rw [mul_left_comm] at h
  have k := lt_of_mul_lt_mul_left h (div_pos live pos).le
  rw [scale_eq,scale_eq,mul_left_comm,show height L n (j+1) = 2 * height L n j by
    unfold Shear.Probe.height; rw [pow_succ',mul_assoc]] at k
  exact lt_of_mul_lt_mul_left k (by positivity)

#print axioms tick
#print axioms twice
#print axioms pin
end CloverPath
end ObliqueWilson.Time.Staple.Radius
