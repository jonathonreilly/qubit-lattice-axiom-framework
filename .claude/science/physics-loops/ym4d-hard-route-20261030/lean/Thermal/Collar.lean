import Thermal.RibbonMixing

namespace GapChain.Thermal
open Wilson MeasureTheory
noncomputable section
variable {N : Sides} {o : Fin (N 0)} {E : Finset (Site N)} {r d i : ℕ} {β w m : ℝ}
variable {f g : Config N → ℝ}

/-- Free sites whose cyclic distance from o is in [r,r+d]. -/
def collar (o : Fin (N 0)) (r d : ℕ) (E : Finset (Site N)) :=
  E.filter (fun x => r ≤ ribbonHeight o x ∧ ribbonHeight o x ≤ r+d)

theorem collar_mem (x : Site N) :
    x ∈ collar o r d E ↔ x ∈ E ∧ r ≤ ribbonHeight o x ∧ ribbonHeight o x ≤ r+d :=
  Finset.mem_filter

theorem collar_cross {x : Site N} (hc : ribbonCross o i x) :
    (ribbonHeight o x = i ∧ ribbonHeight o (step x 0) = i+1) ∨
    (ribbonHeight o x = i+1 ∧ ribbonHeight o (step x 0) = i) := by
  have h : ribbonHeight o (step x 0) ≤ ribbonHeight o x + 1 ∧
      ribbonHeight o x ≤ ribbonHeight o (step x 0) + 1 := by
    simpa [ribbonHeight,step] using cyclic_next o (x 0)
  unfold ribbonCross at hc
  omega

theorem collar_seam (hi : r ≤ i) (hj : i < r+d) (U X Y : Config N) :
    seamRise o i (refit E U X) (refit E U Y) =
    seamRise o i (refit (collar o r d E) U X) (refit (collar o r d E) U Y) := by
  unfold seamRise
  refine Finset.sum_congr rfl fun x _ => ?_
  by_cases hc : ribbonCross o i x
  · have h := collar_cross hc
    have hx : r ≤ ribbonHeight o x ∧ ribbonHeight o x ≤ r+d := by omega
    have hy : r ≤ ribbonHeight o (step x 0) ∧ ribbonHeight o (step x 0) ≤ r+d := by omega
    simp [ribbonDelta,refit,collar_mem,hx.1,hx.2,hy.1,hy.2]
  simp [hc]

theorem collar_mismatch (E : Finset (Site N)) (U X Y : Config N) (x : Site N) :
    endpointCost (refit E U X) (refit E U Y) x ≤ if x ∈ E then 2 else 0 := by
  split
  · unfold endpointCost loss
    generalize refit E U X (x,1) * (refit E U Y (x,1))⁻¹ = a
    have h := halfTrace_le_one (centerMinus * a)
    rw [halfTrace_centerMinus] at h
    linarith
  · rename_i hx
    simp [endpointCost,refit,hx,loss,show halfTrace 1 = 1 by simpa using align_self 1]

theorem collar_seam_le (o : Fin (N 0)) (i : ℕ) (E : Finset (Site N)) (U X Y : Config N) :
    seamRise o i (refit E U X) (refit E U Y) ≤ 4 * (collar o i 1 E).card := by
  rw [collar_seam (d := 1) (le_refl i) (Nat.lt_succ_self i)]
  let A := collar o i 1 E
  let b (x : Site N) : ℝ := if x ∈ A then 2 else 0
  have h (x : Site N) : 0 ≤ b x := by unfold b; split <;> norm_num
  have hs : ∑ x, b (step x 0) = ∑ x, b x := Equiv.sum_comp (stepBijection N 0) b
  have ht : ∑ x, b x = (A.card:ℝ) * 2 := by simp [b]
  refine le_trans (b := ∑ x, (b x + b (step x 0))) ?_ ?_
  · refine Finset.sum_le_sum fun x _ => ?_
    split
    · exact (ribbon_delta_bound (refit_mates A U X Y) x).trans
        (add_le_add (collar_mismatch ..) (collar_mismatch ..))
    exact add_nonneg (h _) (h _)
  rw [Finset.sum_add_distrib,hs,ht]
  change _ ≤ 4 * (A.card:ℝ)
  linarith

theorem collar_flip (hb : 0 < β) (hi : ((collar o i 1 E).card:ℝ) ≤ m)
    (U X Y : Config N) :
    density β (refit E U X) * density β (refit E U Y) ≤
      Real.exp (4*β*m) * (density β (refit E U (refit (ribbonCut o i) X Y)) *
        density β (refit E U (refit (ribbonCut o i) Y X))) := by
  have h := (collar_seam_le o i E U X Y).trans (mul_le_mul_of_nonneg_left hi (by norm_num))
  rw [← ribbon_action o i (refit_mates E U X Y)] at h
  rw [refit_exchange _ E U X Y,refit_exchange _ E U Y X]
  simp only [density,← Real.exp_add,Real.exp_le_exp]
  linarith only [mul_le_mul_of_nonneg_left h hb.le]

#print axioms collar_mem
#print axioms collar_cross
#print axioms collar_seam
#print axioms collar_mismatch
#print axioms collar_seam_le
#print axioms collar_flip
end
end GapChain.Thermal
