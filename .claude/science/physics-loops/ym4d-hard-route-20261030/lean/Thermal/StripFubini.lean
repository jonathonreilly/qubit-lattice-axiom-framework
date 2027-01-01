import Thermal.StripPartial

namespace GapChain.Thermal
open Wilson MeasureTheory
noncomputable section
variable {N : Sides} {A B : Finset (Site N)} {β : ℝ} {f g : Config N → ℝ}

theorem strip_haar (B : Finset (Site N)) {F : Config N → ℝ} (cf : Continuous F) :
    (∫ Y, ∫ X, F (refit B X Y) ∂haar N ∂haar N) = ∫ Y, F Y ∂haar N := by
  let G (z : Config N × Config N) := F z.2
  have hc : Continuous G := cf.comp continuous_snd
  have h := exchange_integral B hc
  have he : Continuous (fun z => G (exchange B z)) := hc.comp (exchange_cont B)
  unfold twinHaar at h
  rw [integral_prod _ (ribbon_int he),integral_prod _ (ribbon_int hc)] at h
  simpa only [G,exchange,integral_const,probReal_univ,one_smul] using h

theorem strip_fubini (h : stripApart A B) (β : ℝ) (U : Config N) (cf : Continuous f) :
    ribbonIntegral β (A ∪ B) f U * density β U =
      ribbonIntegral β B (stripPartial β A B U f) U := by
  have hc := ((ribbon_density_cont β).mul cf).comp (refit_fibre_cont (A ∪ B) U)
  have he (X Y : Config N) : refit B (refit A U X) (refit B U Y) = refit B (refit A U X) Y := by
    funext e
    simp only [refit]
    split <;> rfl
  have eq := strip_haar B hc
  simp only [Pi.mul_apply,Function.comp_apply,strip_union] at eq
  rw [ribbonIntegral,← eq,← integral_mul_const]
  apply integral_congr_ae
  refine ae_of_all _ fun Y => ?_
  dsimp only [stripPartial,ribbonIntegral,stripSlice]
  rw [← integral_mul_const,← integral_const_mul]
  refine integral_congr_ae (ae_of_all _ fun X => ?_)
  dsimp only
  rw [he,mul_right_comm,strip_density h]
  ring

theorem strip_mass (h : stripApart A B) (β : ℝ) (U : Config N) :
    ribbonMass β (A ∪ B) U * density β U = ribbonMass β B U * ribbonMass β A U := by
  have he : stripPartial β A B U 1 = fun _ => ribbonMass β A U := by
    funext Y
    exact collar_integral_one β A U
  have hh := strip_fubini h β U (f := 1) continuous_const
  rw [collar_integral_one,he,ribbonIntegral,integral_mul_const] at hh
  exact hh

#print axioms strip_haar
#print axioms strip_fubini
#print axioms strip_mass
end
end GapChain.Thermal
