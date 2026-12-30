import WilsonWeakest
import WilsonFourth

/-!
An accurate odd estimator of the constant one makes overlap small.
The bounded odd transform gives a fourth power on the error.
-/
noncomputable section
open YangMills.Wilson MeasureTheory Finset
namespace ObliqueWilson.Wave
open Fold
variable {G : GaugeModel} {N : ℕ} [NeZero N] [SecondCountableTopology G.Carrier]
  (d : Depth N) (ct : Continuous G.normalizedRealTrace) (β : ℝ)
namespace Orbit
variable [IsProbabilityMeasure (law G N β)]
  {K : ℕ → Bool} {b : ℕ} (h : Grid K b) (symm : SymmTrace G)

def boundedOdd (x : Obs G N) : Obs G N :=
  ⟨fun U => 2*x U/(1+x U^2),
    (continuous_const.mul x.continuous).div (continuous_const.add (x.continuous.pow 2))
      (fun U => (by positivity : 0 < 1+x U^2).ne')⟩

theorem squared_error (x : Obs G N) :
    test (law G N β) (1-boundedOdd x) (1-boundedOdd x) ≤ fourth β (1-x) := by
  let μ := law G N β
  apply integral_mono (mul_int μ _ _) (mul_int μ _ _)
  intro U
  have s : 1 - boundedOdd x U = (1-x U)^2/(1+x U^2) := by
    change 1 - 2*x U/(1+x U^2) = _
    field_simp
    ring
  have a : 0 ≤ 1 - boundedOdd x U := by rw [s]; positivity
  have l : 1 - boundedOdd x U ≤ (1-x U)^2 := by
    rw [s]
    exact div_le_self (sq_nonneg _) (le_add_of_nonneg_right (sq_nonneg _))
  rw [sq] at l
  exact mul_self_le_mul_self a l

include h
theorem estimator {x : Obs G N} (hx : Kept d K x) (i j : ℕ) (ij : i ≤ 2*j+4)
    (odd : ∀ U, x (flip d (i*b) U) = -x U) :
    fourth β (weakest d ct β symm K b (2*(j+2)+1)) ≤ fourth β (1-x) := by
  let μ := law G N β
  let a := weakest d ct β symm K b (2*(j+2)+1)
  let z := boundedOdd x
  let r : Obs G N := ⟨q d β K b i,q_cont d ct β symm K b i⟩
  have k : Kept d K z := by
    intro U V
    simp only [z,boundedOdd,ContinuousMap.coe_mk,hx U V]
  have o (U) : z (flip d (i*b) U) = -z U := by
    simp only [z,boundedOdd,ContinuousMap.coe_mk,odd,neg_sq,mul_neg,neg_div]
  have e : test μ r z = test μ 1 z := by
    have c := fold_int d K ct symm β z.continuous k (s := {i*b})
      (by simpa only [mem_singleton,forall_eq] using h.keep i)
      (by simpa only [mem_singleton,forall_eq] using o)
    change (∫ U, z U * q d β K b i U ∂μ) = ∫ U, z U * 1 ∂μ
    simpa only [factors,prod_singleton,mul_one,q] using c.symm
  have l : fourth β a ≤ test μ 1 (1-r*r) := by
    apply integral_mono (mul_int μ _ _) (mul_int μ _ _)
    intro U
    have m : a U ≤ 1-r U^2 := margin_le d β K b _ U i (by omega)
    have p : 0 ≤ a U := (margin_pos d ct β symm K b _ U).le
    have v : a U ≤ 1 := m.trans (sub_le_self _ (sq_nonneg _))
    have c : a U * a U ≤ a U := mul_le_of_le_one_right p v
    have f := mul_le_of_le_one_right (mul_self_nonneg (a U)) (c.trans v)
    change (a U*a U)*(a U*a U) ≤ (1-r U*r U)*1
    rw [mul_one,← sq (r U)]
    exact f.trans (c.trans m)
  have u : test μ 1 (r*r) = test μ r r := by
    change (∫ U, r U * r U * 1 ∂μ) = ∫ U, r U * r U ∂μ
    simp
  have p : 0 ≤ test μ (r-z) (r-z) := (square μ).pos _
  rw [map_sub,symmetry μ (r-z) r,symmetry μ (r-z) z,map_sub,map_sub,symmetry μ z r] at p
  rw [map_sub,u] at l
  refine le_trans ?_ (squared_error β x)
  change fourth β a ≤ test μ (1-z) (1-z)
  rw [map_sub,symmetry μ (1-z) 1,symmetry μ (1-z) z,map_sub,map_sub,symmetry μ z 1]
  linarith only [p,l,e]

#print axioms squared_error
#print axioms estimator
end Orbit
end ObliqueWilson.Wave
