import WilsonPlaneCheap

/-! The first, third and subsequent alternate planes fill at least
half the slab. Reflection estimates only need this subcollection. -/
noncomputable section
open MeasureTheory YangMills.Wilson Finset
namespace ObliqueWilson.Time.SlabEnergy
open Fold Wave Information

variable {N a L : ℕ} [NeZero N]

theorem parity (l : 2 ≤ a) (h : a+L < N) (lo : 1 ≤ L)
    (f : ℕ → ℝ) (nn : ∀ x, 0 ≤ f x) {b : ℝ}
    (cost : (∑ x : ↥(slab N a L), f (lag x.val)) ≤ (slab N a L).card * b) :
    ∃ j, a ≤ j ∧ j < a+L ∧ (∃ m, j = a+2*m) ∧ f j ≤ 2*b := by
  let X := ↥(slab N a L)
  let Y := Fin ((L+1)/2) × Spatial N
  let idx := fun y : Y => a+2*y.1.val
  have i (y : Y) : a ≤ idx y ∧ idx y < a+L := by unfold idx; omega
  have e (y : Y) : lag (loc (idx y) y.2) = idx y := lag_loc _ (by have := i y; omega)
    (by have := i y; omega)
  let g : Y → X := fun y => ⟨loc (idx y) y.2,mem.mpr ((e y).symm ▸ i y)⟩
  have k (y : Y) : lag (g y).val = idx y := e y
  have inj : Function.Injective g := by
    rintro ⟨i,z⟩ ⟨j,w⟩ eq
    have t := congrArg (fun x : X => lag x.val) eq
    change lag (g (i,z)).val = lag (g (j,w)).val at t
    rw [k,k] at t
    simp only [idx] at t
    have r : i = j := Fin.ext (by omega)
    subst j
    exact Prod.ext rfl (Subtype.ext (sub_left_inj.mp (congrArg Subtype.val eq)))
  have sub : univ.image g ⊆ univ := subset_univ _
  have up := sum_le_sum_of_subset_of_nonneg (f:=fun x : X => f (lag x.val)) sub (fun x _ _ => nn _)
  rw [sum_image inj.injOn] at up
  have c : (slab N a L).card ≤ 2*Fintype.card Y := by
    rw [amount (by omega) (by omega)]
    simp only [Y,Fintype.card_prod,Fintype.card_fin,← Nat.mul_assoc]
    exact Nat.mul_le_mul_right _ (by omega)
  have bn : 0 ≤ b := by
    have v := card_pos.mpr (inhabited l h lo)
    exact nonneg_of_mul_nonneg_right ((sum_nonneg fun _ _ => nn _).trans cost)
      (Nat.cast_pos.mpr v)
  by_contra! fail
  have ne : (univ : Finset Y).Nonempty :=
    ⟨(⟨0,by omega⟩,⟨0,rfl⟩),mem_univ _⟩
  have z : (∑ _ : Y, 2*b) < ∑ y : Y, f (lag (g y).val) := by
    apply sum_lt_sum_of_nonempty ne
    intro y _
    rw [k]
    exact fail _ (i y).1 (i y).2 ⟨_,rfl⟩
  rw [sum_const,card_univ,nsmul_eq_mul] at z
  have m : ((slab N a L).card:ℝ) ≤ 2*Fintype.card Y := by exact_mod_cast c
  linarith only [z.trans_le (up.trans cost),mul_le_mul_of_nonneg_right m bn]

#print axioms parity
end ObliqueWilson.Time.SlabEnergy
