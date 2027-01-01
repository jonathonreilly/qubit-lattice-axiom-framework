import RadiusLinkPowers

/-! The Taylor partial sums can have either sign.
Use the exponential of the absolute coupling for domination. -/
noncomputable section
open MeasureTheory YangMills.Wilson Finset
namespace ObliqueWilson.Time.Staple.Radius
open Fold Wave Information Response Columns Shear
open Strip _root_.ObliqueWilson.Time.Staple.Binary
attribute [local instance] Response.countable Response.prob
variable {N : ℕ} [NeZero N] (β : ℝ) {f : Obs G N}

namespace LinkMirror
open Overlap.Two

open Filter Topology TraceApprox

theorem coeff_pos (bp : 0 ≤ β) (n : ℕ) : 0 ≤ coeff β n := by
  unfold coeff
  positivity

theorem bound_sum (bp : 0 ≤ β) (t y : ℝ) (n : ℕ) :
    ‖∑ i ∈ range n, coeff β i * t^i * y‖ ≤ Real.exp (β*|t|) * |y| := by
  have h := (exp_sum β |t|).mul_right |y|
  have a (i : ℕ) : 0 ≤ coeff β i * |t|^i * |y| :=
    mul_nonneg (mul_nonneg (coeff_pos β bp i) (by positivity)) (abs_nonneg _)
  refine (norm_sum_le _ _).trans ?_
  simp only [Real.norm_eq_abs,abs_mul,abs_pow,abs_of_nonneg (coeff_pos β bp _)]
  exact (h.summable.sum_le_tsum _ (fun i _ => a i)).trans_eq h.tsum_eq

variable {K H : Field G N → ℝ}

theorem exponential (bp : 0 ≤ β) (c : Continuous K) (d : Continuous H)
    (v : ∀ n : ℕ, 0 ≤ ∫ U, K U ^ n * H U ∂base G N) :
    0 ≤ ∫ U, Real.exp (β * K U) * H U ∂base G N := by
  let A := fun (i : ℕ) U => coeff β i * K U ^ i * H U
  let F := fun n U => ∑ i ∈ range n, A i U
  let Y := fun U => Real.exp (β*|K U|) * |H U|
  have cy : Continuous Y := (Real.continuous_exp.comp (continuous_const.mul c.abs)).mul d.abs
  have ca (i) : Continuous (A i) := (continuous_const.mul (c.pow i)).mul d
  have cf (n) : Continuous (F n) := continuous_finsetSum _ fun i _ => ca i
  apply ge_of_tendsto (tendsto_integral_of_dominated_convergence (F:=F) Y
    (fun n => (cf n).aestronglyMeasurable)
    (cy.integrable_of_hasCompactSupport (HasCompactSupport.of_compactSpace _))
    (fun n => .of_forall fun U => bound_sum β bp (K U) (H U) n)
    (.of_forall fun U => ((exp_sum β (K U)).mul_right (H U)).tendsto_sum_nat))
  filter_upwards with n
  unfold F
  rw [integral_finsetSum _ (fun i _ => (ca i).integrable_of_hasCompactSupport
    (HasCompactSupport.of_compactSpace _))]
  apply sum_nonneg
  intro i _
  simp only [A,mul_assoc,integral_const_mul]
  exact mul_nonneg (coeff_pos β bp i) (v i)

#print axioms bound_sum
#print axioms exponential
end LinkMirror
end ObliqueWilson.Time.Staple.Radius
