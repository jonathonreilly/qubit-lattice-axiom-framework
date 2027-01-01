import RadiusMeetingEdge

/-! The native clock and the even reference used by the heat recovery have asymptotically identical normalizations. The comparison holds even if the raw reference tends to zero. -/
noncomputable section
open MeasureTheory YangMills.Wilson Finset
namespace ObliqueWilson.Time.Staple.Radius
open Fold Wave Information Response Shear
open Strip _root_.ObliqueWilson.Time.Staple.Binary
attribute [local instance] Response.countable Response.prob
variable {N : ℕ} [NeZero N] (β : ℝ) {f : Obs G N}

namespace Channel
open Shear.Smear Shear.Probe Shear.Probe.LocalTime Filter Topology
variable (L : Mesh)

open StressCharge Real
variable {α : Type*} [MeasurableSpace α] (p : FaceRay.Data α)

open Averages
variable (g : Averages.Local p L) (v : 0 < (p.u 1).V)
include g v

theorem common_unit :
    Tendsto (fun n => (p.u 1).V / unitLag L n (step L n) * unit L n)
      atTop (𝓝 (p.u 1).V) := by
  obtain ⟨w,c,d,nn,_,a,b,e⟩ := g
  have t : Tendsto (fun n => w n * unit L n) atTop (𝓝 (p.u 1).V) :=
    point_limit p L nn e one_pos a b (clock L one_pos)
  have q : AtTime L (fun n => 2*step L n) 1 := by
    simpa only [AtTime,Nat.cast_mul,Nat.cast_ofNat,Drift.Located] using Drift.anchor L
  have z : Tendsto (fun n => w n * unitLag L n (step L n)) atTop (𝓝 (p.u 1).V) :=
    point_limit p L nn e one_pos a b q
  have h := (t.div z v.ne').const_mul (p.u 1).V
  rw [div_self v.ne',mul_one] at h
  apply h.congr'
  filter_upwards [z.eventually (lt_mem_nhds v)] with n r
  have u : w n ≠ 0 := left_ne_zero_of_mul r.ne'
  rw [Pi.div_apply,mul_div_mul_left _ _ u]
  ring

theorem native_live : ∀ᶠ n in atTop, 0 < unit L n := by
  filter_upwards [(common_unit L p g v).eventually (lt_mem_nhds v),raw_live p L g v]
    with n a b
  exact pos_of_mul_pos_right a (div_pos v b).le

theorem native_dyadic (j : ℕ) :
    Tendsto (fun n => (p.u 1).V * value L n (2*height L n j))
      atTop (𝓝 (p.u (R j)).V) := by
  have h := ((raw_dyadic p L g v j).div (common_unit L p g v) v.ne').const_mul (p.u 1).V
  rw [← mul_div_assoc,mul_comm (p.u 1).V,mul_div_cancel_right₀ _ v.ne'] at h
  apply h.congr'
  filter_upwards [raw_live p L g v] with n a
  rw [Pi.div_apply,mul_div_mul_left _ _ (div_pos v a).ne',value,div_eq_inv_mul]
  rfl

#print axioms common_unit
#print axioms native_live
#print axioms native_dyadic
end Channel
end ObliqueWilson.Time.Staple.Radius
