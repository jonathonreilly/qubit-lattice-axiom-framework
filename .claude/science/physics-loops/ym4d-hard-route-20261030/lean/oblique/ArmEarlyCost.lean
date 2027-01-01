import ArmForced

/-! Uniform in the bare coupling, for a single clover. The
time factor is in lattice units. -/
noncomputable section
open MeasureTheory YangMills.Wilson Finset
namespace ObliqueWilson.Time.Shear.Ward
open Fold Wave Response Columns Information Information.Junction Overlap.Two
attribute [local instance] Response.countable Response.prob
namespace Arm
variable {N : ℕ} [NeZero N] (β : ℝ)

open Smear Probe Probe.LocalTime StressCharge Filter Topology
open Probe.LocalTime.Recovery
variable (L : Mesh)

open Earlier

theorem point_bound {B t : ℕ} (per : N = 2*B) (bp : 0 ≤ β) (ht : 14 ≤ t) (fit : t ≤ B) :
    (t:ℝ) * V β (stress β N) t ≤ 5374781568 := by
  let c := fun x : Site N => if x = 0 then (1:ℝ) else 0
  have h : Ward.spatial c := by
    intro x hx
    by_cases e : x = 0
    · simp [e]
    exact (hx (if_neg e)).elim
  have u := slice_distance β per bp h (show 8 ≤ t by omega) fit
  have a : norm2 c = 1 := by simp [norm2,c,ite_pow]
  rw [a,mul_one,show Columns.expand c (clover N) = clover N from at_origin _] at u
  have d : 14 ≤ (t:ℝ) := by exact_mod_cast ht
  rw [stress,rescale]
  have w := mul_le_mul_of_nonneg_left (le_abs_self (V β (clover N) t))
    (by positivity : 0 ≤ t*β^2)
  have e := mul_le_mul_of_nonneg_right (show (t:ℝ) ≤ 2*((t:ℝ)-7) by linarith)
    (mul_nonneg (sq_nonneg β) (abs_nonneg (V β (clover N) t)))
  linarith only [u,w,e]

theorem early_cost (k : ℕ) : ∀ᶠ n in atTop,
    (L.t n (tick k):ℝ) * early L (Circle.localBlock L) n k ≤ 5374781568 * L.Z n ^ 2 := by
  filter_upwards [L.fits _ (Earlier.tick_pos k)] with n h
  let U := (L.Z n * L.β n) • Columns.expand (fun x => if x = 0 then 1 else 0)
    (clover (side L n))
  let t := L.t n (tick k)
  change (t:ℝ)*Probe.pair (L.β n) (fun _ : Fin 1 => U) (fun _ : Fin 1 => U) t ≤ _
  rw [Probe.pair,Fin.sum_univ_one,Fin.sum_univ_one]
  simp only [Fin.val_zero,add_zero]
  change (t:ℝ)*V (L.β n) U t ≤ _
  rw [show U = L.Z n • stress (L.β n) (side L n) by unfold U stress; rw [at_origin,mul_smul],
    rescale,mul_left_comm]
  exact (mul_le_mul_of_nonneg_left (point_bound (L.β n) (N:=side L n)
    rfl (L.bp n) h.1 h.2) (sq_nonneg (L.Z n))).trans_eq (mul_comm _ _)

#print axioms point_bound
#print axioms early_cost
end Arm
end ObliqueWilson.Time.Shear.Ward
