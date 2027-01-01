import Thermal.LiftBlock
import Thermal.LiftStability

namespace GapChain.Thermal
open Wilson
noncomputable section

variable {N : Sides} {k : ℕ} {A : Plaquettes N} {U V : Config N}
variable {f g : Config N → ℝ}

def seesBlock (A : Plaquettes N) (f : Config N → ℝ) :=
  ∀ X Y, (∀ p ∈ A, plaquetteValue X p = plaquetteValue Y p) → f X = f Y

def seesOutside (k : ℕ) (A : Plaquettes N) (g : Config N → ℝ) :=
  ∀ z : BitLink N, (∀ q ∈ fluxSupport z, blockBox k A q) → ∀ X, g (liftBy z X) = g X

theorem outside_block {B : Plaquettes N} (hg : seesBlock B g)
    (hs : ∀ p ∈ A, ∀ q ∈ B, ¬faceBox k p q) : seesOutside k A g := by
  intro z hz X
  refine hg _ _ fun q hq => (lift_value z X q).trans (if_neg ?_)
  intro he
  obtain ⟨p,hp,hh⟩ := hz q he
  exact hs p hp q hq hh

def blockTerm (β : ℝ) (f g : Config N → ℝ) (c : BitLink N) (X Y : Config N) :=
  density β X * density β (liftBy c Y) * ((f X - f (liftBy c Y)) * g X)

theorem block_flip (β : ℝ) (hk : 0 < k) (hf : seesBlock A f) (hg : seesOutside k A g)
    (h : ∀ p ∈ A, traceMatch k p U V) {z c : BitLink N} (hz : fluxSupport z ⊆ fluxSupport c)
    (ha : ∀ p ∈ A, p ∈ fluxSupport c → p ∈ fluxSupport z)
    (ht : ∀ q ∈ fluxSupport z, blockBox k A q) :
    blockTerm β f g c (liftBy z U) (liftBy z V) = -blockTerm β f g c U V := by
  have he (q) (hq : q ∈ fluxSupport z) : plaquetteValue U q = plaquetteValue V q := by
    obtain ⟨p,hp,hh⟩ := ht q hq
    exact h p hp q hh
  have hs (q : Site N × Plane) :
      (1 - plaquetteValue (liftBy z U) q) + (1 - plaquetteValue (liftBy c (liftBy z V)) q) =
      (1 - plaquetteValue U q) + (1 - plaquetteValue (liftBy c V) q) := by
    by_cases hq : q ∈ fluxSupport z
    · simp only [lift_value,if_pos hq,if_pos (hz hq),he q hq]
      ring
    simp only [lift_value,if_neg hq]
  have hw : action (liftBy z U) + action (liftBy c (liftBy z V)) =
      action U + action (liftBy c V) := by
    simp only [action_eq_geometric,← Finset.sum_add_distrib]
    exact Finset.sum_congr rfl fun x _ => Finset.sum_congr rfl fun q _ => hs (x,q)
  have h₁ : f (liftBy z U) = f (liftBy c V) := by
    refine hf _ _ fun p hp => ?_
    rw [lift_value,lift_value,h p hp p (same_box hk p)]
    by_cases hc : p ∈ fluxSupport c
    · rw [if_pos hc,if_pos (ha p hp hc)]
    rw [if_neg hc,if_neg (mt (@hz p) hc)]
  have h₂ : f (liftBy c (liftBy z V)) = f U := by
    refine hf _ _ fun p hp => ?_
    by_cases hc : p ∈ fluxSupport c
    · simp only [lift_value,if_pos hc,if_pos (ha p hp hc),neg_neg,h p hp p (same_box hk p)]
    simp only [lift_value,if_neg hc,if_neg (mt (@hz p) hc),h p hp p (same_box hk p)]
  rw [blockTerm,blockTerm,h₁,h₂,hg z ht]
  simp only [density,← Real.exp_add,← mul_add,hw]
  ring

theorem block_cancel (β : ℝ) (hk : 0 < k) (hn : ∀ i, k ≤ N i)
    (hf : seesBlock A f) (hg : seesOutside k A g) (h : ∀ p ∈ A, traceMatch k p U V)
    {c : BitLink N} (hc : ∀ p ∈ A, ¬longFlux k p c) :
    ∑ a, blockTerm β f g c (liftBy a U) (liftBy a V) = 0 := by
  obtain ⟨z,hz,_,ha,ht⟩ := block_switch hn hc
  let F (a : BitLink N) := blockTerm β f g c (liftBy a U) (liftBy a V)
  have he (a : BitLink N) : F (Equiv.addLeft z a) = -F a := by
    change blockTerm β f g c (liftBy (z+a) U) (liftBy (z+a) V) = _
    rw [← lift_twice,← lift_twice]
    exact block_flip β hk hf hg (fun p hp => trace_lift (h p hp) a) hz ha ht
  have hh := Equiv.sum_comp (Equiv.addLeft z) F
  rw [Finset.sum_congr rfl (fun a _ => he a),Finset.sum_neg_distrib] at hh
  change ∑ a, F a = 0
  linarith only [hh]

#print axioms outside_block
#print axioms block_flip
#print axioms block_cancel
end
end GapChain.Thermal
