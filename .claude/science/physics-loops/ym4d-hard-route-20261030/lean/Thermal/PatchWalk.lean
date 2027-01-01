import Mathlib

/-! A connected set of m vertices can be visited in 2(m−1) moves.
An edge requires a move in each direction. Moves may have repetitions. -/

namespace GapChain.Thermal
noncomputable section
variable {X : Type} [DecidableEq X]

abbrev Moves (X : Type) := X → Fin 512 → X

def linkedBy (d : Moves X) (s : Finset X) : Prop :=
  s.Nonempty ∧ ∀ t : Finset X, t.Nonempty → t ⊂ s →
    ∃ x ∈ t, ∃ y ∈ s, y ∉ t ∧ (∃ a, d x a = y) ∧ ∃ b, d y b = x

def visitedBy (d : Moves X) (x : X) : List (Fin 512) → Finset X
  | [] => {x}
  | a :: w => insert x (visitedBy d (d x a) w)

theorem walk_splice (d : Moves X) (x y : X) (a b : Fin 512)
    (ha : d x a = y) (hb : d y b = x) (w : List (Fin 512))
    (z : X) (hx : x ∈ visitedBy d z w) :
    ∃ v : List (Fin 512), v.length = w.length + 2 ∧
      visitedBy d z v = insert y (visitedBy d z w) := by
  induction w generalizing z with
  | nil =>
    simp only [visitedBy,Finset.mem_singleton] at hx
    subst z
    exact ⟨[a,b],rfl,by simp [visitedBy,ha,hb]⟩
  | cons c w ih =>
    rw [visitedBy,Finset.mem_insert] at hx
    rcases hx with rfl|hx
    · exact ⟨a :: b :: c :: w,rfl,by simp [visitedBy,ha,hb,Finset.insert_comm]⟩
    obtain ⟨v,hv,he⟩ := ih (d z c) hx
    exact ⟨c :: v,by simp [hv],by rw [visitedBy,he,visitedBy,Finset.insert_comm]⟩

theorem walk_from {d : Moves X} {s : Finset X} (hs : linkedBy d s) {z : X} (hz : z ∈ s) :
    ∃ w : List (Fin 512), w.length = 2*(s.card-1) ∧ visitedBy d z w = s := by
  have hc (k : ℕ) (hk : k+1 ≤ s.card) :
      ∃ w : List (Fin 512), w.length = 2*k ∧ visitedBy d z w ⊆ s ∧
        (visitedBy d z w).card = k+1 := by
    induction k with
    | zero => exact ⟨[],rfl,by simp [visitedBy,hz],by simp [visitedBy]⟩
    | succ k ih =>
      obtain ⟨w,hw,ht,he⟩ := ih (by omega)
      have hlt : visitedBy d z w ⊂ s :=
        ⟨ht,fun h => by have := Finset.card_le_card h; omega⟩
      obtain ⟨x,hx,y,hy,hn,⟨a,ha⟩,b,hb⟩ :=
        hs.2 _ (Finset.card_pos.mp (by omega)) hlt
      obtain ⟨v,hv,hu⟩ := walk_splice d x y a b ha hb w z hx
      exact ⟨v,by omega,hu ▸ Finset.insert_subset hy ht,by rw [hu,Finset.card_insert_of_notMem hn,he]⟩
  have hpos := Finset.card_pos.mpr hs.1
  obtain ⟨w,hw,ht,he⟩ := hc (s.card-1) (by omega)
  exact ⟨w,hw,Finset.eq_of_subset_of_card_le ht (by omega)⟩

theorem walk_cover {d : Moves X} {s : Finset X} (hs : linkedBy d s) :
    ∃ z : X, ∃ w : List (Fin 512), w.length = 2*(s.card-1) ∧ visitedBy d z w = s := by
  obtain ⟨z,hz⟩ := hs.1
  exact ⟨z,walk_from hs hz⟩

variable [Fintype X]

def linkedSets (d : Moves X) : Finset (Finset X) := by
  classical
  exact Finset.univ.filter (linkedBy d)

omit [DecidableEq X] in
theorem mem_linkedSets (d : Moves X) (s : Finset X) :
    s ∈ linkedSets d ↔ linkedBy d s := by
  classical
  simp [linkedSets]

theorem walk_count (d : Moves X) (m : ℕ) :
    ((linkedSets d).filter (fun s => s.card = m)).card ≤ Fintype.card X * 512^(2*m) := by
  let f (z : X × (Fin (2*(m-1)) → Fin 512)) := visitedBy d z.1 (List.ofFn z.2)
  have h : (linkedSets d).filter (fun s => s.card = m) ⊆ Finset.univ.image f := by
    intro s hs
    obtain ⟨hs,hm⟩ := Finset.mem_filter.mp hs
    obtain ⟨z,w,hw,he⟩ := walk_cover ((mem_linkedSets d s).mp hs)
    rw [hm] at hw
    suffices h : ∃ v : Fin (2*(m-1)) → Fin 512, List.ofFn v = w by
      obtain ⟨v,hv⟩ := h
      exact Finset.mem_image.mpr ⟨(z,v),Finset.mem_univ _,by simp only [f,hv,he]⟩
    rw [← hw]
    exact ⟨w.get,List.ofFn_get w⟩
  refine (Finset.card_le_card h).trans (Finset.card_image_le.trans ?_)
  rw [Finset.card_univ,Fintype.card_prod,Fintype.card_fun,Fintype.card_fin,Fintype.card_fin]
  exact Nat.mul_le_mul_left _ (Nat.pow_le_pow_right (by decide) (by omega))

def rootedSets (d : Moves X) (p : X) := (linkedSets d).filter (fun s => p ∈ s)

theorem root_count (d : Moves X) (p : X) (m : ℕ) :
    ((rootedSets d p).filter (fun s => s.card = m)).card ≤ 1 * 512^(2*m) := by
  let f (v : Fin (2*(m-1)) → Fin 512) := visitedBy d p (List.ofFn v)
  have h : (rootedSets d p).filter (fun s => s.card = m) ⊆ Finset.univ.image f := by
    intro s hs
    obtain ⟨hs,hm⟩ := Finset.mem_filter.mp hs
    obtain ⟨hc,hp⟩ := Finset.mem_filter.mp hs
    obtain ⟨w,hw,he⟩ := walk_from ((mem_linkedSets d s).mp hc) hp
    rw [hm] at hw
    suffices h : ∃ v : Fin (2*(m-1)) → Fin 512, List.ofFn v = w by
      obtain ⟨v,hv⟩ := h
      exact Finset.mem_image.mpr ⟨v,Finset.mem_univ _,by simp only [f,hv,he]⟩
    rw [← hw]
    exact ⟨w.get,List.ofFn_get w⟩
  refine (Finset.card_le_card h).trans (Finset.card_image_le.trans ?_)
  rw [Finset.card_univ,Fintype.card_fun,Fintype.card_fin,Fintype.card_fin,one_mul]
  exact Nat.pow_le_pow_right (by decide) (by omega)

#print axioms walk_splice
#print axioms walk_from
#print axioms walk_cover
#print axioms mem_linkedSets
#print axioms walk_count
#print axioms root_count
end
end GapChain.Thermal
