import ChargeAnnulus

/-! Gluing along the real portions of a slightly wider annulus.
Both halves are assumed complex differentiable up to the seams.
Equality there forces the two derivatives to agree. -/
noncomputable section
open Filter Topology Complex
namespace StressCharge.Annulus

def wide : Set ℂ := {z | ‖z‖ ∈ Set.Ioo (1/9:ℝ) 9}
def north : Set ℂ := wide ∩ {z | 0 ≤ z.im}
def south : Set ℂ := wide ∩ {z | z.im ≤ 0}

theorem open_wide : IsOpen wide := isOpen_Ioo.preimage continuous_norm

theorem within_wide : closure region ⊆ wide := by
  intro z hz
  obtain ⟨a,b⟩ := closed_bounds hz
  exact ⟨by linarith,by linarith⟩

theorem seam {z : ℂ} (hz : z ∈ wide) (h : z.im = 0) :
    UniqueDiffWithinAt ℂ (south ∩ north) z := by
  rw [uniqueDiffWithinAt_iff_accPt,accPt_iff_nhds]
  intro U hU
  obtain ⟨r,hr,b⟩ := Metric.mem_nhds_iff.mp (inter_mem hU (open_wide.mem_nhds hz))
  let w : ℂ := z + ↑(r/2:ℝ)
  have p : dist w z = r/2 := by
    rw [dist_eq_norm,show w - z = ↑(r/2:ℝ) by unfold w; abel,
      Complex.norm_real,Real.norm_of_nonneg (by positivity)]
  have m := b (show w ∈ Metric.ball z r by rw [Metric.mem_ball,p]; linarith)
  have e : w.im = 0 := by simp [w,h]
  exact ⟨w,⟨m.1,⟨m.2,e.le⟩,m.2,e.ge⟩,dist_pos.mp (by rw [p]; positivity)⟩

theorem glue {f : ℂ → ℂ} (s : DifferentiableOn ℂ f south)
    (n : DifferentiableOn ℂ f north) : DiffContOnCl ℂ f region := by
  apply DifferentiableOn.diffContOnCl
  intro z hz
  have h := within_wide hz
  have v := open_wide.mem_nhds h
  apply DifferentiableAt.differentiableWithinAt
  rcases lt_trichotomy z.im 0 with l|l|l
  · exact (s z ⟨h,l.le⟩).differentiableAt (inter_mem v
      (continuous_im.continuousAt.eventually (ge_mem_nhds l)))
  · have a := (s z ⟨h,l.le⟩).hasDerivWithinAt
    have b := (n z ⟨h,l.ge⟩).hasDerivWithinAt
    have e := (seam h l).eq_deriv _ (a.mono Set.inter_subset_left)
      (b.mono Set.inter_subset_right)
    rw [← e] at b
    apply ((a.union b).hasDerivAt _).differentiableAt
    apply mem_of_superset v
    intro w hw
    exact (le_total w.im 0).imp (fun p => ⟨hw,p⟩) (fun p => ⟨hw,p⟩)
  · exact (n z ⟨h,l.le⟩).differentiableAt (inter_mem v
      (continuous_im.continuousAt.eventually (le_mem_nhds l)))

def joinOrders (f g : ℂ → ℂ) (z : ℂ) := if z.im ≤ 0 then f z else g z

theorem join {f g : ℂ → ℂ} (s : DifferentiableOn ℂ f south)
    (n : DifferentiableOn ℂ g north) (h : ∀ z ∈ wide, z.im = 0 → f z = g z) :
    DiffContOnCl ℂ (joinOrders f g) region := by
  apply glue
  · exact s.congr fun z hz => if_pos hz.2
  · apply n.congr
    intro z hz
    unfold joinOrders
    split
    · exact h z hz.1 (le_antisymm ‹z.im ≤ 0› hz.2)
    · rfl

#print axioms seam
#print axioms glue
#print axioms join
end StressCharge.Annulus
