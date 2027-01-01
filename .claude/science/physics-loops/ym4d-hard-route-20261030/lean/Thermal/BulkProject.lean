import Thermal.BulkPins

namespace GapChain.Thermal
open Wilson MeasureTheory
noncomputable section
variable {N : Sides} {o : Fin (N 0)} {E : Finset (Site N)} {r d : ℕ} {β w m : ℝ}
variable {f g : Config N → ℝ}

theorem bulk_fill_integral (o : Fin (N 0)) (r d : ℕ) {F : Config N → ℝ}
    (cf : Continuous F) :
    (∫ U, ∫ z, F (bulkFill o r d U z) ∂twinHaar N ∂haar N) = ∫ U, F U ∂haar N := by
  let μ := (haar N).prod (twinHaar N)
  have : MeasurableMul (Config N × Config N) := by infer_instance
  have : (twinHaar N).IsMulLeftInvariant := by unfold twinHaar; infer_instance
  have : μ.IsMulLeftInvariant := by unfold μ; infer_instance
  have : BorelSpace (Config N × Config N × Config N) := by infer_instance
  have : MeasurableMul (Config N × Config N × Config N) :=
    ⟨fun a => (continuous_const.mul continuous_id).measurable,
      fun a => (continuous_id.mul continuous_const).measurable⟩
  let B := Function.uncurry (bulkFill o r d)
  have cb : Continuous B := bulk_fill_cont ..
  let H (U : Config N) (z : Config N × Config N × Config N) := F (U⁻¹ * B z)
  have hc : Continuous (Function.uncurry H) :=
    cf.comp (continuous_fst.inv.mul (cb.comp continuous_snd))
  have he (U : Config N) (z : Config N × Config N × Config N) :
      U⁻¹ * B z = B ((U⁻¹,U⁻¹,U⁻¹) * z) := by
    funext e
    simp only [B,Function.uncurry,bulkFill,Pi.mul_apply,Prod.fst_mul,Prod.snd_mul]
    split <;> simp
  have hl (U : Config N) : (∫ z, H U z ∂μ) = ∫ z, F (B z) ∂μ := by
    simp only [H,he]
    exact integral_mul_left_eq_self (fun z => F (B z)) _
  have hr (z) : (∫ U, H U z ∂haar N) = ∫ U, F U⁻¹ ∂haar N := by
    rw [← integral_mul_left_eq_self (μ := haar N) (fun U => F U⁻¹) (B z)⁻¹]
    simp only [H,mul_inv_rev,inv_inv]
  have ha := integral_integral_swap (μ := haar N) (ν := μ) (f := H) (ribbon_int hc)
  have hb : (∫ U, F U⁻¹ ∂haar N) = ∫ U, F U ∂haar N := by
    have ca : Continuous (fun z : Config N × Config N => F (z.1⁻¹ * z.2)) :=
      cf.comp (continuous_fst.inv.mul continuous_snd)
    have hh := integral_integral_swap (μ := haar N) (ν := haar N)
      (f := fun U V => F (U⁻¹ * V)) (ribbon_int ca)
    have hh' (V : Config N) : (∫ U, F (U⁻¹ * V) ∂haar N) = ∫ U, F U⁻¹ ∂haar N := by
      rw [← integral_mul_left_eq_self (μ := haar N) (fun U => F U⁻¹) V⁻¹]
      simp
    simpa only [integral_mul_left_eq_self,hh',integral_const,probReal_univ,one_smul] using hh.symm
  simp only [hl,hr,integral_const,probReal_univ,one_smul,hb] at ha
  exact (integral_prod _ (ribbon_int (cf.comp cb) (μ := μ))).symm.trans ha

theorem bulk_marginal (β : ℝ) (E : Finset (Site N)) (o : Fin (N 0)) (r d : ℕ)
    (cf : Continuous f) :
    (∫ U, bulkZ β E o r d f U ∂haar N) = ∫ U, density β U * f U ∂haar N :=
  (bulk_fill_integral o r d (ribbon_integral_cont β E cf)).trans (ribbon_marginal β E cf)

theorem bulk_project (β : ℝ) (E : Finset (Site N)) (o : Fin (N 0)) (r d : ℕ)
    (cf : Continuous f) : wilsonMean β (bulkMean β E o r d f) = wilsonMean β f := by
  unfold wilsonMean
  rw [← bulk_marginal β E o r d (bulk_cont β E o r d cf),← bulk_marginal β E o r d cf]
  congr 1
  apply integral_congr_ae
  refine ae_of_all _ fun U => ?_
  have h := bulk_extract β E o r d f 1 U
  rw [mul_one,bulkMean,div_mul_cancel₀ _ (bulk_pos β E o r d U).ne'] at h
  exact h

#print axioms bulk_fill_integral
#print axioms bulk_marginal
#print axioms bulk_project
end
end GapChain.Thermal
