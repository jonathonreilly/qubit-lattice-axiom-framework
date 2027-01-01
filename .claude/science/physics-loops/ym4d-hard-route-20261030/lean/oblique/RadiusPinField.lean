import RadiusPinBessel

/-! Uniform positive lower bound for the ordinary covariance of all translates of the off-diagonal Wilson clover. Includes odd volumes of side at least five. -/
noncomputable section
open MeasureTheory YangMills.Wilson Finset
namespace ObliqueWilson.Time.Staple.Radius
open Fold Wave Information Response Shear
open Strip _root_.ObliqueWilson.Time.Staple.Binary
attribute [local instance] Response.countable Response.prob
variable {N : ℕ} [NeZero N] (β : ℝ) {f : Obs G N}

namespace Pin
open Overlap.Two Tangent Spatial.Spin Information.Junction Columns

open Tube

variable (c : Site N → ℝ)

theorem dirichlet :
    (∑ x, Q β (diff β x (Columns.expand c (clover N)))) ≤ 6586 * Q β (Columns.expand c (clover N)) :=
  energy_count β (fun x => diff β x (Columns.expand c (clover N))) (nearSet N)
    (fun _ _ h => orthogonal β h c) _ (fun x => own β x _) (by norm_num)
    (by exact_mod_cast radius_count (N:=N))

theorem sum_zero :
    (∫ U, (Columns.expand c (clover N)) U ∂law G N β) = 0 := by
  have w (x : Site N) : (∫ U, tr x (clover N) U ∂law G N β) = 0 :=
    (translate_int x ct β _).trans (Noise.mean_zero β)
  have i (x : Site N) (_ : x ∈ univ) :
      Integrable (fun U => c x * tr x (clover N) U) (law G N β) :=
    (c x • tr x (clover N)).continuous.integrable_of_hasCompactSupport
      (HasCompactSupport.of_compactSpace _)
  simp only [Columns.expand,ContinuousMap.sum_apply,ContinuousMap.smul_apply,smul_eq_mul]
  rw [integral_finsetSum _ i]
  simp only [integral_const_mul,w,mul_zero,sum_const_zero]

theorem spacetime_floor (hn : 5 ≤ N) (bp : 0 ≤ β) :
    Noise.floorCost/6586 * norm2 c ≤ (max 1 β)^2 * Q β (Columns.expand c (clover N)) := by
  have w := sum_le_sum (s:=univ) fun x _ => local_cost β c x hn bp
  rw [← mul_sum,← mul_sum,
    show ∑ x, Q β (diff β (x+axisAt N 1) (Columns.expand c (clover N))) =
        ∑ x, Q β (diff β x (Columns.expand c (clover N))) from
      Equiv.sum_comp (Equiv.addRight (axisAt N 1))
        (fun x => Q β (diff β x (Columns.expand c (clover N))))] at w
  unfold norm2
  linarith only [w,mul_le_mul_of_nonneg_left (dirichlet β c) (sq_nonneg (max 1 β))]

#print axioms dirichlet
#print axioms sum_zero
#print axioms spacetime_floor
end Pin
end ObliqueWilson.Time.Staple.Radius
