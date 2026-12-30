import GapChain.Wilson

namespace GapChain.ShortSteps
open Wilson
noncomputable section

variable {n : Sides}

/-- Membership invariant under each lattice step is invariant under
replacing any single coordinate. -/
theorem coordinate (P : Site n → Prop) (h : ∀ x i, P x ↔ P (Wilson.step x i))
    (x : Site n) (i : Dir) (z : Fin (n i)) : P x ↔ P (Function.update x i z) := by
  have hn : 0 < n i := (Nat.zero_le _).trans_lt (x i).isLt
  let : NeZero (n i) := ⟨hn.ne'⟩
  have chain (m : ℕ) (hm : m < n i) :
      P (Function.update x i 0) ↔ P (Function.update x i (⟨m,hm⟩ : Fin (n i))) := by
    induction m with
    | zero => rfl
    | succ m ih =>
      have hlt : m < n i := by omega
      have he : Wilson.step (Function.update x i (⟨m,hlt⟩ : Fin (n i))) i =
          Function.update x i (⟨m+1,hm⟩ : Fin (n i)) := by
        funext j
        by_cases hj : j = i
        · subst j
          simp only [Wilson.step, if_true, Function.update_self, finRotate_apply]
          apply Fin.ext
          rw [Fin.val_add]
          change (m + (1 : Fin (n i)).val) % n i = m+1
          rw [show (1 : Fin (n i)).val = 1 from Nat.mod_eq_of_lt (by omega : 1 < n i),
            Nat.mod_eq_of_lt hm]
        · simp [Wilson.step,hj]
      exact (ih hlt).trans ((h _ i).trans (iff_of_eq (congrArg P he)))
  have he := (chain (x i).val (x i).isLt).symm.trans (chain z.val z.isLt)
  simpa using he

theorem connected_sites (P : Site n → Prop) (h : ∀ x i, P x ↔ P (Wilson.step x i))
    (x y : Site n) : P x ↔ P y := by
  have hs := (coordinate P h x 0 (y 0)).trans ((coordinate P h _ 1 (y 1)).trans
    ((coordinate P h _ 2 (y 2)).trans (coordinate P h _ 3 (y 3))))
  refine hs.trans (iff_of_eq (congrArg P ?_))
  funext i
  fin_cases i <;> simp

#print axioms coordinate
#print axioms connected_sites
end
end GapChain.ShortSteps
