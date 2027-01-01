import RadiusWilsonCoefficient

/-! Keep a single nonnegative integrated term of the reflection expansion. -/
noncomputable section
open MeasureTheory YangMills.Wilson Finset
namespace ObliqueWilson.Time.Staple.Radius
open Fold Wave Information Response Shear
open Strip _root_.ObliqueWilson.Time.Staple.Binary
attribute [local instance] Response.countable Response.prob
variable {N : ℕ} [NeZero N] (β : ℝ) {f : Obs G N}

namespace Seam
open LinkMirror Overlap.Two

open Filter Topology TraceApprox
variable {K H : Field G N → ℝ}

theorem retain (bp : 0 ≤ β) (c : Continuous K) (d : Continuous H)
    (v : ∀ n : ℕ, 0 ≤ ∫ U, K U ^ n * H U ∂base G N) (k : ℕ) :
    coeff β k * (∫ U, K U ^ k * H U ∂base G N) ≤
      ∫ U, Real.exp (β * K U) * H U ∂base G N := by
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
  filter_upwards [eventually_gt_atTop k] with n a
  unfold F
  rw [integral_finsetSum _ (fun i _ => (ca i).integrable_of_hasCompactSupport
    (HasCompactSupport.of_compactSpace _))]
  simp only [A,mul_assoc,integral_const_mul]
  exact single_le_sum (fun i _ => mul_nonneg (coeff_pos β bp i) (v i)) (mem_range.mpr a)

omit [NeZero N] in
theorem twice (U : Field G N) : J (J U) = U := by
  funext x j
  by_cases h : j = 2
  · subst j
    simp [at_link,flip_shift,flip_twice]
  simp [at_link,h,flip_twice]

#print axioms retain
#print axioms twice
end Seam
end ObliqueWilson.Time.Staple.Radius
