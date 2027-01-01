import RadiusNoiseFloor

/-! An explicit lower bound on the mean squared prediction error, uniform after multiplying the clover by max(1, β). -/
noncomputable section
open MeasureTheory YangMills.Wilson Finset
namespace ObliqueWilson.Time.Staple.Radius
open Fold Wave Information Response Shear
open Strip _root_.ObliqueWilson.Time.Staple.Binary
attribute [local instance] Response.countable Response.prob
variable {N : ℕ} [NeZero N] (β : ℝ) {f : Obs G N}

namespace Noise
open Overlap.Two Tangent Spatial.Spin Information.Junction

open Columns

def floorCost : ℝ := (1/3840)^2 / 100000000000

theorem strictly : 0 < floorCost := by unfold floorCost; positivity

def mark (N : ℕ) : Obs G N := tr (Tube.axisAt N 2) (clover N)

theorem cost (hn : 4 ≤ N) (bp : 0 ≤ β) {g : Obs G N} (free : Separate g) :
    floorCost ≤ (max 1 β)^2 * Q β (mark N - g) := by
  let x := mark N - g
  let L := max 1 β
  let Y := fun U => L * |x U|
  let μ := law G N β
  have a : 1 ≤ 100000000000 * μ.real {U | 1/3840 ≤ Y U} :=
    absolute β hn bp g.continuous.measurable free
  have i : Integrable (fun U => Y U ^ 2) μ :=
    ((continuous_const.mul x.continuous.abs).pow 2).integrable_of_hasCompactSupport
      (HasCompactSupport.of_compactSpace _)
  have h := mul_meas_ge_le_integral_of_nonneg
    (ae_of_all _ (fun U => sq_nonneg _)) i ((1/3840)^2)
  have k : μ.real {U | 1/3840 ≤ Y U} ≤ μ.real {U | (1/3840)^2 ≤ Y U ^ 2} :=
    measureReal_mono (fun _ h => pow_le_pow_left₀ (by norm_num : (0:ℝ) ≤ 1/3840) h 2)
  have e : (∫ U, Y U ^ 2 ∂μ) = (max 1 β)^2 * Q β x := by
    simp only [Y,mul_pow,sq_abs]
    rw [integral_const_mul]
    simp only [sq]
    rfl
  rw [e] at h
  unfold floorCost
  exact le_trans (by linarith only [a,k]) h

#print axioms strictly
#print axioms cost
end Noise
end ObliqueWilson.Time.Staple.Radius
