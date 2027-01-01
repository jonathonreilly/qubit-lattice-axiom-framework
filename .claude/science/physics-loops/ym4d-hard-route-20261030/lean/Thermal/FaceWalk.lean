import Thermal.WalkRegion

/-! The 96 possible choices of a corner, new plane and new corner
cover all plaquettes sharing at least one vertex with the first. -/

namespace GapChain.Thermal
open Wilson
noncomputable section
variable {N : Sides}

def stepBijection (N : Sides) (i : Dir) : Equiv.Perm (Site N) where
  toFun x := step x i
  invFun y k := if k = i then (finRotate (N k)).symm (y k) else y k
  left_inv x := by
    funext k
    by_cases h : k = i
    · simp only [step,if_pos h,Equiv.symm_apply_apply]
    · simp only [step,if_neg h]
  right_inv x := by
    funext k
    by_cases h : k = i
    · simp only [step,if_pos h,Equiv.apply_symm_apply]
    · simp only [step,if_neg h]

def corners (N : Sides) (p : Plane) (c : Fin 4) : Equiv.Perm (Site N) :=
  ![Equiv.refl _, stepBijection N p.val.1, stepBijection N p.val.2,
    (stepBijection N p.val.1).trans (stepBijection N p.val.2)] c

def commonVertex (p q : Site N × Plane) :=
  ∃ i j, corners N p.2 i p.1 = corners N q.2 j q.1

abbrev CornerMove := Fin 4 × Plane × Fin 4

def cornerCode : CornerMove ↪ Fin 512 :=
  Classical.choice (Function.Embedding.nonempty_of_card_le (by
    unfold CornerMove
    rw [Fintype.card_prod,Fintype.card_prod,show Fintype.card Plane = 6 by decide]
    norm_num))

def faceMoves (N : Sides) : Moves (Site N × Plane) := fun p k =>
  let : Nonempty CornerMove := ⟨0,⟨(0,1),by decide⟩,0⟩
  let r := Function.invFun cornerCode k
  ((corners N r.2.1 r.2.2).symm (corners N p.2 r.1 p.1),r.2.1)

theorem vertex_move (p q : Site N × Plane) :
    (∃ k, faceMoves N p k = q) ↔ commonVertex p q := by
  let : Nonempty CornerMove := ⟨0,⟨(0,1),by decide⟩,0⟩
  constructor
  · rintro ⟨k,rfl⟩
    let r := Function.invFun cornerCode k
    exact ⟨r.1,r.2.2,((corners N r.2.1 r.2.2).apply_symm_apply _).symm⟩
  rintro ⟨i,j,h⟩
  refine ⟨cornerCode (i,q.2,j),?_⟩
  simp only [faceMoves,Function.leftInverse_invFun cornerCode.injective (i,q.2,j),
    h,Equiv.symm_apply_apply]

theorem linked_faces (s : Plaquettes N) :
    linkedBy (faceMoves N) s ↔ s.Nonempty ∧ ∀ t : Plaquettes N, t.Nonempty → t ⊂ s →
      ∃ p ∈ t, ∃ q ∈ s, q ∉ t ∧ commonVertex p q := by
  have h (p q : Site N × Plane) (hp : commonVertex p q) : commonVertex q p := by
    obtain ⟨i,j,he⟩ := hp
    exact ⟨j,i,he.symm⟩
  simp only [linkedBy,vertex_move,and_iff_left_of_imp (h _ _)]

#print axioms vertex_move
#print axioms linked_faces
end
end GapChain.Thermal
