import Thermal.BulkProject

namespace GapChain.Thermal
open Wilson MeasureTheory
noncomputable section
variable {N : Sides} {o : Fin (N 0)} {E : Finset (Site N)} {r d : ℕ} {β w m : ℝ}
variable {f g : Config N → ℝ}

theorem bulk_norm (β : ℝ) (E : Finset (Site N)) (o : Fin (N 0)) (r d : ℕ)
    (cf : Continuous f) (pf : ∀ X, 0 < f X) (bf : ∀ X, f X ≤ 1) (U : Config N) :
    0 < bulkMean β E o r d f U ∧ bulkMean β E o r d f U ≤ 1 := by
  have hz := bulk_pos β E o r d U
  refine ⟨div_pos (bulk_z_pos β E o r d cf pf U) hz,(div_le_one hz).mpr ?_⟩
  have c1 : Continuous (1 : Config N → ℝ) := continuous_const
  have h (V : Config N) : ribbonIntegral β E f V ≤ ribbonIntegral β E 1 V := by
    rw [collar_integral_one]
    exact integral_mono (ribbon_int (collar_weight_cont β E V cf))
      (ribbon_int ((ribbon_density_cont β).comp (refit_fibre_cont E V)))
      fun _ => mul_le_of_le_one_right (Real.exp_pos _).le (bf _)
  have cc := bulk_fill_fixed o r d U
  exact integral_mono (ribbon_int ((ribbon_integral_cont β E cf).comp cc))
    (ribbon_int ((ribbon_integral_cont β E c1).comp cc)) (fun _ => h _)

theorem bulk_from_log {a b : ℝ} (pa : 0 < a) (pb : 0 < b) (ha : a ≤ 1) (hb : b ≤ 1) :
    |a-b| ≤ |Real.log a - Real.log b| := by
  have h {x y : ℝ} (hx : 0 < x) (hy : 0 < y) (hu : x ≤ 1) (he : y ≤ x) :
      x-y ≤ Real.log x - Real.log y := by
    have ht := Real.log_le_sub_one_of_pos (div_pos hy hx)
    rw [Real.log_div hy.ne' hx.ne'] at ht
    have hs := (le_div_iff₀ hx).mp (show Real.log y - Real.log x + 1 ≤ y/x by linarith)
    linarith only [hs,mul_le_of_le_one_right (sub_nonneg.mpr (Real.log_le_log hy he)) hu]
  rcases le_total b a with hh|hh
  · rw [abs_of_nonneg (sub_nonneg.mpr hh)]
    exact (h pa pb ha hh).trans (le_abs_self _)
  rw [abs_sub_comm a,abs_sub_comm (Real.log a),abs_of_nonneg (sub_nonneg.mpr hh)]
  exact (h pb pa hb hh).trans (le_abs_self _)

theorem bulk_cov {U : Config N} {b : ℝ} (hr : endRatio β E o r d U b)
    (hf : bulkReads (fun x => ribbonHeight o x ≤ r) f)
    (hg : bulkReads (fun x => r+d ≤ ribbonHeight o x) g)
    (cf : Continuous f) (cg : Continuous g) (pf : ∀ X, 0 < f X) (pg : ∀ X, 0 < g X)
    (bf : ∀ X, f X ≤ 1) (bg : ∀ X, g X ≤ 1) :
    let P (h : Config N → ℝ) := bulkMean β E o r d h U
    |P (f*g) - P f * P g| ≤ 4*b := by
  have a := bulk_norm β E o r d cf pf bf U
  have c := bulk_norm β E o r d cg pg bg U
  have v := bulk_norm β E o r d (cf.mul cg) (fun X => mul_pos (pf X) (pg X))
    (fun X => mul_le_one₀ (bf X) (pg X).le (bg X)) U
  exact (bulk_from_log v.1 (mul_pos a.1 c.1) v.2 (mul_le_one₀ a.2 c.1.le c.2)).trans
    (bulk_ratio hr hf hg cf cg pf pg)

#print axioms bulk_norm
#print axioms bulk_from_log
#print axioms bulk_cov
end
end GapChain.Thermal
