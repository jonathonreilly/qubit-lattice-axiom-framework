import RadiusWeighted

/-! Pay for large density ratios by a high moment.
The estimate is integrated against the full Wilson law
so no moment condition on a conditional law is needed. -/
noncomputable section
open MeasureTheory YangMills.Wilson Finset
namespace ObliqueWilson.Time.Staple.Radius
open Fold Wave Information Response Columns Shear
open Strip _root_.ObliqueWilson.Time.Staple.Binary
attribute [local instance] Response.countable Response.prob
variable {N : ℕ} [NeZero N] (β : ℝ) {f : Obs G N}

namespace Spatial
open Response.Screen
variable (p : Face N) (i : Move)

variable {R : ℝ} (k : ℕ) (rp : 0 < R)

include rp in
theorem clip {z y : ℝ} (p : 0 ≤ z) (l : 0 ≤ y) (h : y ≤ 4) :
    z*y ≤ R*y + 4/R^k * z^(k+1) := by
  rcases le_total z R with a|a
  · exact (mul_le_mul_of_nonneg_right a l).trans (le_add_of_nonneg_right (by positivity))
  have b : 4 ≤ 4/R^k*z^k := by
    rw [div_mul_eq_mul_div,le_div_iff₀ (by positivity)]
    exact mul_le_mul_of_nonneg_left (pow_le_pow_left₀ rp.le a _) (by norm_num)
  rw [pow_succ',← mul_assoc,mul_comm _ z,mul_assoc]
  exact (mul_le_mul_of_nonneg_left (h.trans b) p).trans (le_add_of_nonneg_left (by positivity))

theorem penalty (hn : 2 ≤ N) (h : Obs G N) (l : ∀ U, 0 ≤ h U) (m : ∀ U, h U ≤ 4)
    (r : 0 < R) :
    (∫ U, rel β p i U * h U ∂law G N β) ≤
      R * (∫ U, h U ∂law G N β) + 4/R^k * momentLimit (k+1) := by
  let μ := law G N β
  let z := rel β p i
  have a := (integrable μ h.continuous).const_mul R
  have b := (integrable μ (z.continuous.pow (k+1))).const_mul (4/R^k)
  have t := integral_mono (mul_int μ z h) (a.add b)
    (fun U => clip k r (rel_pos β p i U).le (l U) (m U))
  simp only [Pi.add_apply] at t
  rw [integral_add a b,integral_const_mul,integral_const_mul] at t
  exact t.trans (add_le_add le_rfl (mul_le_mul_of_nonneg_left
    (moments β p i hn (k+1)) (by positivity)))

variable (A : Region N) {v : Obs G N}

theorem limits (bd : ∀ U, |v U| ≤ 1) (U : Field G N) :
    0 ≤ (damped β p i A v * responseAt β p i A v) U ∧
      (damped β p i A v * responseAt β p i A v) U ≤ 4 := by
  let g := responseAt β p i A v
  have e : |g U| ≤ 2 := by
    apply Information.Junction.given_abs
    intro V
    exact (abs_sub _ _).trans ((add_le_add (bd V) (bd (rot β p i V))).trans (by norm_num))
  simp only [ContinuousMap.mul_apply,damped,ContinuousMap.coe_mk,div_mul_eq_mul_div,← sq]
  refine ⟨div_nonneg (sq_nonneg _) (den_pos β p i A U).le,?_⟩
  apply (div_le_iff₀ (den_pos β p i A U)).mpr
  change g U ^ 2 ≤ _
  nlinarith only [abs_le.mp e,density_nonneg β p i A U]

#print axioms clip
#print axioms penalty
#print axioms limits
end Spatial
end ObliqueWilson.Time.Staple.Radius
