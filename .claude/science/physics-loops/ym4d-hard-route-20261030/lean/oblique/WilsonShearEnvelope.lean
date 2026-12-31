import WilsonShearSpectral

/-! Lift the scalar bound to a finite Hankel form. Squaring the
transfer parameter accounts for the use of an even lattice tick. -/
noncomputable section
open MeasureTheory Real Finset StressCharge Filter Topology
namespace ObliqueWilson.Time.Shear.Probe.LocalTime
open Smear
namespace Moments
open Polynomial

def spanDegree (j : ℕ) := before j + after j

def surplus (j : ℕ) : ℝ[X] :=
  X^(2*spanDegree j) + C (fee j) - X^(2*before j) * ((pulse j).comp (X^2))^2

theorem high (j : ℕ) : (surplus j).natDegree ≤ 2*spanDegree j := by
  unfold surplus
  apply (natDegree_sub_le _ _).trans
  refine max_le ((natDegree_add_le _ _).trans (by simp)) ?_
  apply natDegree_mul_le.trans
  rw [natDegree_pow,natDegree_X,natDegree_pow,natDegree_comp,natDegree_pow,natDegree_X]
  have w : 2*width j ≤ after j :=
    Nat.mul_le_mul_left _ (pow_le_pow_right₀ (one_le_pow₀ (by decide : 1 ≤ (2:ℕ))) (by decide : 4 ≤ 6))
  have a := length j
  unfold spanDegree
  omega

theorem good (j : ℕ) (x : ℝ) : 0 ≤ (surplus j).eval x := by
  rw [surplus,eval_sub,eval_add,eval_pow,eval_X,eval_C,eval_mul,eval_pow,eval_X,
    eval_pow,eval_comp,eval_pow,eval_X,pow_mul,pow_mul]
  exact sub_nonneg.mpr (scalar j _ (sq_nonneg x))

theorem reduction (j : ℕ) (g : ℕ → ℝ)
    (h : Positive (functional g) (spanDegree j)) :
    form j (fun i => g (2*before j + 2*i)) ≤ g (2*spanDegree j) + fee j * g 0 := by
  have b := positive _ h (high j) (good j)
  rw [surplus,map_sub,map_add,on_power,on_scalar,spaced g _ 2 _ (length j)] at b
  exact sub_nonneg.mp b

#print axioms high
#print axioms good
#print axioms reduction
end Moments
end ObliqueWilson.Time.Shear.Probe.LocalTime
