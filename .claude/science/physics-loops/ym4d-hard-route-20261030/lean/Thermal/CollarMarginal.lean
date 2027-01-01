import Thermal.CollarTilt

namespace GapChain.Thermal
open Wilson MeasureTheory
noncomputable section
variable {N : Sides} {o : Fin (N 0)} {E : Finset (Site N)} {r d i : ℕ} {β w m : ℝ}
variable {f g : Config N → ℝ}

theorem collar_split (o : Fin (N 0)) (r : ℕ) (x : Site N) :
    (∀ y, collarStar x y → r ≤ ribbonHeight o y) ∨
      (∀ y, collarStar x y → ribbonHeight o y ≤ r) := by
  by_cases h : ∀ y, collarStar x y → r ≤ ribbonHeight o y
  · exact Or.inl h
  push Not at h
  obtain ⟨z,hz,ht⟩ := h
  right
  intro y hy
  have := collar_star_dist hy hz o
  omega

theorem collar_superpose {U V W T : Config N}
    (hv : collarAgrees E (fun x => r ≤ ribbonHeight o x) U V)
    (hw : collarAgrees E (fun x => ribbonHeight o x ≤ r+d) U W)
    (htv : collarAgrees E (fun x => ribbonHeight o x ≤ r+d) V T)
    (htw : collarAgrees E (fun x => r ≤ ribbonHeight o x) W T) (β : ℝ) :
    collarTilt β E U V * collarTilt β E U W = collarTilt β E U T := by
  funext Y
  have he : action (refit E V Y) + action (refit E W Y) =
      action (refit E U Y) + action (refit E T Y) := by
    simp only [action_eq_geometric,← Finset.sum_add_distrib]
    refine Finset.sum_congr rfl fun x _ => Finset.sum_congr rfl fun p _ => ?_
    change ribbonFace (refit E V Y) x p + ribbonFace (refit E W Y) x p =
      ribbonFace (refit E U Y) x p + ribbonFace (refit E T Y) x p
    rcases collar_split o r x with hx|hx
    · rw [collar_face_eq hv Y x hx,collar_face_eq htw Y x hx]
    have hy (y) (h : collarStar x y) : ribbonHeight o y ≤ r+d :=
      le_trans (hx y h) (Nat.le_add_right _ _)
    rw [collar_face_eq hw Y x hy,collar_face_eq htv Y x hy,add_comm]
  rw [Pi.mul_apply,collarTilt,collarTilt,collarTilt,← Real.exp_add]
  congr 1
  linear_combination -β * he

/-- Exterior changes inside radius r and beyond radius r+d. Their
interaction is measured after integrating out the entire free set E. -/
theorem collar_marginal (ha : anchored (collar o r d E))
    (hs : ((collar o r d E).card:ℝ) ≤ d*w) (hb : 0 < β) (hd : 0 < d)
    (hl : ((collar o r 1 E).card:ℝ) ≤ m) (hr : ((collar o (r+d-1) 1 E).card:ℝ) ≤ m)
    {U V W T : Config N}
    (hv : collarAgrees E (fun x => r ≤ ribbonHeight o x) U V)
    (hw : collarAgrees E (fun x => ribbonHeight o x ≤ r+d) U W)
    (htv : collarAgrees E (fun x => ribbonHeight o x ≤ r+d) V T)
    (htw : collarAgrees E (fun x => r ≤ ribbonHeight o x) W T) :
    let L (Y : Config N) := Real.log (ribbonMass β E Y)
    |(L T - L W) - (L V - L U)| ≤ collarBound β w m o r d E U := by
  have hf := collar_tilt_reads β hv (collar_split o r)
  have hg := collar_tilt_reads β hw (fun x => (collar_split o (r+d) x).symm)
  have h := collar_ratio ha hs hb hd hl hr hf hg
    (collar_tilt_cont ..) (collar_tilt_cont ..) (fun _ => Real.exp_pos _) (fun _ => Real.exp_pos _) U
  rw [collar_superpose hv hw htv htw,collar_tilt_mass,collar_tilt_mass,collar_tilt_mass,
    Real.log_mul (ribbon_pos ..).ne' (ribbon_pos ..).ne',
    Real.log_mul (ribbon_pos ..).ne' (ribbon_pos ..).ne'] at h
  dsimp only
  refine le_trans (le_of_eq ?_) h
  congr 1
  ring

#print axioms collar_split
#print axioms collar_superpose
#print axioms collar_marginal
end
end GapChain.Thermal
