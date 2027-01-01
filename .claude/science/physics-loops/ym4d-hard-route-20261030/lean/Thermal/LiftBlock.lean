import Thermal.LiftNeighbour

/-! Simultaneously swap every component intersecting A. The total
number of faces switched can exceed any one period. -/

namespace GapChain.Thermal
open Wilson
noncomputable section

variable {N : Sides} {k : ℕ} {c : BitLink N} {A B : Plaquettes N}

def blockBox (k : ℕ) (A : Plaquettes N) (q : Site N × Plane) :=
  ∃ p ∈ A, faceBox k p q

theorem cluster_included {s t : Plaquettes N} (hs : linkedBy (cubeMoves N) s)
    (hc : s ⊆ fluxSupport c) (ht : isolated c t) (h : (s ∩ t).Nonempty) : s ⊆ t := by
  by_contra hn
  have hh : s ∩ t ⊂ s := ⟨Finset.inter_subset_left,fun he =>
    hn (he.trans Finset.inter_subset_right)⟩
  obtain ⟨x,hx,y,hy,hm,ha⟩ := hs.2 _ h hh
  exact hm (Finset.mem_inter.mpr ⟨hy,ht x (Finset.mem_inter.mp hx).2 y (hc hy) ha⟩)

theorem switch_join {z w : BitLink N} (hd : ∀ x ∈ fluxSupport w, x ∉ fluxSupport z) :
    fluxSupport (z+w) = fluxSupport z ∪ fluxSupport w := by
  ext x
  have he : bitAt (z+w) x = bitAt z x + bitAt w x := by
    simp only [bitAt,bitCurl,Pi.add_apply]
    abel
  simp only [support_mem,Finset.mem_union,he]
  by_cases h : bitAt w x = 0
  · simp [h]
  have hz := hd x ((support_mem w x).mpr h)
  rw [support_mem,not_not] at hz
  simp [hz,h]

theorem block_switch (hn : ∀ i, k ≤ N i) (h : ∀ p ∈ A, ¬longFlux k p c) :
    ∃ z : BitLink N, fluxSupport z ⊆ fluxSupport c ∧ isolated c (fluxSupport z) ∧
      (∀ p ∈ A, p ∈ fluxSupport c → p ∈ fluxSupport z) ∧
      (∀ q ∈ fluxSupport z, blockBox k A q) := by
  induction A using Finset.induction_on with
  | empty =>
    refine ⟨0,?_⟩
    have he : fluxSupport (0 : BitLink N) = ∅ := by
      ext x
      simp [support_mem,bitAt,bitCurl]
    simp [he,isolated]
  | @insert p A _ ih =>
    obtain ⟨z,hz,hi,ha,ht⟩ := ih (fun q hq => h _ (Finset.mem_insert_of_mem hq))
    have ht' (q) (hq : q ∈ fluxSupport z) : blockBox k (insert p A) q := by
      obtain ⟨x,hx,hb⟩ := ht _ hq
      exact ⟨x,Finset.mem_insert_of_mem hx,hb⟩
    by_cases hp : p ∈ fluxSupport c ∧ p ∉ fluxSupport z
    · obtain ⟨s,hl,hp',hd,hs⟩ := maximal_cluster (cubeMoves N) _ hp.1
      have hu : s.card < k := lt_of_not_ge fun he =>
        h p (Finset.mem_insert_self ..) ⟨s,hl,he,hp',hd⟩
      obtain ⟨w,hw⟩ := switch_component (c := c) (s := s) hs (fun i => hu.trans_le (hn i))
      have he : fluxSupport w = s := by
        ext r
        rw [support_mem,hw]
        by_cases hr : r ∈ s
        · rw [if_pos hr,← support_mem]
          exact iff_of_true (hd hr) hr
        simp [hr]
      refine ⟨z+w,?_⟩
      have hj : ∀ x ∈ fluxSupport w, x ∉ fluxSupport z := by
        rw [he]
        exact fun x hx hy => hp.2 (cluster_included hl hd hi
          ⟨x,Finset.mem_inter.mpr ⟨hx,hy⟩⟩ hp')
      rw [switch_join hj,he]
      refine ⟨Finset.union_subset hz hd,?_,?_,?_⟩
      · intro x hx y hy hr
        exact Finset.mem_union.mpr ((Finset.mem_union.mp hx).imp
          (fun hh => hi _ hh _ hy hr) (fun hh => hs _ hh _ hy hr))
      · intro x hx hy
        rcases Finset.mem_insert.mp hx with rfl|hx'
        · exact Finset.mem_union_right _ hp'
        exact Finset.mem_union_left _ (ha _ hx' hy)
      intro q hq
      rcases Finset.mem_union.mp hq with hz'|hs'
      · exact ht' _ hz'
      exact ⟨p,Finset.mem_insert_self ..,linked_inside hl hp' hu.le hs'⟩
    refine ⟨z,hz,hi,?_,ht'⟩
    intro x hx hy
    rcases Finset.mem_insert.mp hx with rfl|hx'
    · exact of_not_not (fun hh => hp ⟨hy,hh⟩)
    exact ha _ hx' hy

#print axioms cluster_included
#print axioms switch_join
#print axioms block_switch
end
end GapChain.Thermal
