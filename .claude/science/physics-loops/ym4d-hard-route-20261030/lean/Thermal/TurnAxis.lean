import Thermal.TurnHidden
import Thermal.FaceOrder

namespace GapChain.Thermal
open Wilson
noncomputable section

variable {R : Box}

def onAxis (x : Vertex R) (d : Fin 3) :=
  ∀ j, j ≠ d → (x j).val + 1 = spatialSides R j

open Classical in
def axisSet (R : Box) (d : Fin 3) (m : ℕ) : Finset (Edge R) :=
  Finset.univ.filter fun e => e.2 = d ∧ onAxis e.1 d ∧ (e.1 d).val < m

theorem axis_mem {e : Edge R} {d : Fin 3} {m : ℕ} :
    e ∈ axisSet R d m ↔ e.2 = d ∧ onAxis e.1 d ∧ (e.1 d).val < m := by
  simp [axisSet]

theorem axis_straight (R : Box) (d : Fin 3) (m : ℕ) : straight (axisSet R d m) d :=
  fun _ h => ⟨(axis_mem.mp h).1,(axis_mem.mp h).2.1⟩

theorem axis_card (R : Box) (d : Fin 3) (m : ℕ) : (axisSet R d m).card ≤ m := by
  let f (e : Edge R) := (e.1 d).val
  have hi : Set.InjOn f (axisSet R d m) := by
    intro e he a ha h
    obtain ⟨hd,hx,_⟩ := axis_mem.mp he
    obtain ⟨hd',hy,_⟩ := axis_mem.mp ha
    refine Prod.ext ?_ (hd.trans hd'.symm)
    funext j
    by_cases hj : j = d
    · subst j; exact Fin.ext h
    apply Fin.ext
    have := hx j hj
    have := hy j hj
    omega
  rw [← Finset.card_image_of_injOn hi]
  have hh : (axisSet R d m).image f ⊆ Finset.range m := by
    intro x hx
    obtain ⟨e,he,rfl⟩ := Finset.mem_image.mp hx
    exact Finset.mem_range.mpr (axis_mem.mp he).2.2
  exact (Finset.card_le_card hh).trans_eq (Finset.card_range _)

theorem top_val (hv : R.Valid) (d : Fin 3) :
    (highSite hv d).val + 1 = spatialSides R d := by
  have := room hv d
  simp only [highSite]
  omega

theorem axis_tree (hv : R.Valid) {d : Fin 3} {x : Vertex R} (ha : onAxis x d)
    (hx : x ≠ highSite hv) : (x,d) ∉ faceOrder hv := by
  have hr : rise x = d := by
    by_contra hn
    have := ha _ hn
    have hh := can_rise hv x hx
    unfold canRise at hh
    omega
  rw [(face_perm hv).mem_iff]
  simp [chordList,treeEdges,hx,hr]

theorem axis_visible (hv : R.Valid) {d : Fin 3} {m : ℕ} (hm : m < spatialSides R d) :
    ∀ e ∈ faceOrder hv, e ∉ axisSet R d m := by
  rintro ⟨x,i⟩ he ha
  obtain ⟨hi,hx,hn⟩ := axis_mem.mp ha
  change i = d at hi
  subst i
  refine axis_tree hv hx ?_ he
  intro h
  change x = highSite hv at h
  change (x d).val < m at hn
  rw [h] at hn
  have := top_val hv d
  omega

#print axioms axis_mem
#print axioms axis_straight
#print axioms axis_card
#print axioms top_val
#print axioms axis_tree
#print axioms axis_visible
end
end GapChain.Thermal
