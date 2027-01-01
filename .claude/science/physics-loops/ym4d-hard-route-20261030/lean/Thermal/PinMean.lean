import Thermal.StripGrid

namespace GapChain.Thermal
open Wilson MeasureTheory
noncomputable section
variable {N : Sides} {β : ℝ} {o : Fin (N 0)} {r d : ℕ} {E : Finset (Site N)}
variable {f g : Config N → ℝ} {ι : Type} [Fintype ι]

theorem pin_positive (β : ℝ) (E : Finset (Site N)) (o : Fin (N 0)) (r d : ℕ)
    (cf : Continuous f) (pf : ∀ X, 0 < f X) (U : Config N) : 0 < bulkMean β E o r d f U :=
  div_pos (bulk_z_pos β E o r d cf pf U) (bulk_pos ..)

theorem pin_constant (β : ℝ) (E : Finset (Site N)) (o : Fin (N 0)) (r d : ℕ)
    (a : ℝ) (U : Config N) : bulkMean β E o r d (fun _ => a) U = a := by
  have h : bulkZ β E o r d (fun _ => a) U = bulkZ β E o r d 1 U * a := by
    simp only [bulkZ,ribbonIntegral,Pi.one_apply,mul_one,integral_mul_const]
  rw [bulkMean,h,mul_comm,mul_div_cancel_right₀ _ (bulk_pos ..).ne']

theorem pin_scale (β : ℝ) (E : Finset (Site N)) (o : Fin (N 0)) (r d : ℕ)
    (a : ℝ) (f : Config N → ℝ) (U : Config N) :
    bulkMean β E o r d (fun X => a*f X) U = a * bulkMean β E o r d f U := by
  simp only [bulkMean,bulkZ,ribbonIntegral,mul_left_comm (density β _) a,integral_const_mul,
    mul_div_assoc]

theorem pin_sum (β : ℝ) (E : Finset (Site N)) (o : Fin (N 0)) (r d : ℕ)
    (F : ι → Config N → ℝ) (c : ∀ i, Continuous (F i)) (U : Config N) :
    bulkMean β E o r d (fun X => ∑ i, F i X) U = ∑ i, bulkMean β E o r d (F i) U := by
  have he (V) : ribbonIntegral β E (fun X => ∑ i, F i X) V =
      ∑ i, ribbonIntegral β E (F i) V := by
    simp only [ribbonIntegral,Finset.mul_sum]
    exact integral_finsetSum _ (fun i _ => ribbon_int (collar_weight_cont β E V (c i)))
  simp only [bulkMean,bulkZ,he,← Finset.sum_div]
  congr 1
  exact integral_finsetSum _ (fun i _ => ribbon_int
    ((ribbon_integral_cont β E (c i)).comp (bulk_fill_fixed o r d U)))

theorem pin_order (β : ℝ) (E : Finset (Site N)) (o : Fin (N 0)) (r d : ℕ)
    (cf : Continuous f) (cg : Continuous g) (U : Config N)
    (h : ∀ V, (∀ e, pinned o r d E e → V e = U e) → f V ≤ g V) :
    bulkMean β E o r d f U ≤ bulkMean β E o r d g U := by
  apply div_le_div_of_nonneg_right _ (bulk_pos ..).le
  have cc := bulk_fill_fixed o r d U
  refine integral_mono (ribbon_int ((ribbon_integral_cont β E cf).comp cc))
    (ribbon_int ((ribbon_integral_cont β E cg).comp cc)) fun z => ?_
  let V := bulkFill o r d U z
  refine integral_mono (ribbon_int (collar_weight_cont β E V cf))
    (ribbon_int (collar_weight_cont β E V cg)) fun X => ?_
  apply mul_le_mul_of_nonneg_left (h _ _) (Real.exp_pos _).le
  rintro e ⟨ha,hb,hc⟩
  simp only [refit,if_neg hc,bulkFill,if_neg (not_lt.mpr ha),if_neg (not_lt.mpr hb)]

#print axioms pin_positive
#print axioms pin_constant
#print axioms pin_scale
#print axioms pin_sum
#print axioms pin_order
end
end GapChain.Thermal
