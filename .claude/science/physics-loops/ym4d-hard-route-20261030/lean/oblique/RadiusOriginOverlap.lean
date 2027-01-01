import RadiusOriginRatio

/-! Identify the density from agreement of the two limits at the unit clock and all later delays. -/
noncomputable section
open MeasureTheory Finset Filter Topology
namespace ObliqueWilson.Time.Staple.Radius.Channel.Law.Origin

open Shear.Smear Shear.Probe Shear.Probe.LocalTime
variable (L : Mesh) {δ : ℝ} (p : 0 < δ)

variable {φ : ℕ → ℕ} {v : ℝ → ℝ} (r : δ < 1)
  (l : realizes (scale L p) φ v) (h : bounded L φ δ)
include r l h

variable {u : ℝ → ℝ} {μ : Weights} (i : StrictMono φ) (l₀ : realizes L φ u)
  (rep : produces μ u)
include i l₀ rep

omit i in
theorem overlap {ν : Weights} (g : ∀ t : ℝ, 0 < t → moments ν t = v (1+t/δ)) :
    ∀ t, 0 ≤ t → moments μ t = (v (1/δ))⁻¹ * moments ν (1-δ+t) := by
  intro t a
  rw [g _ (by linarith),show 1+(1-δ+t)/δ = (1+t)/δ by field_simp; ring,← div_eq_inv_mul]
  rcases a.eq_or_lt with d|d
  · subst t
    rw [add_zero,div_self (live L p r l h).ne']
    simp [moments,kernel_at (le_refl (0:ℝ))]
  rw [moments_of rep d]
  have b := Channel.clock L (show 0 < 1+t by linarith)
  exact tendsto_nhds_unique (l₀ _ (by linarith) _ b) (ratio L p r l h (by linarith) b)

theorem compatible {t : ℝ} (a : δ < t) :
    Integrable (fun x => Real.exp (-t*energy x)) (original μ) ∧
      signal μ t = v (t/δ) / v (1/δ) := by
  obtain ⟨ν,g⟩ := stretch p (scale L p) i l
  have d := overlap L p r l h l₀ rep g
  have e := inv_pos.mpr (live L p r l h)
  have b : 0 < 1-δ+t-1 := by linarith
  refine ⟨finite_at e (sub_pos.mpr r) d b,?_⟩
  rw [earlier e (sub_pos.mpr r) d b,g _ b,show 1+(1-δ+t-1)/δ=t/δ by field_simp; ring,
    ← div_eq_inv_mul]

#print axioms overlap
#print axioms compatible
end ObliqueWilson.Time.Staple.Radius.Channel.Law.Origin
