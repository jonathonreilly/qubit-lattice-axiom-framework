import RadiusLawMeasure

/-! Construct one common compact spectral measure from each Wilson subsequential profile. Only strict positive delays past the reference are used. -/
noncomputable section
open MeasureTheory Finset Filter Topology
namespace ObliqueWilson.Time.Staple.Radius.Channel.Law

def after (a : ℝ) (u : ℝ → ℝ) (x : ℝ) := if 0 ≤ x then u (a+x) else 0

open Shear.Smear Shear.Probe Shear.Probe.LocalTime
variable (L : Mesh) {φ : ℕ → ℕ} {u : ℝ → ℝ} (i : StrictMono φ) (l : realizes L φ u)
include i l

theorem after_good {a : ℝ} (h : 1 < a) : Good (after a u) := by
  constructor
  · intro x
    by_cases b : 0 ≤ x
    · rw [after,if_pos b]
      exact range_limit L i l (by linarith)
    simp [after,b]
  · exact fun _ b => if_neg b.not_ge
  intro ι inst c s hs t ht
  let r := fun j => s j+a/2
  have e : ∀ j, 1/2 < r j := by
    intro j
    unfold r
    linarith only [hs j,h]
  have b : form c (after a u) s t = form c u r t := by
    refine sum_congr rfl fun j _ => sum_congr rfl fun k _ => ?_
    rw [after,if_pos (add_nonneg (add_nonneg (hs j) (hs k)) ht),
      show a+(s j+s k+t)=r j+r k+t by unfold r; ring]
  rw [b]
  exact (quadratic L c e i l ht ht).1

theorem approach : Tendsto (fun a => fill (after a u)) (𝓝[>] (1:ℝ)) (𝓝 (fill (after 1 u))) := by
  apply tendsto_pi_nhds.mpr
  intro x
  rcases lt_trichotomy x 0 with a|a|a
  · simp only [fill,if_neg a.ne,after,if_neg a.not_ge]
    exact tendsto_const_nhds
  · subst x
    simp only [fill]
    exact tendsto_const_nhds
  simp only [fill,if_neg a.ne',after,if_pos a.le]
  have h := regular L i l (show 1 < 1+x by linarith)
  exact (h.tendsto.comp (tendsto_id.add_const x)).mono_left nhdsWithin_le_nhds

theorem profile : ∃ μ : Weights, ∀ t : ℝ, 0 < t →
    u (1+t) = ∫ x : Base, x.val ^ t ∂(μ : Measure Base) := by
  have k : fill (after 1 u) ∈ Set.range moments := by
    apply closed_moments.mem_of_tendsto (approach L i l)
    filter_upwards [self_mem_nhdsWithin] with a h
    exact fill_good (after_good L i l h)
  obtain ⟨μ,b⟩ := k
  refine ⟨μ,fun t ht => ?_⟩
  have e := congrFun b t
  simp only [moments,kernel_at ht.le,fill,if_neg ht.ne',after,if_pos ht.le] at e
  exact e.symm

#print axioms after_good
#print axioms approach
#print axioms profile
end ObliqueWilson.Time.Staple.Radius.Channel.Law
