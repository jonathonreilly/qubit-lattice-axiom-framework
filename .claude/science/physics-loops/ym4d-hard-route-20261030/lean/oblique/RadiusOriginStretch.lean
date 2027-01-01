import RadiusOriginUntilting

/-! A change of time unit preserves compact representability, including the possible instantaneous part. -/
noncomputable section
open MeasureTheory Finset Filter Topology
namespace ObliqueWilson.Time.Staple.Radius.Channel.Law.Origin

variable {δ : ℝ} (p : 0 < δ)
include p

theorem change_unit {f : ℝ → ℝ} (h : Good f) : Good (fun x => f (x/δ)) := by
  refine ⟨fun _ => h.range _,fun _ x => h.neg _ (div_neg_of_neg_of_pos x p),?_⟩
  intro ι inst c s hs t a
  have r := h.gram _ c (fun j => s j/δ) (fun j => div_nonneg (hs j) p.le)
    _ (div_nonneg a p.le)
  simpa only [form,add_div] using r

open Shear.Smear Shear.Probe Shear.Probe.LocalTime
variable (L : Mesh) {φ : ℕ → ℕ} {u : ℝ → ℝ} (i : StrictMono φ) (l : realizes L φ u)
include i l


theorem stretch : ∃ ν : Weights, ∀ t : ℝ, 0 < t → moments ν t = u (1+t/δ) := by
  have d : Tendsto (fun r x => fill (fun y => after r u (y/δ)) x) (𝓝[>] (1:ℝ))
      (𝓝 (fill (fun y => after 1 u (y/δ)))) := by
    apply tendsto_pi_nhds.mpr
    intro x
    have z : x/δ = 0 ↔ x = 0 := by simp [div_eq_zero_iff,p.ne']
    simpa only [fill,z] using tendsto_pi_nhds.mp (approach L i l) (x/δ)
  have k : fill (fun y => after 1 u (y/δ)) ∈ Set.range moments := by
    apply closed_moments.mem_of_tendsto d
    filter_upwards [self_mem_nhdsWithin] with a h
    exact fill_good (change_unit p (after_good L i l h))
  obtain ⟨ν,b⟩ := k
  refine ⟨ν,fun t a => ?_⟩
  rw [b,fill,if_neg a.ne',after,if_pos (div_pos a p).le]

#print axioms change_unit
#print axioms stretch
end ObliqueWilson.Time.Staple.Radius.Channel.Law.Origin
