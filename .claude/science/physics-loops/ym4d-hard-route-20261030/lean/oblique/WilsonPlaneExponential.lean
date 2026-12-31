import WilsonPlaneGram

/-! Combine the degree bounds before summing. The term linear
in the test coefficients retains one power of the trace. -/
noncomputable section
open Finset
namespace ObliqueWilson.Time.TraceApprox
open Overlap.Two Response

variable (β : ℝ) {ι : Type*} [Fintype ι] (x : ι → SU) (u : ι → ℝ)

def kernel (z y : SU) := Real.exp (β * inner z y)
def target (y : SU) := τ y * Real.exp (β * τ y)

def distance := Real.exp β + Real.exp β / β - 2 * (∑ i, u i * target β (x i)) +
  ∑ i, ∑ j, u i * u j * kernel β (x i) (x j)

theorem series_quad :
    HasSum (fun n => coeff β n * quad x u n)
      (∑ i, ∑ j, u i * u j * kernel β (x i) (x j)) := by
  simp only [quad,mul_sum]
  apply hasSum_sum
  intro i _
  apply hasSum_sum
  intro j _
  simp only [mul_left_comm (coeff β _) (u i * u j)]
  exact (exp_sum β (inner (x i) (x j))).mul_left _

variable (bp : 0 < β)
include bp

theorem series_scalar :
    HasSum (fun n => coeff β n * slope β n * scalar x u n)
      (∑ i, u i * target β (x i)) := by
  simp only [scalar,mul_sum]
  apply hasSum_sum
  intro i _
  simp only [mul_left_comm (coeff β _ * slope β _) (u i)]
  exact (first_sum β bp (τ (x i))).mul_left _

theorem nonnegative : 0 ≤ distance β x u := by
  have a := ((second_sum β bp).sub ((series_scalar β x u bp).mul_left 2)).add
    (series_quad β x u)
  apply HasSum.nonneg _ a
  intro n
  have p : 0 ≤ coeff β n := by unfold coeff; positivity
  have k := diagonal x u n
  have s := sq_nonneg (slope β n - scalar x u n)
  linarith only [mul_le_mul_of_nonneg_left k p,mul_nonneg p s]

#print axioms series_quad
#print axioms series_scalar
#print axioms nonnegative
end ObliqueWilson.Time.TraceApprox
