import Mathlib

open Filter MeasureTheory
open scoped Topology

namespace Phase
noncomputable section

theorem list_indices {α : Type*} {l r : List α} (h : l.Perm r) :
    ∃ e : Fin l.length ≃ Fin r.length, ∀ i, r.get (e i) = l.get i := by
  induction h with
  | nil => exact ⟨Equiv.refl _,fun _ => rfl⟩
  | @cons x l r h ih =>
    obtain ⟨e,he⟩ := ih
    refine ⟨(finSuccEquiv _).trans ((Equiv.optionCongr e).trans (finSuccEquiv _).symm), ?_⟩
    intro i
    refine Fin.cases ?_ (fun j => ?_) i
    · simp
    · simpa using he j
  | swap x y l =>
    refine ⟨Equiv.swap 0 1, ?_⟩
    intro i
    refine Fin.cases ?_ (fun j => Fin.cases ?_ (fun k => ?_) j) i
    · rw [Equiv.swap_apply_left]
      rfl
    · change (_ :: _ :: l).get (Equiv.swap 0 1 1) = _
      rw [Equiv.swap_apply_right]
      rfl
    · have a : k.succ.succ ≠ 0 := Fin.succ_ne_zero _
      have b : k.succ.succ ≠ 1 := fun e => Fin.succ_ne_zero k (Fin.succ_inj.mp e)
      rw [Equiv.swap_apply_of_ne_of_ne a b]
      rfl
  | trans h₁ h₂ ih₁ ih₂ =>
    obtain ⟨e,he⟩ := ih₁
    obtain ⟨d,hd⟩ := ih₂
    exact ⟨e.trans d,fun i => (hd _).trans (he _)⟩

theorem list_reorder {α : Type*} {l r : List α} (h : l.Perm r) :
    ∃ e : Equiv.Perm (Fin r.length), List.ofFn (r.get ∘ e) = l := by
  obtain ⟨e,he⟩ := list_indices h
  refine ⟨(finCongr h.length_eq.symm).trans e, ?_⟩
  apply List.ext_getElem
  · simp [h.length_eq]
  intro i hi hj
  rw [List.getElem_ofFn]
  exact he ⟨i,hj⟩

#print axioms list_indices
#print axioms list_reorder
end
end Phase
