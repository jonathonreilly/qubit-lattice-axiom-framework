import Thermal.PinMean

namespace GapChain.Thermal
open Wilson MeasureTheory
noncomputable section
variable {N : Sides} {β : ℝ} {o : Fin (N 0)} {r d : ℕ} {E : Finset (Site N)}
variable {f g : Config N → ℝ} {ι : Type} [Fintype ι]

theorem pin_add (β : ℝ) (E : Finset (Site N)) (o : Fin (N 0)) (r d : ℕ)
    (cf : Continuous f) (cg : Continuous g) (U : Config N) :
    bulkMean β E o r d (fun X => f X + g X) U =
      bulkMean β E o r d f U + bulkMean β E o r d g U := by
  have he (V) : ribbonIntegral β E (fun X => f X + g X) V =
      ribbonIntegral β E f V + ribbonIntegral β E g V := by
    simp only [ribbonIntegral,mul_add]
    exact integral_add (ribbon_int (collar_weight_cont β E V cf))
      (ribbon_int (collar_weight_cont β E V cg))
  have cc := bulk_fill_fixed o r d U
  simp only [bulkMean,bulkZ,he]
  rw [← add_div]
  congr 1
  exact integral_add (ribbon_int ((ribbon_integral_cont β E cf).comp cc))
    (ribbon_int ((ribbon_integral_cont β E cg).comp cc))

theorem pin_wilson_order (β : ℝ) (cf : Continuous f) (cg : Continuous g) (h : ∀ X, f X ≤ g X) :
    wilsonMean β f ≤ wilsonMean β g :=
  div_le_div_of_nonneg_right (integral_mono (ribbon_int ((ribbon_density_cont β).mul cf))
    (ribbon_int ((ribbon_density_cont β).mul cg))
    fun X => mul_le_mul_of_nonneg_left (h X) (Real.exp_pos _).le) (partition_pos β N).le

theorem pin_log {U : Config N} {b : ℝ}
    (cf : Continuous f) (pf : ∀ X, 0 < f X)
    (h : bulkMean β E o r d f U ≤ Real.exp b) :
    bulkMean β E o r d (fun X => Real.log (f X)) U ≤ b := by
  let c := (Real.exp b)⁻¹
  have hc : 0 < c := inv_pos.mpr (Real.exp_pos _)
  have ha := cf.const_mul c
  have hl := pin_order (g := fun X => b-1+c*f X) β E o r d (cf.log (fun X => (pf X).ne'))
    ((continuous_const (y := b-1)).add ha) U fun X _ => by
      have hh := Real.log_le_sub_one_of_pos (mul_pos hc (pf X))
      rw [Real.log_mul hc.ne' (pf X).ne',show Real.log c = -b by
        unfold c; rw [Real.log_inv,Real.log_exp]] at hh
      linarith only [hh]
  rw [pin_add β E o r d continuous_const ha,pin_constant,pin_scale] at hl
  have he : c * Real.exp b = 1 := inv_mul_cancel₀ (Real.exp_pos _).ne'
  linarith only [hl,he,mul_le_mul_of_nonneg_left h hc.le]

#print axioms pin_add
#print axioms pin_wilson_order
#print axioms pin_log
end
end GapChain.Thermal
