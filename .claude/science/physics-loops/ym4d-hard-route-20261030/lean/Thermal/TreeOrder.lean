import Thermal.GaugeForest

namespace GapChain.Thermal
open Wilson
noncomputable section

variable {R : Box}

theorem room (hv : R.Valid) (i : Fin 3) : 0 < spatialSides R i := by
  obtain ⟨hx,hy,hz⟩ := hv
  fin_cases i <;> simp [spatialSides] <;> omega

def highSite (hv : R.Valid) : Vertex R := fun i =>
  ⟨spatialSides R i - 1,by have := room hv i; omega⟩

def canRise (x : Vertex R) (i : Fin 3) := (x i).val + 1 < spatialSides R i

open Classical in
def rise (x : Vertex R) : Fin 3 :=
  if h : ∃ i, canRise x i then h.choose else 0

theorem can_rise (hv : R.Valid) (x : Vertex R) (h : x ≠ highSite hv) : canRise x (rise x) := by
  have he : ∃ i, canRise x i := by
    by_contra! hn
    apply h
    funext i
    apply Fin.ext
    change (x i).val = spatialSides R i - 1
    have hi := hn i
    unfold canRise at hi
    have hx := (x i).isLt
    omega
  rw [rise,dif_pos he]
  exact he.choose_spec

def topDistance (x : Vertex R) := ∑ i, (spatialSides R i - (x i).val)

theorem rise_decrease (x : Vertex R) (d : Fin 3) (h : canRise x d) :
    topDistance (spatialStep x d) < topDistance x := by
  have hn := (x d).isLt
  unfold canRise at h
  let : NeZero (spatialSides R d) := ⟨by omega⟩
  have he : (spatialStep x d d).val = (x d).val+1 := by
    have ho : (1 : Fin (spatialSides R d)).val = 1 % spatialSides R d := rfl
    rw [show spatialStep x d d = x d + 1 by simp [spatialStep,finRotate_apply],
      Fin.val_add,ho,Nat.add_mod_mod,Nat.mod_eq_of_lt h]
  unfold topDistance
  apply Finset.sum_lt_sum
  · intro j _
    by_cases hj : j = d
    · subst j; rw [he]; omega
    simp [spatialStep,hj]
  · exact ⟨d,Finset.mem_univ _,by rw [he]; omega⟩

def treeEdges (hv : R.Valid) : Finset (Edge R) :=
  (Finset.univ.erase (highSite hv)).image (fun x => (x,rise x))

def chordList (hv : R.Valid) := ((treeEdges hv)ᶜ).toList

theorem chord_down (hv : R.Valid) : pointsDown (chordList hv) := by
  have he (x : Vertex R) (d : Fin 3) (h : (x,d) ∉ chordList hv) :
      x ≠ highSite hv ∧ rise x = d := by
    have hm : (x,d) ∈ treeEdges hv := by simpa [chordList] using h
    obtain ⟨y,hy,he⟩ := Finset.mem_image.mp hm
    obtain ⟨rfl,rfl⟩ := Prod.mk.inj he
    exact ⟨(Finset.mem_erase.mp hy).1,rfl⟩
  refine ⟨topDistance,?_,fun x d j hd hj => (he x d hd).2.symm.trans (he x j hj).2⟩
  intro x d hd
  obtain ⟨hx,rfl⟩ := he x d hd
  exact rise_decrease x _ (can_rise hv x hx)

theorem chord_count (hv : R.Valid) :
    (chordList hv).length = 2 * Fintype.card (Vertex R) + 1 := by
  have hi : Function.Injective (fun x : Vertex R => (x,rise x)) :=
    fun _ _ h => (Prod.mk.inj h).1
  have hp : 0 < Fintype.card (Vertex R) := Fintype.card_pos_iff.mpr ⟨highSite hv⟩
  rw [chordList,Finset.length_toList,Finset.card_compl,treeEdges,
    Finset.card_image_of_injective _ hi,Finset.card_erase_of_mem (Finset.mem_univ _),
    Finset.card_univ,Fintype.card_prod,Fintype.card_fin]
  omega

#print axioms room
#print axioms can_rise
#print axioms rise_decrease
#print axioms chord_down
#print axioms chord_count
end
end GapChain.Thermal
