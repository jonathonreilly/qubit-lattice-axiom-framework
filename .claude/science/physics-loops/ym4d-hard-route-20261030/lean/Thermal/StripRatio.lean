import Thermal.StripLog

namespace GapChain.Thermal
open Wilson MeasureTheory
noncomputable section
variable {N : Sides} {A B : Finset (Site N)} {β : ℝ} {f g : Config N → ℝ}

theorem strip_add {U : Config N} {a b : ℝ} {o : Fin (N 0)} {r d : ℕ}
    (h : stripApart A B) (ha : endRatio β A o r d U a) (hb : endRatio β B o r d U b) :
    endRatio β (A ∪ B) o r d U (a+b) := by
  intro f g hf hg cf cg pf pg
  let P := stripPartial β A B U
  let J (t : Config N → ℝ) := ribbonIntegral β B t U
  let K (t : Config N → ℝ) := ribbonIntegral β (A ∪ B) t U
  have t := strip_first ha hf hg cf cg pf pg
  have s := hb _ _ (strip_partial_reads hf β U) (strip_partial_reads hg β U)
    (strip_partial_cont β A B U cf) (strip_partial_cont β A B U cg)
    (strip_partial_pos β A B U cf pf) (strip_partial_pos β A B U cg pg)
  have pc : 0 < K (f*g) := collar_integral_pos β _ _ (cf.mul cg)
    (fun X => mul_pos (pf X) (pg X))
  have pm := ribbon_pos β (A ∪ B) U
  have px := collar_integral_pos β (A ∪ B) U cf pf
  have py := collar_integral_pos β (A ∪ B) U cg pg
  have pz : 0 < density β U := Real.exp_pos _
  have ph : 0 < J (P f * P g) := collar_integral_pos β _ _
    ((strip_partial_cont β A B U cf).mul (strip_partial_cont β A B U cg))
    (fun Y => mul_pos (strip_partial_pos β A B U cf pf Y) (strip_partial_pos β A B U cg pg Y))
  have eg : J (P (f*g)) * ribbonMass β A U * ribbonMass β B U =
      K (f*g) * ribbonMass β (A ∪ B) U * (density β U)^2 := by
    rw [show J (P (f*g)) = K (f*g) * density β U from (strip_fubini h β U (cf.mul cg)).symm,
      mul_assoc,mul_comm (ribbonMass β A U),← strip_mass h]
    ring
  dsimp only at t
  rw [← strip_fubini h β U cg,← strip_fubini h β U cf,
    show ribbonIntegral β (A ∪ B) g U * density β U *
      (ribbonIntegral β (A ∪ B) f U * density β U) =
      ribbonIntegral β (A ∪ B) g U * ribbonIntegral β (A ∪ B) f U * (density β U)^2 by ring] at s
  have pc' : 0 < J (P (f*g)) * ribbonMass β A U :=
    mul_pos (collar_integral_pos β B U (strip_partial_cont β A B U (cf.mul cg))
      (strip_partial_pos β A B U (cf.mul cg) (fun X => mul_pos (pf X) (pg X)))) (ribbon_pos ..)
  have eq := congrArg Real.log eg
  rw [Real.log_mul pc'.ne' (ribbon_pos ..).ne',
    Real.log_mul (mul_pos pc pm).ne' (pow_pos pz 2).ne'] at eq
  rw [Real.log_mul ph.ne' (ribbon_pos ..).ne',
      Real.log_mul (mul_pos py px).ne' (pow_pos pz 2).ne'] at s
  dsimp only [P,J,K] at eq
  rw [abs_le] at t s ⊢
  constructor <;> linarith only [t,s,eq]

#print axioms strip_add
end
end GapChain.Thermal
