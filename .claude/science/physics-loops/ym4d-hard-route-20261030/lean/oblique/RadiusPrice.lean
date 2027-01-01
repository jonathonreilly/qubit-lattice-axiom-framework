import RadiusLimit

/-! Under matching with polynomial visibility the explicit
coefficient from the whole-plane Haar bound escapes every
constant. This concerns that bound only. -/
noncomputable section
open MeasureTheory YangMills.Wilson Finset
namespace ObliqueWilson.Time.Staple.Radius
open Fold Wave Information Response Columns Shear
open Strip _root_.ObliqueWilson.Time.Staple.Binary
attribute [local instance] Response.countable Response.prob
variable {N : ℕ} [NeZero N] (β : ℝ) {f : Obs G N}

namespace Sweep
variable {a b s i j : ℕ}

open Shear.Smear Shear.Probe Shear.Probe.LocalTime StressCharge Filter Topology
open Shear.Probe.LocalTime.Recovery Shear.Ward.Arm Shear.Ward.Arm.Distant
variable {α : Type*} [MeasurableSpace α] (p : FaceRay.Data α) (L : Mesh)

theorem cost (hs : 0 < s) (sz : s ≤ N) (large : 1/64000 ≤ |β|) :
    (N:ℝ)/400 ≤ price β N s := by
  have n : (1:ℝ) ≤ N := by exact_mod_cast Nat.one_le_iff_ne_zero.mpr (NeZero.ne N)
  have a : (s:ℝ) ≤ N := by exact_mod_cast sz
  have b := mul_le_mul_of_nonneg_right large (by positivity : 0 ≤ (N:ℝ)^3)
  have c := mul_le_mul_of_nonneg_left n (sq_nonneg (N:ℝ))
  rw [price,fraction,Real.exp_neg,inv_inv,le_div_iff₀ (by positivity : 0 < (s:ℝ))]
  apply le_trans _ (Real.add_one_le_exp _)
  linarith only [b,c,mul_le_mul_of_nonneg_left a (Nat.cast_nonneg (α:=ℝ) N)]

variable (g : Tables p L (Circle.localBlock L)) (ok : Shear.Probe.LocalTime.Aligned L)
    (live : 0 < (p.u 1).V) (vis : Binary.visible L)
include g ok live vis

theorem large :
    ∀ᶠ n in atTop, 1/64000 < |L.β n| := by
  obtain ⟨d,v⟩ := vis
  have t := (tendsto_pow_const_mul_const_pow_of_lt_one d
    (by norm_num : (0:ℝ) ≤ 1/2) (by norm_num)).comp (Mixing.long L)
  filter_upwards [tiny L p g ok live 1,room_mul L 1,v,t.eventually (gt_mem_nhds one_pos)]
    with n h k a b
  apply lt_of_not_ge
  intro small
  rw [one_mul] at k
  have c := h small
  rw [one_mul] at c
  change (Shear.Probe.step L n:ℝ)^d * (1/2:ℝ)^Shear.Probe.step L n < 1 at b
  rw [one_div,inv_pow,← div_eq_mul_inv,div_lt_one (by positivity)] at b
  have w := b.le.trans (pow_le_pow_right₀ (by norm_num : (1:ℝ) ≤ 2) k)
  have y := pos_of_mul_pos_right (zero_lt_one.trans_le a) (pow_nonneg (Nat.cast_nonneg _) d)
  exact c.not_ge (a.trans (mul_le_mul_of_nonneg_right w y.le))

theorem escapes :
    Tendsto (fun n => price (L.β n) (side L n) (Shear.Probe.step L n)) atTop atTop := by
  have u : Tendsto (fun n => (Shear.Probe.step L n:ℝ)) atTop atTop :=
    tendsto_natCast_atTop_atTop.comp (Mixing.long L)
  refine tendsto_atTop.2 fun x => ?_
  filter_upwards [large p L g ok live vis,room_mul L 1,safe L,u.eventually_ge_atTop (x*400)]
    with n h k s d
  have m : Shear.Probe.step L n ≤ side L n := by unfold side; omega
  refine le_trans ?_ (cost (L.β n) (by omega) m h.le)
  exact (le_div_iff₀ (by norm_num : (0:ℝ) < 400)).mpr (d.trans (by exact_mod_cast m))

#print axioms cost
#print axioms large
#print axioms escapes
end Sweep
end ObliqueWilson.Time.Staple.Radius
