import RadiusMask

/-! Averaging the deterministic translations bounds the mean
square error of discarding the selected sites. No lower bound
on a marginal density is used here. -/
noncomputable section
open MeasureTheory YangMills.Wilson Finset
namespace ObliqueWilson.Time.Staple.Radius
open Fold Wave Information Response Columns Shear
open Strip _root_.ObliqueWilson.Time.Staple.Binary
attribute [local instance] Response.countable Response.prob
variable {N : ℕ} [NeZero N] (β : ℝ) {f : Obs G N}

namespace Spatial
open Response.Screen
open Sweep

namespace Links
open Overlap.Two
variable {a j : ℕ} {v : Obs G N}

variable (D : Finset (Site N)) (v : Obs G N)

theorem jensen (f : Field G N → Field G N → ℝ)
    (cf : Continuous (Function.uncurry f)) (g : Obs G N)
    (e : ∀ U, (∫ X, f U X ∂base G N) = g U) {c : ℝ}
    (b : ∀ X, (∫ U, f U X * f U X ∂law G N β) ≤ c) : Q β g ≤ c := by
  let μ := law G N β
  let ν := base G N
  have t := integrable (μ.prod ν) (cf.mul cf)
  have m (U : Field G N) : g U * g U ≤ ∫ X, f U X * f U X ∂ν := by
    have h : Continuous (f U) := cf.comp (continuous_const.prodMk continuous_id)
    have p := integral_mono (((integrable ν h).const_mul (2*g U)).sub' (integrable_const (g U*g U)))
      (integrable ν (h.mul h)) (fun X => show 2*g U*f U X - g U*g U ≤ f U X * f U X by
        linarith only [sq_nonneg (f U X-g U)])
    rw [integral_sub ((integrable ν h).const_mul _) (integrable_const _),
      integral_const_mul,e U,integral_const,probReal_univ,one_smul] at p
    simp only [Pi.mul_apply] at p
    linarith only [p]
  have u := integral_mono (mul_int μ g g) t.integral_prod_left m
  change _ ≤ ∫ U, ∫ X, f U X * f U X ∂ν ∂μ at u
  rw [integral_integral_swap t] at u
  have a := u.trans (integral_mono t.integral_prod_right (integrable_const c) b)
  rw [integral_const,probReal_univ,one_smul] at a
  exact a

theorem average {c : ℝ} (b : ∀ R, onSet D R → cost β v R ≤ c) :
    Q β (v - avg D v) ≤ c := by
  refine jensen β (fun U X => v U - v (mask D X * U))
    ((v.continuous.comp continuous_fst).sub
      (v.continuous.comp (((mask_cont D).comp continuous_snd).mul continuous_fst))) _
    ?_ (fun X => b _ (supported D X))
  intro U
  have h : Continuous (fun X => v (mask D X*U)) :=
    v.continuous.comp ((mask_cont D).mul continuous_const)
  rw [integral_sub (integrable_const _) (integrable _ h),integral_const,probReal_univ,one_smul]
  rfl

#print axioms jensen
#print axioms average
end Links
end Spatial
end ObliqueWilson.Time.Staple.Radius
