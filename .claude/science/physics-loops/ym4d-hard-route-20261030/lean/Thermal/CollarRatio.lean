import Thermal.CollarLog

namespace GapChain.Thermal
open Wilson MeasureTheory
noncomputable section
variable {N : Sides} {o : Fin (N 0)} {E : Finset (Site N)} {r d i : ℕ} {β w m : ℝ}
variable {f g : Config N → ℝ}

def collarBound (β w m : ℝ) (o : Fin (N 0)) (r d : ℕ) (E : Finset (Site N))
    (U : Config N) :=
  (4*β*m+2) * (Real.exp (-(d * ribbonRate w)) +
    3 * Real.exp (10*β*m - d) * ribbonMean β E (collarScore β o r d E) U)

/-- Uniform over the strength of positive end weights. The free set
outside the collar can be arbitrarily large. -/
theorem collar_ratio (ha : anchored (collar o r d E))
    (hs : ((collar o r d E).card:ℝ) ≤ d*w) (hb : 0 < β) (hd : 0 < d)
    (hl : ((collar o r 1 E).card:ℝ) ≤ m) (hr : ((collar o (r+d-1) 1 E).card:ℝ) ≤ m)
    (hf : ribbonReads E (fun x => ribbonHeight o x ≤ r) f)
    (hg : ribbonReads E (fun x => r+d ≤ ribbonHeight o x) g)
    (cf : Continuous f) (cg : Continuous g) (pf : ∀ X, 0 < f X) (pg : ∀ X, 0 < g X)
    (U : Config N) :
    |Real.log (ribbonIntegral β E (f*g) U * ribbonMass β E U) -
      Real.log (ribbonIntegral β E g U * ribbonIntegral β E f U)| ≤
      collarBound β w m o r d E U := by
  let H := collarScore β o r d E
  let P (t : Config N → ℝ) := ribbonIntegral β E t U
  let K := Real.exp (5*β*m)
  have hm : 0 ≤ m := (Nat.cast_nonneg _).trans hl
  have hk : 1 ≤ K := Real.one_le_exp_iff.mpr (by positivity)
  have pF := collar_integral_pos β E U cf pf
  have pG := collar_integral_pos β E U cg pg
  have pA := collar_integral_pos β E U (cf.mul cg) (fun X => mul_pos (pf X) (pg X))
  have pH := collar_integral_pos β E U (collar_score_cont β o r d E)
    (collar_score_pos β o r d E)
  have pZ := ribbon_pos β E U
  have t1 : P (H*f) * ribbonMass β E U ≤ K * (P H * P f) := by
    have he := collar_first hb hl hd hf
      (g := 1) (fun _ _ _ => rfl) cf continuous_const pf (fun _ => one_pos) U
    simpa only [mul_one] using he
  have t2 := collar_last hb hr hd hg cg pg U
  have t3 := collar_first hb hl hd hf hg cf cg pf pg U
  have t := collar_tails pF.le pG.le pA.le pZ pH.le hk t1 t2 t3
  obtain ⟨h1,h2⟩ := collar_coarse hb hl hd hf hg cf cg pf pg U
  unfold collarBound
  apply collar_log (mul_pos pA pZ) (mul_pos pG pF) (by positivity) h1 h2
  refine (collar_defect ha hs hb hf hg cf cg pf pg U).trans ?_
  have he : Real.exp (10*β*m - d) = Real.exp (-(d:ℝ)) * K^2 := by
    unfold K
    rw [← Real.exp_nat_mul,← Real.exp_add]
    congr 1
    push_cast
    ring
  rw [he]
  unfold ribbonMean
  dsimp only [P,H] at t
  linear_combination Real.exp (-(d:ℝ)) * t

theorem collar_bound_mean (hb : 0 < β) (hm : 0 ≤ m)
    (hN : ∀ i j : Dir, i ≠ j → canReflect N i ∨ canReflect N j)
    (w : ℝ) (o : Fin (N 0)) (r d : ℕ) (E : Finset (Site N)) :
    wilsonMean β (collarBound β w m o r d E) ≤ (4*β*m+2) *
      (Real.exp (-(d * ribbonRate w)) + 3 * Real.exp (10*β*m - d)) := by
  let A := 4*β*m+2
  let B := Real.exp (-(d * ribbonRate w))
  let C := 3 * Real.exp (10*β*m - d)
  let H := collarScore β o r d E
  have hh : Continuous H := collar_score_cont ..
  have he : collarBound β w m o r d E = fun U => A*B + (A*C)*ribbonMean β E H U := by
    funext U
    unfold collarBound
    dsimp only [A,B,C,H]
    ring
  rw [he,ribbon_affine β _ _ (ribbon_mean_cont β E hh),ribbon_project β E hh]
  have hs : wilsonMean β H ≤ 1 := ribbon_score_mean hb hN _
  change _ ≤ A*(B+C)
  rw [mul_add]
  exact add_le_add le_rfl (mul_le_of_le_one_right (by unfold A C; positivity) hs)

#print axioms collar_ratio
#print axioms collar_bound_mean
end
end GapChain.Thermal
