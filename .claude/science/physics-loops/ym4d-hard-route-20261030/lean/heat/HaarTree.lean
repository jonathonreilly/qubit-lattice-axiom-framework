import Mathlib.Data.Fintype.Prod
import Mathlib.Algebra.BigOperators.Group.Finset.Basic
import Mathlib.Data.Fintype.BigOperators
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Tactic.Linarith

/-!
Geometry in a four-dimensional box. A spine consists of all
links in direction j and all links in one transverse slice.
In the torus version remove one transverse cut from the lines.
-/
open Finset
namespace HaarLists

abbrev Axis := Fin 4
variable {L : ℕ}

structure Link (L : ℕ) where
  x : Axis → Fin L
  dir : Axis
  deriving DecidableEq

def spine (z : Axis × Fin L) (e : Link L) : Prop :=
  z.1 = e.dir ∨ z.2 = e.x z.1

def lines (z : Axis × Fin L) (e : Link L) : Prop :=
  z.1 = e.dir ∧ z.2 ≠ e.x z.1

instance (z : Axis × Fin L) (e : Link L) : Decidable (spine z e) := by
  unfold spine; infer_instance

instance (z : Axis × Fin L) (e : Link L) : Decidable (lines z e) := by
  unfold lines; infer_instance

theorem spine_count (e : Link L) :
    (∑ z : Axis × Fin L, if spine z e then 1 else 0 : ℕ) = L + 3 := by
  rw [Fintype.sum_prod_type]
  calc
    _ = ∑ j : Axis, if j = e.dir then L else 1 := by
      apply sum_congr rfl
      intro j _
      by_cases h : j = e.dir <;> simp [spine,h]
    _ = L + 3 := by
      rw [← add_sum_erase _ _ (mem_univ e.dir)]
      simp [Finset.sum_ite, Finset.filter_ne']

theorem lines_count (e : Link L) :
    (∑ z : Axis × Fin L, if lines z e then 1 else 0 : ℕ) = L - 1 := by
  rw [Fintype.sum_prod_type, Finset.sum_eq_single e.dir]
  · simp [lines, Finset.sum_ite, Finset.filter_ne']
  · intro j _ h; simp [lines,h]
  · simp

/-- No independence assumption on the marked set of links. -/
theorem incidence (A : Finset (Link L)) (h : 0 < L)
    (P : Axis × Fin L → Link L → Prop) [DecidableRel' : ∀ z e, Decidable (P z e)]
    (b : ℕ) (cost : ∀ e, (∑ z, if P z e then 1 else 0 : ℕ) = b) :
    ∃ z : Axis × Fin L, 4*L * (A.filter (P z)).card ≤ b * A.card := by
  have s : ∑ z, (A.filter (P z)).card = b * A.card := by
    have w (z : Axis × Fin L) : (A.filter (P z)).card = ∑ e ∈ A, if P z e then 1 else 0 := by simp
    simp_rw [w]
    rw [sum_comm]
    simp [cost, Nat.mul_comm]
  by_contra! bad
  have : NeZero L := ⟨h.ne'⟩
  have f := sum_lt_sum_of_nonempty (s := (univ : Finset (Axis × Fin L))) univ_nonempty
    (fun z _ => bad z)
  rw [sum_const, ← mul_sum, s, card_univ] at f
  simp [Axis] at f

theorem checks (A : Finset (Link L)) (h : 0 < L) :
    ∃ z : Axis × Fin L, 3*(L-1)*A.card ≤ 4*L * (A.filter (fun e => ¬ spine z e)).card := by
  obtain ⟨z,hz⟩ := incidence A h spine _ spine_count
  refine ⟨z,?_⟩
  have k := congrArg (4*L * ·) (card_filter_add_card_filter_not (s := A) (spine z))
  have t := congrArg (· * A.card) (show 3*(L-1) + (L+3) = 4*L by omega)
  rw [Nat.mul_add] at k
  rw [Nat.add_mul] at t
  omega

theorem paid (A : Finset (Link L)) (h : 0 < L) :
    ∃ z : Axis × Fin L, 4*L * (A.filter (fun e => ¬ lines z e)).card ≤ (3*L+1)*A.card := by
  apply incidence A h (fun z e => ¬ lines z e)
  intro e
  have f : (∑ z : Axis × Fin L, if lines z e then 1 else 0 : ℕ) +
      (∑ z : Axis × Fin L, if ¬ lines z e then 1 else 0 : ℕ) = 4*L := by
    rw [← sum_add_distrib]
    have w (z : Axis × Fin L) : (if lines z e then 1 else 0) + (if ¬lines z e then 1 else 0) = (1:ℕ) := by
      by_cases h' : lines z e <;> simp [h']
    simp only [w]
    simp [Axis]
  rw [lines_count] at f
  omega

#print axioms checks
#print axioms paid
end HaarLists
