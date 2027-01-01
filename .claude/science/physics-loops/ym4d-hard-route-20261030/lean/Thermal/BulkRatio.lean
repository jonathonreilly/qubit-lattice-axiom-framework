import Thermal.BulkIntegral

namespace GapChain.Thermal
open Wilson MeasureTheory
noncomputable section
variable {N : Sides} {o : Fin (N 0)} {E : Finset (Site N)} {r d : ℕ} {β w m : ℝ}
variable {f g : Config N → ℝ}

theorem bulk_reference {U : Config N} {b : ℝ} (hr : endRatio β E o r d U b)
    (hf : bulkReads (fun x => ribbonHeight o x ≤ r) f)
    (hg : bulkReads (fun x => r+d ≤ ribbonHeight o x) g)
    (cf : Continuous f) (cg : Continuous g) (pf : ∀ X, 0 < f X) (pg : ∀ X, 0 < g X) :
    |Real.log (bulkZ β E o r d (f*g) U) + Real.log (ribbonMass β E U) -
      (Real.log (∫ X, ribbonIntegral β E f (bulkNear o r U X) ∂haar N) +
       Real.log (∫ Y, ribbonIntegral β E g (bulkFar o (r+d) U Y) ∂haar N))| ≤ b := by
  let A (X) := ribbonIntegral β E f (bulkNear o r U X)
  let B (Y) := ribbonIntegral β E g (bulkFar o (r+d) U Y)
  let C (z) := ribbonIntegral β E (f*g) (bulkFill o r d U z)
  have ca : Continuous A := (ribbon_integral_cont β E cf).comp (bulk_near_cont o r U)
  have cb : Continuous B := (ribbon_integral_cont β E cg).comp (bulk_far_cont o (r+d) U)
  have cc : Continuous C := (ribbon_integral_cont β E (cf.mul cg)).comp (bulk_fill_fixed o r d U)
  have pa (X) : 0 < A X := collar_integral_pos β E _ cf pf
  have pb (Y) : 0 < B Y := collar_integral_pos β E _ cg pg
  have pc (z) : 0 < C z :=
    collar_integral_pos β E _ (cf.mul cg) (fun V => mul_pos (pf V) (pg V))
  have h := bulk_log_integral (twinHaar N)
    (cc.mul_const (ribbonMass β E U)) ((ca.comp continuous_fst).mul (cb.comp continuous_snd))
    (fun z => mul_pos (pc z) (ribbon_pos β E U)) (fun z => mul_pos (pa z.1) (pb z.2))
    (fun z => bulk_factor hr hf hg cf cg pf pg z.1 z.2)
  have a : 0 < ∫ X, A X ∂haar N :=
    integral_pos_of_integrable_nonneg_nonzero (x := U) ca (ribbon_int ca)
      (fun X => (pa X).le) (pa U).ne'
  have a' : 0 < ∫ Y, B Y ∂haar N :=
    integral_pos_of_integrable_nonneg_nonzero (x := U) cb (ribbon_int cb)
      (fun Y => (pb Y).le) (pb U).ne'
  have c : 0 < ∫ z, C z ∂twinHaar N :=
    bulk_z_pos β E o r d (cf.mul cg) (fun V => mul_pos (pf V) (pg V)) U
  simp only [twinHaar,Pi.mul_apply,Function.comp_apply] at h
  rw [integral_mul_const,integral_prod_mul,Real.log_mul c.ne' (ribbon_pos β E U).ne',
    Real.log_mul a.ne' a'.ne'] at h
  exact h

theorem bulk_ratio {U : Config N} {b : ℝ} (hr : endRatio β E o r d U b)
    (hf : bulkReads (fun x => ribbonHeight o x ≤ r) f)
    (hg : bulkReads (fun x => r+d ≤ ribbonHeight o x) g)
    (cf : Continuous f) (cg : Continuous g) (pf : ∀ X, 0 < f X) (pg : ∀ X, 0 < g X) :
    let P (h : Config N → ℝ) := bulkMean β E o r d h U
    |Real.log (P (f*g)) - Real.log (P f * P g)| ≤ 4*b := by
  have c1 : Continuous (1 : Config N → ℝ) := continuous_const
  have p1 : ∀ X : Config N, 0 < (1 : Config N → ℝ) X := fun _ => one_pos
  have h1 : ∀ R, bulkReads (N := N) R 1 := fun _ _ _ _ => rfl
  have x := bulk_reference hr hf hg cf cg pf pg
  have y := bulk_reference hr hf (h1 _) cf c1 pf p1
  have z := bulk_reference hr (h1 _) hg c1 cg p1 pg
  have t := bulk_reference hr (h1 _) (h1 _) c1 c1 p1 p1
  simp only [mul_one,one_mul] at y z t
  have ha := bulk_z_pos β E o r d cf pf U
  have hb := bulk_z_pos β E o r d cg pg U
  have hc : 0 < bulkZ β E o r d (f*g) U :=
    bulk_z_pos β E o r d (cf.mul cg) (fun V => mul_pos (pf V) (pg V)) U
  have he := bulk_pos β E o r d U
  dsimp only [bulkMean]
  rw [Real.log_mul (div_pos ha he).ne' (div_pos hb he).ne',
      Real.log_div hc.ne' he.ne',Real.log_div ha.ne' he.ne',Real.log_div hb.ne' he.ne']
  rw [abs_le] at x y z t ⊢
  constructor <;> linarith only [x,y,z,t]

#print axioms bulk_reference
#print axioms bulk_ratio
end
end GapChain.Thermal
