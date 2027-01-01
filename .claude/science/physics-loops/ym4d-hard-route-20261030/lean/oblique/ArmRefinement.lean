import ArmInflation

/-! Any positive reference gives a positive fraction at each
fixed finite dyadic lag. The fraction may be arbitrarily small
and depends on the lag. -/
noncomputable section
open MeasureTheory YangMills.Wilson Finset
namespace ObliqueWilson.Time.Shear.Ward
open Fold Wave Response Columns Information Information.Junction Overlap.Two
attribute [local instance] Response.countable Response.prob
namespace Arm
variable {N : ℕ} [NeZero N] (β : ℝ)

namespace Raw
open ObliqueWilson.Local
variable (D : Region N)

open Smear Probe Probe.LocalTime StressCharge Filter Topology
open Probe.LocalTime.Recovery
variable (L : Mesh)

def Diverging := Tendsto (fun n => factor (L.β n) (side L n)) atTop atTop

theorem large_side : Tendsto (fun n => (side L n:ℝ)) atTop atTop := by
  have u : Tendsto (side L) atTop atTop := by
    refine tendsto_atTop.2 fun m => ?_
    filter_upwards [room_all L m] with n h
    have v := h.2 m le_rfl
    have w : 2^m ≤ height L n m := Nat.le_mul_of_pos_right _ (by have := h.1; omega)
    have e := Nat.lt_two_pow_self (n:=m)
    unfold side
    omega
  exact tendsto_natCast_atTop_atTop.comp u

theorem divergent (coupling : ∀ᶠ n in atTop, 1 ≤ L.β n) : Diverging L := by
  refine tendsto_atTop.2 fun c => ?_
  filter_upwards [coupling,(large_side L).eventually_ge_atTop (76800*c),
    (large_side L).eventually_ge_atTop 1] with n hn b a
  have z := le_self_pow₀ a (by decide : (3:ℕ) ≠ 0)
  have x := le_mul_of_one_le_right (show 0 ≤ (side L n:ℝ)^3 by positivity) (one_le_pow₀ (n:=2) hn)
  unfold factor
  linarith only [b,z,x]

variable {α : Type*} [MeasurableSpace α] (p : FaceRay.Data α)
variable (g : Tables p L (Circle.localBlock L)) (ok : Probe.LocalTime.Aligned L)
  (live : 0 < (p.u 1).V)

include g ok live in
theorem fixed (j : ℕ) : ∃ δ : ℝ, 0 < δ ∧ ∀ᶠ n in atTop,
    0 < readings L n 0 ∧ δ * readings L n 0 < readings L n j := by
  have a := (Recovery.normalize (still p) origin L _ (point_grids p L _ g)
    (by rwa [point_value p one_pos])).1
  have nz : p.law.μ ≠ 0 := by
    intro z
    rw [p.heat _ one_pos,CurlRay.heat,z,integral_zero_measure] at live
    exact live.false
  have u := M_pos (atZero p) nz (R_pos j)
  rw [zero_value _ (R_pos j)] at u
  have e := Recovery.dyadic p L _ g ok (Circle.reversal L) live j
  refine ⟨((p.u (R j)).V/2)/(p.u 1).V,by positivity,?_⟩
  filter_upwards [a,e.eventually (lt_mem_nhds (half_lt_self u))] with n hn t
  have b : readings L n 0 = lag L (Circle.localBlock L) n 1 := by simp [readings]
  rw [b]
  refine ⟨hn,?_⟩
  unfold Recovery.scale at t
  rw [div_mul_eq_mul_div,lt_div_iff₀ hn] at t
  rw [div_mul_eq_mul_div,div_lt_iff₀ live,mul_comm (readings L n j)]
  exact t

#print axioms large_side
#print axioms divergent
#print axioms fixed
end Raw
end Arm
end ObliqueWilson.Time.Shear.Ward
