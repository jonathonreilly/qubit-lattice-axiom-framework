import WilsonResponseLaw
import Mathlib.Analysis.SpecialFunctions.Exponential

/-!
Two shifted exponential series give the feature for the first
trace and its squared norm. All parameters are real.
-/
noncomputable section
open Finset
namespace ObliqueWilson.Time.TraceApprox
open Overlap.Two Response

variable (β : ℝ)

def coeff (n : ℕ) := β^n / (n.factorial:ℝ)
def slope (n : ℕ) : ℝ := n / β

theorem exp_sum (x : ℝ) :
    HasSum (fun n => coeff β n * x^n) (Real.exp (β*x)) := by
  rw [Real.exp_eq_exp_ℝ]
  convert! NormedSpace.exp_series_hasSum_exp' (𝕂:=ℝ) (β*x) using 1
  funext n
  simp only [coeff,mul_pow,smul_eq_mul,div_eq_inv_mul]
  ring

variable (bp : 0 < β)
include bp

theorem coeff_slope (n : ℕ) : coeff β (n+1) * slope β (n+1) = coeff β n := by
  simp only [coeff,slope,Nat.factorial_succ,Nat.cast_mul,Nat.cast_add,Nat.cast_one,pow_succ]
  field_simp

theorem first_sum (x : ℝ) :
    HasSum (fun n => coeff β n * slope β n * x^n) (x*Real.exp (β*x)) := by
  rw [← hasSum_nat_add_iff' 1]
  simp only [sum_range_one,show slope β 0 = 0 by simp [slope],mul_zero,zero_mul,sub_zero,
    coeff_slope β bp,pow_succ]
  convert! (exp_sum β x).mul_left x using 1
  funext n
  ring

theorem second_sum : HasSum (fun n => coeff β n * (slope β n)^2)
    (Real.exp β + Real.exp β / β) := by
  have a := first_sum β bp 1
  have b := exp_sum β 1
  simp only [one_pow,mul_one,one_mul] at a b
  rw [← hasSum_nat_add_iff' 1]
  simp only [sum_range_one,show slope β 0 = 0 by simp [slope],ne_eq,OfNat.ofNat_ne_zero,
    not_false_eq_true,zero_pow,mul_zero,sub_zero,div_eq_mul_inv (Real.exp β)]
  convert! a.add (b.mul_right β⁻¹) using 1
  funext n
  rw [sq,← mul_assoc,coeff_slope β bp]
  simp only [slope,Nat.cast_succ,div_eq_mul_inv]
  ring

#print axioms exp_sum
#print axioms first_sum
#print axioms second_sum
end ObliqueWilson.Time.TraceApprox
