import Thermal.FaceOrder

namespace GapChain.Thermal
open Wilson
noncomputable section

variable {R : Box}

def openFace (u : List (Edge R)) (e : Edge R) (i : Fin 3) :=
  i ≠ e.2 ∧ (e.1,i) ∉ e :: u ∧ (spatialStep e.1 e.2,i) ∉ e :: u ∧
    (spatialStep e.1 i,e.2) ∉ e :: u

theorem face_along {hv : R.Valid} {x : Vertex R} {i d : Fin 3}
    (hx : x ≠ highSite hv) (hi : canRise x i) (hne : i ≠ d) :
    facePriority hv (spatialStep x i,d) < facePriority hv (x,d) := by
  have he : canRise (spatialStep x i) d ↔ canRise x d := by
    simp [canRise,spatialStep,hne.symm]
  have hl := rise_decrease x _ hi
  by_cases hd : canRise x d
  · simp only [facePriority,if_neg hx,if_pos hd,if_pos (he.mpr hd)]
    split <;> omega
  · simp only [facePriority,if_neg hx,if_neg hd,if_neg (he.not.mpr hd)]
    split <;> omega

theorem face_across {hv : R.Valid} {x : Vertex R} {i d : Fin 3}
    (hx : x ≠ highSite hv) (hi : canRise x i) (hne : i ≠ d) :
    facePriority hv (spatialStep x d,i) < facePriority hv (x,d) := by
  have he : canRise (spatialStep x d) i := by
    simpa [canRise,spatialStep,hne] using hi
  have hu := Finset.le_sup (f := topDistance) (Finset.mem_univ (spatialStep x d))
  simp only [facePriority,if_neg hx,if_pos he]
  by_cases hd : canRise x d
  · have hl := rise_decrease x _ hd
    rw [if_pos hd]
    split <;> omega
  · rw [if_neg hd]
    split <;> omega

theorem face_detour {hv : R.Valid} {u v : List (Edge R)} {e : Edge R}
    (h : faceOrder hv = u ++ e :: v) (hx : e.1 ≠ highSite hv) :
    openFace u e (rise e.1) := by
  rcases e with ⟨x,d⟩
  have ht : (x,rise x) ∈ treeEdges hv :=
    Finset.mem_image.mpr ⟨x,Finset.mem_erase.mpr ⟨hx,Finset.mem_univ x⟩,rfl⟩
  have hn : (x,rise x) ∉ faceOrder hv := by
    rw [(face_perm hv).mem_iff]
    simpa only [chordList,Finset.mem_toList,Finset.mem_compl,not_not] using ht
  have h₀ : (x,rise x) ∉ (x,d) :: u := by
    rw [h] at hn
    simp only [List.mem_append,List.mem_cons] at hn ⊢
    tauto
  have hne : rise x ≠ d := fun he => h₀ (by simp [he])
  have hi := can_rise hv x hx
  have keep (f : Edge R) (hf : facePriority hv f < facePriority hv (x,d)) :
      f ∉ (x,d) :: u := by
    intro hm
    rcases List.mem_cons.mp hm with rfl|hm
    · exact lt_irrefl _ hf
    · exact hf.not_ge (face_earlier h hm)
  exact ⟨hne,h₀,keep _ (face_across hx hi hne),keep _ (face_along hx hi hne)⟩

#print axioms face_along
#print axioms face_across
#print axioms face_detour
end
end GapChain.Thermal
