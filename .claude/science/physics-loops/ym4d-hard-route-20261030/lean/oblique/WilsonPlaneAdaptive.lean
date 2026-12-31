import WilsonPlaneCurrent

/-! Balance the physical radius and the squared error at a given
amplitude. M is the inverse spacing in lattice units. -/
noncomputable section
open MeasureTheory YangMills.Wilson Finset
namespace ObliqueWilson.Time.Tangent
open Fold Wave Information Information.Junction Information.Patch Overlap.Two
open Response
attribute [local instance] Response.countable Response.prob
open Filter

def ratio (M β w : ℝ) := Real.sqrt (β*w^4/M)
def width (M β w : ℝ) := 3 + ⌈M * ratio M β w⌉₊
def reach (M β w : ℝ) := 2*width M β w+3

variable (M β w : ℝ) (h : 0 < M) (bp : 1 ≤ β)

theorem wide : 3 ≤ width M β w := Nat.le_add_right _ _

include h in
theorem reach_le :
    (reach M β w : ℝ)/M ≤ 2 * ratio M β w + 11/M := by
  have a := Nat.ceil_lt_add_one (mul_nonneg h.le (show 0 ≤ ratio M β w from Real.sqrt_nonneg _))
  unfold reach width
  push_cast
  apply (div_le_iff₀ h).mpr
  rw [add_mul,div_mul_cancel₀ _ h.ne']
  linarith only [a]

include h bp in
theorem ratio_le :
    β*w^4/(width M β w:ℝ) ≤ ratio M β w := by
  let x := ratio M β w
  have b : 0 < β := by linarith
  have p : 0 < (width M β w:ℝ) := by
    exact_mod_cast (lt_of_lt_of_le (by decide : 0 < 3) (wide M β w))
  have c : M*x ≤ (width M β w:ℝ) := by
    unfold width
    push_cast
    linarith only [Nat.le_ceil (M*x)]
  have d : x^2 = β*w^4/M := Real.sq_sqrt (by positivity)
  apply (div_le_iff₀ p).mpr
  calc
    β*w^4 = x * (M*x) := by rw [show x*(M*x) = x^2*M by ring,d,div_mul_cancel₀ _ h.ne']
    _ ≤ _ := mul_le_mul_of_nonneg_left c (Real.sqrt_nonneg _)

#print axioms wide
#print axioms reach_le
#print axioms ratio_le
end ObliqueWilson.Time.Tangent
