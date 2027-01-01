import Thermal.FacePath

namespace GapChain.Thermal
open Wilson
noncomputable section

variable {R : Box}

theorem face_length (hv : R.Valid) :
    (faceOrder hv).length = 2 * Fintype.card (Vertex R) + 1 :=
  (face_perm hv).length_eq.trans (chord_count hv)

theorem face_nodup (hv : R.Valid) : (faceOrder hv).Nodup :=
  (face_perm hv).nodup_iff.mpr (Finset.nodup_toList _)

theorem face_three (hv : R.Valid) :
    ((faceOrder hv).filter fun e => decide (e.1 = highSite hv)).length = 3 := by
  have ht (d : Fin 3) : (highSite hv,d) ∈ faceOrder hv := by
    rw [(face_perm hv).mem_iff]
    simp [chordList,treeEdges]
  have he : ((faceOrder hv).filter fun e => decide (e.1 = highSite hv)).toFinset =
      Finset.univ.image fun d : Fin 3 => (highSite hv,d) := by
    ext ⟨x,d⟩
    by_cases hx : x = highSite hv
    · subst x; simp [ht]
    · simp [hx,Ne.symm hx]
  have hi : Function.Injective (fun d : Fin 3 => (highSite hv,d)) :=
    fun _ _ h => (Prod.mk.inj h).2
  rw [← List.toFinset_card_of_nodup ((face_nodup hv).filter _),he,
    Finset.card_image_of_injective _ hi,Finset.card_univ,Fintype.card_fin]

theorem face_local (hv : R.Valid) :
    ((faceOrder hv).filter fun e => decide (e.1 ≠ highSite hv)).length =
      2 * Fintype.card (Vertex R) - 2 := by
  have split (s : List (Edge R)) :
      (s.filter fun e => decide (e.1 = highSite hv)).length +
      (s.filter fun e => decide (e.1 ≠ highSite hv)).length = s.length := by
    induction s with
    | nil => rfl
    | cons e s ih =>
      simp only [ne_eq,decide_not] at ih ⊢
      by_cases he : e.1 = highSite hv <;> simp [he] <;> omega
  have h := split (faceOrder hv)
  rw [face_three,face_length] at h
  omega

#print axioms face_length
#print axioms face_nodup
#print axioms face_three
#print axioms face_local
end
end GapChain.Thermal
