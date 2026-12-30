import WilsonSandwich

/-!
A weighted variance estimate. The multiplier may change in an update.
The right hand side charges its motion and retains a full copy of the
squared norm of the update of the product.
-/
noncomputable section
open YangMills.Wilson MeasureTheory Finset
namespace ObliqueWilson.Wave
open Fold
variable {G : GaugeModel} {N : ℕ} [NeZero N] [SecondCountableTopology G.Carrier]
  (d : Depth N) (ct : Continuous G.normalizedRealTrace) (β : ℝ)
namespace Orbit
variable (b : ℕ)

theorem move_point (g z : Obs G N) (U : Field G N) :
    let B := compress d ct β b 1
    2 * (z U * B g U)^2 ≤ B (z*z*(g*g)) U - 4*z U * B (z*(g*g)) U +
      4 * z U^2 * B (g*g) U + (B (z*g) U)^2 := by
  let B := compress d ct β b 1
  let s := z U
  let h := z*g - (2*s) • g
  have eq : h*h = z*z*(g*g) - (4*s) • (z*(g*g)) + (4*s^2) • (g*g) := by
    ext V
    simp only [h,ContinuousMap.mul_apply,ContinuousMap.sub_apply,ContinuousMap.add_apply,
      ContinuousMap.smul_apply,smul_eq_mul]
    ring
  have a : (B h * B h) U ≤ B (h*h) U := compress_sq d ct β b 1 h U
  rw [eq] at a
  simp only [h,map_add,map_sub,map_smul,ContinuousMap.mul_apply,ContinuousMap.add_apply,
    ContinuousMap.smul_apply,ContinuousMap.sub_apply,smul_eq_mul] at a
  dsimp only
  dsimp only [B,s] at a
  linarith only [a,sq_nonneg (compress d ct β b 1 (z*g) U - z U * compress d ct β b 1 g U)]

variable [IsProbabilityMeasure (law G N β)]

def shiftCost (z : Obs G N) : Obs G N :=
  let B := compress d ct β b 1
  z*z - (4:ℝ) • (z * B z) + (4:ℝ) • B (z*z)

private theorem transfer (x y z : Obs G N) :
    test (law G N β) x (compress d ct β b 1 (y*z)) =
      test (law G N β) z (y * compress d ct β b 1 x) := by
  rw [← compress_adj d ct β b 1]
  apply integral_congr_ae
  filter_upwards with U
  simp only [ContinuousMap.mul_apply]
  ring

theorem move (g z : Obs G N) :
    let μ := law G N β
    let B := compress d ct β b 1
    2 * test μ (z * B g) (z * B g) ≤
      test μ (g*g) (shiftCost d ct β b z) + test μ (B (z*g)) (B (z*g)) := by
  let μ := law G N β
  let B := compress d ct β b 1
  let X := z * B g
  let Y := B (z*g)
  let a := B (z*z*(g*g)) - (4:ℝ) • (z * B (z*(g*g))) +
    (4:ℝ) • (z*z * B (g*g)) + Y*Y
  have c : test μ X X = test μ 1 (X*X) := by
    change (∫ U, X U * X U ∂μ) = ∫ U, X U * X U * 1 ∂μ
    simp
  have k : 2 * test μ X X ≤ test μ 1 a := by
    rw [c,← smul_eq_mul,← map_smul]
    apply integral_mono (mul_int μ _ _) (mul_int μ _ _)
    intro U
    have h := move_point d ct β b g z U
    dsimp only at h
    change 2 * (z U * B g U * (z U * B g U)) * 1 ≤
      (B (z*z*(g*g)) U - 4 * (z U * B (z*(g*g)) U) +
       4 * (z U * z U * B (g*g) U) + Y U * Y U) * 1
    unfold Y B
    linarith only [h]
  have unit (u v : Obs G N) : test μ 1 (u*v) = test μ u v := by
    change (∫ U, u U * v U * 1 ∂μ) = ∫ U, v U * u U ∂μ
    simp only [mul_one]
    simp only [mul_comm]
  have first : test μ 1 (B (z*z*(g*g))) = test μ (g*g) (z*z) := by
    rw [transfer,compress_one,mul_one]
  have last : test μ (z*z) (B (g*g)) = test μ (g*g) (B (z*z)) := by
    rw [← compress_adj d ct β b 1,symmetry]
  refine k.trans (le_of_eq ?_)
  unfold a
  rw [map_add,map_add,map_sub,map_smul,map_smul,first,unit,unit,unit,
    transfer,last,shiftCost]
  simp only [μ,B,Y,map_add,map_sub,map_smul,smul_eq_mul]

#print axioms move_point
#print axioms move
end Orbit
end ObliqueWilson.Wave
