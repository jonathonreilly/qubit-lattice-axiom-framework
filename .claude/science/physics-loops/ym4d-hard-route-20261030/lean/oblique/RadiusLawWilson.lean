import RadiusLawRate

/-! Unconditional scalar reconstruction for the temporal Wilson clover. A nonzero reconstructed law with a positive threshold is equivalent to the two finite tests. -/
noncomputable section
open MeasureTheory Finset Filter Topology
namespace ObliqueWilson.Time.Staple.Radius.Channel.Law

open Real
open Shear.Smear Shear.Probe Shear.Probe.LocalTime
variable (L : Mesh) {φ : ℕ → ℕ} {u : ℝ → ℝ}

theorem construct (i : StrictMono φ) (l : realizes L φ u) : ∃ μ, produces μ u := by
  obtain ⟨μ,e⟩ := profile L i l
  exact ⟨μ,fun t a => (e t a).trans (heat μ a).symm⟩

theorem nonempty (μ : Weights) (h : produces μ u) : mass μ ≠ 0 ↔ 0 < u 2 := by
  have e := h 1 one_pos
  rw [one_add_one_eq_two,CurlRay.heat,exp_log one_pos] at e
  change u 2 = ∫ x, exp (-1 * energy x) ∂mass μ at e
  rw [e]
  constructor
  · intro p
    have : NeZero (mass μ) := ⟨p⟩
    exact integral_exp_pos (finite μ _ one_pos)
  intro p k
  rw [k,integral_zero_measure] at p
  exact p.false

theorem existence : ∃ φ, StrictMono φ ∧ ∃ u, realizes L φ u ∧ ∃ μ, produces μ u := by
  obtain ⟨φ,i,u,l⟩ := extract L
  exact ⟨φ,i,u,l,construct L i l⟩

theorem checks : two_checks L ↔ ∃ φ, StrictMono φ ∧ ∃ u, realizes L φ u ∧
    ∃ μ, produces μ u ∧ mass μ ≠ 0 ∧ ∃ m : ℝ, 0 < m ∧ ∀ᵐ x ∂mass μ, m ≤ energy x := by
  rw [criterion]
  constructor
  · rintro ⟨φ,i,u,l,m,a,d⟩
    obtain ⟨μ,h⟩ := construct L i l
    exact ⟨φ,i,u,l,μ,h,(nonempty μ h).mpr (d.pos 2 (by norm_num)),m,a,from_decay μ h d⟩
  rintro ⟨φ,i,u,l,μ,h,p,m,a,e⟩
  exact ⟨φ,i,u,l,m,a,(edge_iff μ h L i l ((nonempty μ h).mp p)).mp e⟩

#print axioms construct
#print axioms nonempty
#print axioms existence
#print axioms checks
end ObliqueWilson.Time.Staple.Radius.Channel.Law
