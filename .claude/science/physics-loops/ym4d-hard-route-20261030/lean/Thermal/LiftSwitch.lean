import Thermal.LiftPair

namespace GapChain.Thermal
open Wilson MeasureTheory
noncomputable section

variable {N : Sides}

def separatedFaces (k : ℕ) (p q : Site N × Plane) :=
  ∀ s : Plaquettes N, linkedBy (cubeMoves N) s → p ∈ s → q ∈ s → k ≤ s.card

def longFlux (k : ℕ) (p : Site N × Plane) (c : BitLink N) :=
  ∃ s : Plaquettes N, linkedBy (cubeMoves N) s ∧ k ≤ s.card ∧ p ∈ s ∧ s ⊆ fluxSupport c

theorem separate_switch {k : ℕ} {p q : Site N × Plane} (hn : ∀ i, k ≤ N i)
    (h : separatedFaces k p q) {c : BitLink N} (hs : ¬ longFlux k p c)
    (hp : p ∈ fluxSupport c) :
    ∃ z : BitLink N, fluxSupport z ⊆ fluxSupport c ∧ p ∈ fluxSupport z ∧ q ∉ fluxSupport z := by
  obtain ⟨s,hl,hp',hd,hc⟩ := maximal_cluster (cubeMoves N) (fluxSupport c) hp
  have hu : s.card < k := lt_of_not_ge fun he => hs ⟨s,hl,he,hp',hd⟩
  obtain ⟨z,hz⟩ := switch_component (c := c) (s := s) hc (fun i => hu.trans_le (hn i))
  have he : fluxSupport z = s := by
    ext r
    rw [support_mem,hz]
    by_cases hr : r ∈ s
    · rw [if_pos hr,← support_mem]
      exact iff_of_true (hd hr) hr
    simp [hr]
  exact ⟨z,he ▸ hd,he ▸ hp',he ▸ (fun hq => (not_le.mpr hu) (h s hl hp' hq))⟩

def liftDiff (p : Site N × Plane) (c : BitLink N) (U : Config N) :=
  plaquetteValue U p - plaquetteValue (liftBy c U) p

def liftCost (β : ℝ) (p q : Site N × Plane) (c : BitLink N) :=
  ∫ U, liftPair β c U * (liftDiff p c U * liftDiff q c U) ∂haar N

theorem lift_short_zero {k : ℕ} {p q : Site N × Plane} (hn : ∀ i, k ≤ N i)
    (h : separatedFaces k p q) {c : BitLink N} (hs : ¬ longFlux k p c) (β : ℝ) :
    liftCost β p q c = 0 := by
  by_cases hp : p ∈ fluxSupport c
  · obtain ⟨z,hz,hp',hq⟩ := separate_switch hn h hs hp
    let f (U : Config N) := liftPair β c U * (liftDiff p c U * liftDiff q c U)
    have he : (fun U => f (liftBy z U)) = fun U => -f U := by
      funext U
      simp only [f,lift_pair_switch β hz,liftDiff,lift_value,if_pos hp',if_pos hp,if_neg hq]
      ring
    have hh := lift_integral z f
    rw [he,integral_neg] at hh
    change (∫ U, f U ∂haar N) = 0
    linarith only [hh]
  have ht (U : Config N) : liftDiff p c U = 0 := by simp [liftDiff,lift_value,hp]
  simp [liftCost,ht]

#print axioms separate_switch
#print axioms lift_short_zero
end
end GapChain.Thermal
