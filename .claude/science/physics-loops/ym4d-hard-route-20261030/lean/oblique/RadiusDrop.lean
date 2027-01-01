import RadiusShortfall
import StapleLags

/-! A fixed relative drop at a late dyadic time would propagate
back to every earlier physical tick by reflection positivity. -/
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

theorem before (q : ℝ) (pos : 0 < q) (lt : q < 1)
    (fail : ¬ OneLag L (Circle.localBlock L)) :
    ∀ᶠ j : ℕ in atTop, ∀ᶠ n in atTop,
      lag L (Circle.localBlock L) n 1 < R j^10 * mass L n j ∧
      q * lag L (Circle.localBlock L) n (2^j-1) < mass L n j := by
  have e : ∀ᶠ j : ℕ in atTop, ∀ᶠ n in atTop,
      lag L (Circle.localBlock L) n 1 < R j^10 * mass L n j := by
    unfold OneLag at fail
    push Not at fail
    simpa only [one_mul,mass] using fail 1
  filter_upwards [e,Strip.late pos lt,eventually_ge_atTop 1] with j high low hj
  let X := Circle.localBlock L
  let m := (2:ℕ)^j-1
  have w : 2 ≤ (2:ℕ)^j := by simpa using
    (Nat.pow_le_pow_right (show 0 < 2 by decide) hj)
  have a : m+1 = 2^j := Nat.sub_add_cancel (by omega)
  filter_upwards [high,safe L,fits_lag L X m,Shear.Probe.positive L X 0] with n d s f nn
  refine ⟨d,lt_of_not_ge fun h => d.not_ge ?_⟩
  have g : lag L X n (m+1) ≤ q * lag L X n m := by rw [a]; exact h
  have b := Shear.Probe.chain L X s pos (le_refl (lag L X n 1)) f (Or.inl g)
    (k:=m) (by omega) le_rfl
  have c := g.trans (mul_le_mul_of_nonneg_left b pos.le)
  rw [← mul_assoc,← pow_succ',Nat.sub_add_cancel (show 1 ≤ m by omega),a] at c
  have y : 0 ≤ lag L X n 1 := by simpa only [← at_scale,pow_zero] using nn
  have z := mul_le_mul_of_nonneg_left c (pow_nonneg (R_pos j).le 10)
  exact z.trans (by rw [← mul_assoc]; exact mul_le_of_le_one_left y low)

#print axioms before
end CloverPath
end ObliqueWilson.Time.Staple.Radius
