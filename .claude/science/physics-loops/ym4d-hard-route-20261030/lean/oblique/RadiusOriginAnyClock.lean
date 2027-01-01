import RadiusOriginOverlap

/-! Apply compatibility on every further subsequence to recover convergence at any time beyond the earlier bounded lag. -/
noncomputable section
open MeasureTheory Finset Filter Topology
namespace ObliqueWilson.Time.Staple.Radius.Channel.Law.Origin

open Shear.Smear Shear.Probe Shear.Probe.LocalTime
variable (L : Mesh) {δ : ℝ} (p : 0 < δ)

variable {φ : ℕ → ℕ} {ψ : ℕ → ℕ} {u : ℝ → ℝ}

theorem along_limit (l : realizes L φ u) (a : StrictMono ψ) : realizes L (φ ∘ ψ) u :=
  fun _ b _ h => (l _ b _ h).comp a.tendsto_atTop

theorem along_bound (h : bounded L φ δ) (a : StrictMono ψ) : bounded L (φ ∘ ψ) δ := by
  obtain ⟨c,q,e⟩ := h
  exact ⟨c,q,a.tendsto_atTop.eventually e⟩

variable {μ : Weights} (i : StrictMono φ) (l : realizes L φ u) (rep : produces μ u)
  (r : δ < 1) (h : bounded L φ δ) {t : ℝ} (a : δ < t)
include p i l rep r h a

theorem finite_from_bound : Integrable (fun x => Real.exp (-t*energy x)) (original μ) := by
  obtain ⟨ρ,d,v,e⟩ := along (scale L p) φ i
  exact (compatible L p r e (along_bound L h d) (i.comp d) (along_limit L l d) rep a).1

theorem earlier_limit {k : ℕ → ℕ} (x : Averages.AtTime L k t) :
    Tendsto (fun n => value L (φ n) (k (φ n))) atTop (𝓝 (signal μ t)) := by
  apply Metric.tendsto_nhds.mpr
  intro ε ep
  by_contra z
  have f : ∃ᶠ n in atTop, ¬ dist (value L (φ n) (k (φ n))) (signal μ t) < ε := by
    simpa only [Filter.Frequently,not_not] using z
  obtain ⟨ρ,s,w⟩ := Nat.exists_strictMono_subsequence (frequently_atTop'.mp f)
  obtain ⟨τ,d,v,e⟩ := along (scale L p) _ (i.comp s)
  have b := along_bound L (along_bound L h s) d
  have c := compatible L p r e b ((i.comp s).comp d)
    (along_limit L (along_limit L l s) d) rep a
  have y := ratio L p r e b a x
  rw [← c.2] at y
  obtain ⟨n,o⟩ := (Metric.tendsto_nhds.mp y ε ep).exists
  exact w (τ n) o

#print axioms along_limit
#print axioms along_bound
#print axioms finite_from_bound
#print axioms earlier_limit
end ObliqueWilson.Time.Staple.Radius.Channel.Law.Origin
