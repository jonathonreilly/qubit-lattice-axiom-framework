import RecoveryExample

/-! What the mass-shell comparison cannot supply by itself.
This is a numerical model of the continuum assumptions below.
No Wilson realization or quantum field theory is asserted. -/
noncomputable section
open MeasureTheory Real Finset StressCharge Filter Topology
namespace ObliqueWilson.Time.Shear.Probe.LocalTime
open Smear Polynomial
namespace Recovery

namespace Example

theorem quarter (j : ℕ) : fall Control.data j 1 = 1/4 := by
  have r := R_pos j
  unfold fall scaled
  rw [R_succ]
  change R j^2 * (R j^6 * (Control.column (R j)).V - (2*R j)^6 * (Control.column (2*R j)).V) = 1/4
  rw [Control.value,Control.value]
  field_simp
  ring

theorem obstruction :
    Radial Control.data ∧ Decays Control.data ∧
    (∀ D, 5 ≤ D → Nonempty (Rotation StressControl.model D)) ∧
    (∀ t, 0 < t → StressControl.model.signal t = (Control.data.u t).H) ∧
    (∀ j, fall Control.data j 1 = 1/4) ∧ ¬ Flat Control.data ∧ ¬ Gap StressControl.model := by
  obtain ⟨r,d⟩ := from_shells Control.data scalar tensor
  refine ⟨r,d,StressControl.control.1,Control.common,quarter,?_,StressControl.gapless⟩
  intro h
  obtain ⟨j,hj⟩ := (h.2 1 (1/8) (by norm_num)).exists
  rw [quarter] at hj
  norm_num at hj

variable (L : Mesh) (X : Block L)

theorem floor (g : Tables Control.data L X) (ok : Aligned L) (rev : Symmetric L X)
    (j : ℕ) {c : ℝ} (hc : c < 3/4) :
    ∀ᶠ n in atTop, c * lag L X n 1 < difference L X j 1 n := by
  by_contra h
  have a : testAt L X j 1 c := by simpa [testAt,Filter.Frequently] using h
  have v : (Control.data.u 1).V = 1/3 := by simpa [Control.data] using Control.value 1
  have b := transfer Control.data L X g ok rev a
  rw [v,quarter] at b
  linarith

#print axioms quarter
#print axioms obstruction
#print axioms floor
end Example
end Recovery
end ObliqueWilson.Time.Shear.Probe.LocalTime
