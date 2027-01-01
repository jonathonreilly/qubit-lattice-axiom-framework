import Thermal.LiftDistance

namespace GapChain.Thermal
open Wilson
noncomputable section
variable {N : Sides} {p : Site N × Plane} {k : ℕ} {β : ℝ}

def faceBox (k : ℕ) (p q : Site N × Plane) :=
  ∀ i, cyclicGap (p.1 i) (q.1 i) < k

def traceMatch (k : ℕ) (p : Site N × Plane) (U V : Config N) :=
  ∀ q, faceBox k p q → plaquetteValue U q = plaquetteValue V q

theorem same_box (hk : 0 < k) (p : Site N × Plane) : faceBox k p p :=
  fun i => by rw [cyclic_self]; exact hk

theorem linked_inside {s : Plaquettes N} (hs : linkedBy (cubeMoves N) s)
    (hp : p ∈ s) (hc : s.card ≤ k) {q : Site N × Plane} (hq : q ∈ s) : faceBox k p q :=
  fun i => (coordinate_separation i p q s hs hp hq).trans hc

theorem grow_cluster {X : Type} [DecidableEq X] {d : Moves X} {s : Finset X}
    (hs : linkedBy d s) {x : X} (hx : x ∈ s) (hk : 0 < k) (hm : k ≤ s.card) :
    ∃ t : Finset X, linkedBy d t ∧ x ∈ t ∧ t ⊆ s ∧ t.card = k := by
  induction k with
  | zero => omega
  | succ n ih =>
    by_cases h : n = 0
    · subst n
      refine ⟨{x},?_,Finset.mem_singleton_self _,Finset.singleton_subset_iff.mpr hx,
        Finset.card_singleton _⟩
      refine ⟨Finset.singleton_nonempty x,?_⟩
      rintro t ⟨y,hy⟩ ht
      have he : y = x := Finset.mem_singleton.mp (ht.1 hy)
      exact (ht.2 (Finset.singleton_subset_iff.mpr (he ▸ hy))).elim
    obtain ⟨t,ht,hxt,hsub,hc⟩ := ih (by omega) (by omega)
    obtain ⟨y,hy,z,hz,hz',ha⟩ := hs.2 t ht.1
      ⟨hsub,fun h => by have := Finset.card_le_card h; omega⟩
    exact ⟨insert z t,linked_insert ht hy ha,Finset.mem_insert_of_mem hxt,
      Finset.insert_subset hz hsub,by rw [Finset.card_insert_of_notMem hz',hc]⟩

theorem trace_lift {U V : Config N} (h : traceMatch k p U V) (c : BitLink N) :
    traceMatch k p (liftBy c U) (liftBy c V) := by
  intro q hq
  rw [lift_value,lift_value,h q hq]

theorem long_mismatch {U V : Config N} (hb : 64 ≤ β) (hk : 0 < k)
    (h : traceMatch k p U V) {c : BitLink N} (hc : longFlux k p c)
    (hu : U ∈ liftRegion β k p) : liftBy c V ∉ liftRegion β k p := by
  intro hv
  obtain ⟨s,hs,hm,hp,hd⟩ := hc
  obtain ⟨t,ht,hp',he,hk'⟩ := grow_cluster hs hp hk hm
  have hh (q) (hq : q ∈ t) :
      (1 - plaquetteValue U q) + (1 - plaquetteValue (liftBy c V) q) = 2 := by
    rw [lift_value,if_pos (hd (he hq)),h _ (linked_inside ht hp' hk'.le hq)]
    ring
  have hx : totalLoss t U + totalLoss t (liftBy c V) = 2*t.card := by
    unfold plaquetteValue at hh
    rw [totalLoss,totalLoss,← Finset.sum_add_distrib,Finset.sum_congr rfl hh,
      Finset.sum_const,nsmul_eq_mul,mul_comm]
  linarith only [hx,lift_loss_lt hb hu ht hp' hk'.ge,lift_loss_lt hb hv ht hp' hk'.ge]

#print axioms same_box
#print axioms linked_inside
#print axioms grow_cluster
#print axioms trace_lift
#print axioms long_mismatch
end
end GapChain.Thermal
