import RadiusExcludeSmall

/-! A one-link partition integral on SU(2). Use a finite rotation instead of differentiating Haar integrals. -/
noncomputable section
open MeasureTheory YangMills.Wilson Finset
namespace ObliqueWilson.Time.Staple.Radius
open Fold Wave Information Response Shear
open Strip _root_.ObliqueWilson.Time.Staple.Binary
attribute [local instance] Response.countable Response.prob
variable {N : ℕ} [NeZero N] (β : ℝ) {f : Obs G N}

namespace Line
open Overlap.Two Tube

def defect (t : G.Carrier) := 1 - G.normalizedRealTrace t
def oneWeight (b : ℝ) (t : G.Carrier) := Real.exp (-b * defect t)
def I (b : ℝ) := ∫ t, oneWeight b t ∂haar G

theorem haar_prob : IsProbabilityMeasure (haar G) := ⟨Measure.haarMeasure_self⟩
attribute [local instance] haar_prob

theorem scalar_bound (t : G.Carrier) : |G.normalizedRealTrace t| ≤ 1 :=
  su_bound 2 (by decide) t

theorem defect_bound (t : G.Carrier) : 0 ≤ defect t ∧ defect t ≤ 2 := by
  have h := abs_le.mp (scalar_bound t)
  unfold defect
  constructor <;> linarith

theorem oneWeight_cont : Continuous (oneWeight β) :=
  Real.continuous_exp.comp (continuous_const.mul (continuous_const.sub ct))

theorem finite_one {f : G.Carrier → ℝ} (c : Continuous f) : Integrable f (haar G) :=
  c.integrable_of_hasCompactSupport (HasCompactSupport.of_compactSpace _)

theorem pos_I : 0 < I β := by
  apply (integral_pos_iff_support_of_nonneg (fun _ => (Real.exp_pos _).le)
    (finite_one (oneWeight_cont β))).mpr
  change 0 < (haar G) (Function.support (oneWeight β))
  rw [show Function.support (oneWeight β) = Set.univ from
    Set.eq_univ_of_forall (fun _ => (Real.exp_pos _).ne'),measure_univ]
  exact zero_lt_one

theorem left_one (x : G.Carrier) :
    (∫ t, oneWeight β (x*t) ∂haar G) = I β := by
  have h : MeasurePreserving (x * ·) (haar G) (haar G) := by
    unfold haar
    exact measurePreserving_mul_left _ _
  rw [← integral_map h.measurable.aemeasurable (oneWeight_cont β).aestronglyMeasurable,h.map_eq]
  rfl

theorem square_side {x : ℝ} (h : 0 ≤ x) : x^2 ≤ 4 * Real.exp x := by
  have z := Real.add_one_le_exp (x/2)
  have y : x/2 ≤ Real.exp (x/2) := by linarith
  have w := pow_le_pow_left₀ (by positivity) y 2
  rw [sq (Real.exp _),← Real.exp_add,add_halves] at w
  linarith

theorem square_both (x : ℝ) : x^2 ≤ 4 * (Real.exp x + Real.exp (-x)) := by
  rcases le_total 0 x with h|h
  · linarith only [square_side h,Real.exp_pos (-x)]
  linarith only [square_side (neg_nonneg.mpr h),Real.exp_pos x]


#print axioms defect_bound
#print axioms oneWeight_cont
#print axioms pos_I
#print axioms left_one
#print axioms square_both
end Line
end ObliqueWilson.Time.Staple.Radius
