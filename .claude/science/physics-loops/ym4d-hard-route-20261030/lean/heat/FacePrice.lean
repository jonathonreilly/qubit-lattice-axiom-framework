import FaceLink

/-!
Uniform control of the local Wilson action from a pair of bounds
on the partition integral. The gauge tree and temporal chain
integrations giving those bounds are outside this file.
-/
noncomputable section
open MeasureTheory Real
namespace FacePrice

/-- At most 3*L^3+1 link integrals are lost. Here b is log beta. -/
theorem volume (L b C low high : ℝ) (hl : 1 ≤ L) (side : b ≤ L)
    (tree : -C*L^4 - 3/2*(3*L^4+1)*b ≤ low)
    (chains : high ≤ C*L^4 - 3/2*(3*L^4-3*L^3)*b) :
    high - low ≤ (2*C+6)*L^4 := by
  have e : L ≤ L^4 := by simpa using pow_le_pow_right₀ hl (by decide : 1 ≤ 4)
  have s : L^3 * b ≤ L^3 * L := mul_le_mul_of_nonneg_left side
    (pow_nonneg (show 0 ≤ L by linarith) 3)
  linarith only [tree, chains, side, e, s]

variable {Ω : Type*} [MeasurableSpace Ω] (μ : Measure Ω)

theorem entropy (S : Ω → ℝ) (β B : ℝ)
    (iw : Integrable (fun x => exp (-β*S x)) μ)
    (iu : Integrable (fun x => exp (-β*S x/2)) μ)
    (isw : Integrable (fun x => S x * exp (-β*S x)) μ)
    (ratio : (∫ x, exp (-β*S x/2) ∂μ) ≤ exp B * ∫ x, exp (-β*S x) ∂μ) :
    β/2 * (∫ x, S x * exp (-β*S x) ∂μ) ≤ B * ∫ x, exp (-β*S x) ∂μ := by
  have bound (x : Ω) : β/2 * (S x * exp (-β*S x)) + (1-B)*exp (-β*S x)
      ≤ exp (-B)*exp (-β*S x/2) := by
    calc
      _ = (β*S x/2-B+1)*exp (-β*S x) := by ring
      _ ≤ exp (β*S x/2-B)*exp (-β*S x) :=
        mul_le_mul_of_nonneg_right (add_one_le_exp _) (exp_pos _).le
      _ = _ := by rw [← exp_add, ← exp_add]; congr 1; ring
  have le := integral_mono ((isw.const_mul (β/2)).add (iw.const_mul (1-B)))
    (iu.const_mul (exp (-B))) bound
  simp only [Pi.add_apply] at le
  rw [integral_add (isw.const_mul _) (iw.const_mul _), integral_const_mul,
    integral_const_mul, integral_const_mul] at le
  have r := mul_le_mul_of_nonneg_left ratio (exp_pos (-B)).le
  rw [← mul_assoc, ← exp_add, neg_add_cancel, exp_zero, one_mul] at r
  linarith only [le,r]

theorem local_mass [IsProbabilityMeasure μ] (Y : Ω → ℝ) (iy : Integrable Y μ)
    (d : ℝ) (hd : 0 < d) (nn : ∀ x, 0 ≤ Y x) (meas : Measurable Y)
    (avg : (∫ x, Y x ∂μ) ≤ d/2) : 1/2 ≤ μ.real {x | Y x ≤ d} := by
  let A := {x | Y x ≤ d}
  have ma : MeasurableSet A := measurableSet_le meas measurable_const
  have le : (fun _ : Ω => d) ≤ (fun x => Y x + A.indicator (fun _ => d) x) := by
    intro x
    change d ≤ Y x + A.indicator (fun _ => d) x
    by_cases h : x ∈ A
    · rw [Set.indicator_of_mem h]
      exact le_add_of_nonneg_left (nn x)
    rw [Set.indicator_of_notMem h, add_zero]
    exact le_of_not_ge h
  have v := integral_mono (integrable_const d) (iy.add ((integrable_const d).indicator ma)) le
  simp only [Pi.add_apply] at v
  rw [integral_add iy ((integrable_const d).indicator ma), integral_indicator ma,
    setIntegral_const, integral_const, probReal_univ, one_smul, smul_eq_mul] at v
  change 1/2 ≤ μ.real A
  apply le_of_mul_le_mul_right _ hd
  linarith

#print axioms volume
#print axioms entropy
#print axioms local_mass
end FacePrice
