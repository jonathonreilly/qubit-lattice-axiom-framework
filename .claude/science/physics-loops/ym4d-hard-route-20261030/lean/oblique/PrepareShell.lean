import PrepareSpectrum

/-! Exact projection of the six nonnegative coefficients to V, D, H.
This is a numerical witness for the charge argument. The witnesses
need not be Fourier transforms or the original stress coefficients. -/
noncomputable section
open MeasureTheory Real Finset StressCharge Filter Topology
namespace ObliqueWilson.Time.Shear.Probe.LocalTime.Endpoint

def ceiling (v d : ℝ) := 3*(d-2*v)/4

theorem feasible (s : FaceRay.Shell) :
    0 ≤ s.V ∧ 6*s.V ≤ s.D ∧ 0 ≤ s.H ∧ s.H ≤ ceiling s.V s.D := by
  obtain ⟨a,b,c,d,e,f⟩ := s.pos
  refine ⟨s.bounds.1,?_,s.bounds.2.2.1,?_⟩ <;>
    simp only [ceiling,FaceRay.Shell.V,FaceRay.Shell.D,FaceRay.Shell.H] <;> linarith

theorem realize_shell {v d h : ℝ} (a : 0 ≤ v) (b : 6*v ≤ d)
    (l : 0 ≤ h) (r : h ≤ ceiling v d) :
    ∃ s : FaceRay.Shell, s.V = v ∧ s.D = d ∧ s.H = h := by
  obtain ⟨u,hu,up,e⟩ : ∃ u : ℝ, 0 ≤ u ∧ u ≤ 1 ∧ u * ceiling v d = h := by
    rcases (l.trans r).eq_or_lt with z|z
    · exact ⟨0,le_rfl,zero_le_one,by linarith⟩
    exact ⟨h / ceiling v d,div_nonneg l z.le,(div_le_one z).mpr r,div_mul_cancel₀ _ z.ne'⟩
  have g := sub_nonneg.mpr b
  have w := sub_nonneg.mpr up
  refine ⟨⟨3*(1-u)*v/4,0,(1-u)*(d-6*v)/4,0,9*u*v/20,3*u*(d-6*v)/20,
    by exact ⟨by positivity,le_rfl,by positivity,le_rfl,by positivity,by positivity⟩⟩,?_,?_,?_⟩
  · unfold FaceRay.Shell.V
    ring
  · unfold FaceRay.Shell.D
    ring
  · rw [← e]
    unfold FaceRay.Shell.H ceiling
    ring

theorem shell_iff (v d h : ℝ) :
    (∃ s : FaceRay.Shell, s.V = v ∧ s.D = d ∧ s.H = h) ↔
    0 ≤ v ∧ 6*v ≤ d ∧ 0 ≤ h ∧ h ≤ ceiling v d := by
  constructor
  · rintro ⟨s,rfl,rfl,rfl⟩
    exact feasible s
  rintro ⟨a,b,l,r⟩
  exact realize_shell a b l r

#print axioms feasible
#print axioms realize_shell
#print axioms shell_iff
end ObliqueWilson.Time.Shear.Probe.LocalTime.Endpoint
