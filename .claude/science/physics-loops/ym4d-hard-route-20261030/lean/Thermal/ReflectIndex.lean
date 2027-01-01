import Thermal.ReflectWord

namespace GapChain.Thermal
noncomputable section

variable {m : ℕ}

theorem turn_left (i : Fin m) :
    finRotate _ (Fin.castAdd (m+1) i.castSucc) = Fin.castAdd (m+1) i.succ :=
  finRotate_of_lt (by omega : i.val < m+1+m)

theorem turn_middle (m : ℕ) :
    finRotate _ (Fin.castAdd (m+1) (Fin.last m)) = Fin.natAdd (m+1) (0 : Fin (m+1)) := by
  change finRotate (m+1+m+1) ⟨m,_⟩ = _
  rw [finRotate_of_lt (by omega : m < m+1+m)]
  rfl

theorem turn_right (i : Fin m) :
    finRotate _ (Fin.natAdd (m+1) i.castSucc) = Fin.natAdd (m+1) i.succ := by
  change finRotate (m+1+m+1) ⟨m+1+i.val,_⟩ = _
  rw [finRotate_of_lt (by omega : m+1+i.val < m+1+m)]
  rfl

theorem turn_end (m : ℕ) :
    finRotate _ (Fin.natAdd (m+1) (Fin.last m)) = Fin.castAdd (m+1) (0 : Fin (m+1)) :=
  finRotate_last

def halfIndex (m : ℕ) : Fin (m+1) ⊕ Fin (m+1) ≃ CircleIndex m :=
  (Equiv.sumCongr (Equiv.refl _) Fin.revPerm).trans finSumFinEquiv

theorem half_left (i : Fin (m+1)) : halfIndex m (Sum.inl i) = Fin.castAdd (m+1) i := rfl

theorem half_right (i : Fin (m+1)) : halfIndex m (Sum.inr i) = Fin.natAdd (m+1) i.rev := rfl

#print axioms turn_left
#print axioms turn_middle
#print axioms turn_right
#print axioms turn_end
#print axioms half_left
#print axioms half_right
end
end GapChain.Thermal
