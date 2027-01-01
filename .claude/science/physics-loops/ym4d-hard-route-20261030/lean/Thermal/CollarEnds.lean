import Thermal.CollarPair

namespace GapChain.Thermal
open Wilson MeasureTheory
noncomputable section
variable {N : Sides} {o : Fin (N 0)} {E : Finset (Site N)} {r d i : ℕ} {β w m : ℝ}
variable {f g : Config N → ℝ}

theorem collar_coarse (hb : 0 < β) (hm : ((collar o r 1 E).card:ℝ) ≤ m) (hd : 0 < d)
    (hf : ribbonReads E (fun x => ribbonHeight o x ≤ r) f)
    (hg : ribbonReads E (fun x => r+d ≤ ribbonHeight o x) g)
    (cf : Continuous f) (cg : Continuous g) (pf : ∀ X, 0 < f X) (pg : ∀ X, 0 < g X)
    (U : Config N) :
    let x := ribbonIntegral β E (f*g) U * ribbonMass β E U
    let y := ribbonIntegral β E g U * ribbonIntegral β E f U
    x ≤ Real.exp (4*β*m) * y ∧ y ≤ Real.exp (4*β*m) * x := by
  have he : r < r+d := by omega
  have cp : Continuous (f*g) := cf.mul cg
  have pp : ∀ X, 0 < (f*g) X := fun X => mul_pos (pf X) (pg X)
  have c1 : Continuous (1 : Config N → ℝ) := continuous_const
  have p1 : ∀ X, 0 < (1 : Config N → ℝ) X := fun _ => one_pos
  dsimp only
  rw [← collar_integral_one]
  constructor
  · simpa only [mul_one] using
      collar_pair_le (K := 1) hb hm cp c1 cg cf pp p1 U (fun X Y => by
        simp only [Pi.mul_apply,Pi.one_apply,collar_before hf le_rfl,collar_after hg he,
          one_mul,mul_comm,le_refl])
  simpa only [mul_one] using
    collar_pair_le (K := 1) hb hm cg cf cp c1 pg pf U (fun X Y => by
      simp only [Pi.mul_apply,Pi.one_apply,collar_before hf le_rfl,collar_after hg he,
        one_mul,mul_comm,le_refl])

theorem collar_first (hb : 0 < β) (hm : ((collar o r 1 E).card:ℝ) ≤ m) (hd : 0 < d)
    (hf : ribbonReads E (fun x => ribbonHeight o x ≤ r) f)
    (hg : ribbonReads E (fun x => r+d ≤ ribbonHeight o x) g)
    (cf : Continuous f) (cg : Continuous g) (pf : ∀ X, 0 < f X) (pg : ∀ X, 0 < g X)
    (U : Config N) :
    let H := collarScore β o r d E
    ribbonIntegral β E (H*(f*g)) U * ribbonMass β E U ≤
      Real.exp (5*β*m) * (ribbonIntegral β E (H*g) U * ribbonIntegral β E f U) := by
  have ch := collar_score_cont β o r d E
  have ph := collar_score_pos β o r d E
  have he : r < r+d := by omega
  dsimp only
  rw [← collar_integral_one,show 5*β*m = 4*β*m + β*m by ring,Real.exp_add]
  refine collar_pair_le hb hm (ch.mul (cf.mul cg)) continuous_const (ch.mul cg) cf
    (fun X => mul_pos (ph _) (mul_pos (pf _) (pg _))) (fun _ => one_pos) U ?_
  intro X Y
  simp only [Pi.mul_apply,mul_one,collar_before hf le_rfl,collar_after hg he]
  have h := mul_le_mul_of_nonneg_right (collar_left (d := d) hb hm U X Y)
    (mul_pos (pf (refit E U X)) (pg (refit E U X))).le
  linear_combination h

theorem collar_last (hb : 0 < β) (hm : ((collar o (r+d-1) 1 E).card:ℝ) ≤ m)
    (hd : 0 < d) (hg : ribbonReads E (fun x => r+d ≤ ribbonHeight o x) g)
    (cg : Continuous g) (pg : ∀ X, 0 < g X) (U : Config N) :
    let H := collarScore β o r d E
    ribbonIntegral β E (H*g) U * ribbonMass β E U ≤
      Real.exp (5*β*m) * (ribbonIntegral β E g U * ribbonIntegral β E H U) := by
  have ch := collar_score_cont β o r d E
  have ph := collar_score_pos β o r d E
  have he : r+d-1 < r+d := by omega
  dsimp only
  rw [← collar_integral_one,show 5*β*m = 4*β*m + β*m by ring,Real.exp_add]
  refine collar_pair_le hb hm (ch.mul cg) continuous_const cg ch
    (fun X => mul_pos (ph _) (pg _)) (fun _ => one_pos) U ?_
  intro X Y
  simp only [Pi.mul_apply,mul_one,collar_after hg he]
  have h := mul_le_mul_of_nonneg_right (collar_right hb hd hm U X Y) (pg (refit E U X)).le
  linear_combination h

#print axioms collar_coarse
#print axioms collar_first
#print axioms collar_last
end
end GapChain.Thermal
