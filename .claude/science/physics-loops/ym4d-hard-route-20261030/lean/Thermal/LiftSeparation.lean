import Thermal.LiftRate

/-! Separation of the actual link supports of the replacements.
Each block needs at most k extra lattice steps per coordinate. -/

namespace GapChain.Thermal
open Wilson
noncomputable section

variable {N : Sides} {k : ℕ} {A B : Plaquettes N}

def gaps {N : Sides} (k : ℕ) (x y : Site N) := ∃ i, k ≤ cyclicGap (x i) (y i)

theorem cyclic_symm {n : ℕ} (a b : Fin n) : cyclicGap a b = cyclicGap b a := by
  simp only [cyclicGap,add_comm]

theorem cyclic_triangle {n : ℕ} (a b c : Fin n) :
    cyclicGap a c ≤ cyclicGap a b + cyclicGap b c := by
  simp only [cyclicGap]
  omega

theorem link_near {e : Link N} (h : e ∈ blockLinks k A) :
    ∃ p ∈ A, ∀ i, cyclicGap (p.1 i) (e.1 i) ≤ k := by
  obtain ⟨p,hp,q,hq,he⟩ := h
  refine ⟨p,hp,fun i => ?_⟩
  rcases he with he|⟨j,he⟩
  · rw [he]
    exact (hq i).le
  rw [he,step]
  split
  · exact (cyclic_next (p.1 i) (q.1 i)).1.trans (hq i)
  exact (hq i).le

theorem link_separation (h : ∀ p ∈ A, ∀ q ∈ B, gaps (3*k) p.1 q.1) :
    ∀ e ∈ blockLinks k A, ∀ l ∈ blockLinks k B, gaps k e.1 l.1 := by
  intro e he l hl
  obtain ⟨p,hp,hx⟩ := link_near he
  obtain ⟨q,hq,hy⟩ := link_near hl
  obtain ⟨i,hi⟩ := h p hp q hq
  refine ⟨i,?_⟩
  have h₁ := cyclic_triangle (p.1 i) (e.1 i) (q.1 i)
  have h₂ := cyclic_triangle (e.1 i) (l.1 i) (q.1 i)
  rw [cyclic_symm (l.1 i) (q.1 i)] at h₂
  have := hx i
  have := hy i
  omega

def localInvariant (E : Set (Link N)) (F : Config N → ℝ) :=
  Continuous F ∧ (∀ U, |F U| ≤ 1) ∧
    (∀ g U, F (siteGauge g U) = F U) ∧
    ∀ z U V, (∀ e ∈ E, U e = liftBy z V e) → F U = F V

theorem local_invariant (β : ℝ) (k : ℕ) {f : C(Config N,ℝ)}
    (hf : seesBlock A f) (hf' : ∀ U, |f U| ≤ 1) :
    localInvariant (blockLinks k A) (localBlock β k A f) :=
  ⟨local_block_cont ..,local_block_bound β k A hf',local_block_gauge β k hf,
    fun _ _ _ h => local_block_eq h β f⟩

#print axioms cyclic_symm
#print axioms cyclic_triangle
#print axioms link_near
#print axioms link_separation
#print axioms local_invariant
end
end GapChain.Thermal
