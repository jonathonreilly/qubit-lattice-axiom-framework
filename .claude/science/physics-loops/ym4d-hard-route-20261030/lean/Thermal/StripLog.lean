import Thermal.StripFubini

namespace GapChain.Thermal
open Wilson MeasureTheory
noncomputable section
variable {N : Sides} {A B : Finset (Site N)} {β : ℝ} {f g : Config N → ℝ}

theorem strip_log_integral {a : ℝ} (β : ℝ) (B : Finset (Site N)) (U : Config N)
    (cf : Continuous f) (cg : Continuous g) (pf : ∀ X, 0 < f X) (pg : ∀ X, 0 < g X)
    (h : ∀ X, |Real.log (f X) - Real.log (g X)| ≤ a) :
    |Real.log (ribbonIntegral β B f U) - Real.log (ribbonIntegral β B g U)| ≤ a := by
  have hp (X : Config N) : 0 < density β (refit B U X) := Real.exp_pos _
  refine bulk_log_integral (haar N) (collar_weight_cont β B U cf) (collar_weight_cont β B U cg)
    (fun X => mul_pos (hp X) (pf _)) (fun X => mul_pos (hp X) (pg _)) ?_
  intro Y
  rw [Real.log_mul (hp Y).ne' (pf _).ne',Real.log_mul (hp Y).ne' (pg _).ne',
      add_sub_add_left_eq_sub]
  exact h _

theorem strip_first {U : Config N} {a : ℝ} {o : Fin (N 0)} {r d : ℕ}
    (hr : endRatio β A o r d U a)
    (hf : ribbonReads (A ∪ B) (fun x => ribbonHeight o x ≤ r) f)
    (hg : ribbonReads (A ∪ B) (fun x => r+d ≤ ribbonHeight o x) g)
    (cf : Continuous f) (cg : Continuous g) (pf : ∀ X, 0 < f X) (pg : ∀ X, 0 < g X) :
    let P := stripPartial β A B U
    |Real.log (ribbonIntegral β B (P (f*g)) U * ribbonMass β A U) -
      Real.log (ribbonIntegral β B (P f * P g) U)| ≤ a := by
  let P := stripPartial β A B U
  have he : ribbonIntegral β B (P (f*g)) U * ribbonMass β A U =
      ribbonIntegral β B (fun Y => P (f*g) Y * ribbonMass β A U) U := by
    simp only [ribbonIntegral,← mul_assoc,integral_mul_const]
  dsimp only
  rw [he]
  refine strip_log_integral β B U
    ((strip_partial_cont β A B U (cf.mul cg)).mul_const _)
    ((strip_partial_cont β A B U cf).mul (strip_partial_cont β A B U cg))
    (fun Y => mul_pos (strip_partial_pos β A B U (cf.mul cg)
      (fun X => mul_pos (pf X) (pg X)) Y) (ribbon_pos ..))
    (fun Y => mul_pos (strip_partial_pos β A B U cf pf Y) (strip_partial_pos β A B U cg pg Y)) ?_
  intro Y
  rw [Pi.mul_apply,mul_comm (P f Y)]
  exact hr _ _ (strip_slice_reads hf Y) (strip_slice_reads hg Y)
    (strip_slice_cont B cf Y) (strip_slice_cont B cg Y) (fun _ => pf _) (fun _ => pg _)

#print axioms strip_log_integral
#print axioms strip_first
end
end GapChain.Thermal
