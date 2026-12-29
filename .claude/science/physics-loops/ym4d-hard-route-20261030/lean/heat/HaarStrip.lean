import HaarTree
import Mathlib.Data.Real.Basic
import Mathlib.Algebra.Order.Ring.Basic
import Mathlib.Algebra.Order.GroupWithZero.Basic
import Mathlib.Data.Finset.Max

/-!
Triangular exposure of plaquettes. For a changed link outside
the spine we need only the parallel link one step closer to the
slice and two links in the spine. The two probability bounds
use conditional costs for just one link at a time.
-/
namespace HaarLists
open Finset

variable {L : ℕ}

def level (z : Axis × Fin L) (e : Link L) :=
  (e.x z.1).val - z.2.val + (z.2.val - (e.x z.1).val)

/-- The opposite edge of a testing plaquette one step closer
to the slice. The other two edges have direction z.1. -/
theorem nearer (z : Axis × Fin L) (e : Link L) (h : ¬ spine z e) :
    e.dir ≠ z.1 ∧ ∃ f : Link L, f.dir = e.dir ∧
    (∀ i, i ≠ z.1 → f.x i = e.x i) ∧ level z f + 1 = level z e ∧
    ((f.x z.1).val + 1 = (e.x z.1).val ∨ (e.x z.1).val + 1 = (f.x z.1).val) := by
  have ne : z.2 ≠ e.x z.1 := fun g => h (Or.inr g)
  refine ⟨fun g => h (Or.inl g.symm),?_⟩
  rcases lt_or_gt_of_ne ne with lt|lt
  · refine ⟨⟨Function.update e.x z.1 ⟨(e.x z.1).val - 1, by omega⟩,e.dir⟩,
      rfl, fun i hi => by simp [hi], ?_, ?_⟩ <;> simp [level] <;> omega
  · refine ⟨⟨Function.update e.x z.1 ⟨(e.x z.1).val + 1, by omega⟩,e.dir⟩,
      rfl, fun i hi => by simp [hi], ?_, ?_⟩ <;> simp [level]
    omega

theorem expose {E : Type*} [DecidableEq E] (A : Finset E) (l : E → ℕ)
    (w : Finset E → ℝ) (p : ℝ) (hp : 0 ≤ p) (h0 : w ∅ ≤ 1)
    (step : ∀ B ⊆ A, ∀ e ∈ B, (∀ f ∈ B, l f ≤ l e) →
      w B ≤ p * w (B.erase e)) :
    w A ≤ p^A.card := by
  induction A using Finset.strongInductionOn with
  | _ A ih =>
    rcases A.eq_empty_or_nonempty with rfl|ha
    · simpa using h0
    obtain ⟨e,he,hm⟩ := A.exists_max_image l ha
    have t := ih _ (erase_ssubset he)
      (fun B hb => step B (hb.trans (erase_subset _ _)))
    have u := (step A (by rfl) e he hm).trans (mul_le_mul_of_nonneg_left t hp)
    rwa [← pow_succ',card_erase_add_one he] at u

/-- A fixed alternative on A. Its unconstrained probability
is at most one. A and the fields outside the alternative
can be arbitrary. N^|A| pays for the possible alternative slots. -/
theorem alternatives (A : Finset (Link L)) (h : 0 < L)
    (w : Axis × Fin L → Finset (Link L) → ℝ) (N p : ℝ)
    (hn : 0 ≤ N) (hp : 0 ≤ p) (small : p ≤ 1)
    (h0 : ∀ z, w z ∅ ≤ 1)
    (step : ∀ z, ∀ B ⊆ A.filter (fun e => ¬ spine z e), ∀ e ∈ B,
      (∀ f ∈ B, level z f ≤ level z e) → w z B ≤ p * w z (B.erase e))
    (event : ℝ) (he : 0 ≤ event)
    (tests : ∀ z, event ≤ w z (A.filter (fun e => ¬ spine z e))) :
    (N^A.card * event)^(4*L) ≤ (N^(4*L) * p^(3*(L-1)))^A.card := by
  obtain ⟨z,hz⟩ := checks A h
  have pt := (tests z).trans (expose _ _ _ _ hp (h0 z) (step z))
  rw [mul_pow,mul_pow,← pow_mul,← pow_mul, Nat.mul_comm A.card]
  apply mul_le_mul_of_nonneg_left _ (pow_nonneg hn _)
  apply (pow_le_pow_left₀ he pt (4*L)).trans
  rw [← pow_mul,Nat.mul_comm _ (4*L),← pow_mul]
  exact pow_le_pow_of_le_one hp small hz

/-- In the opposite estimate expose a forest at cost one,
then the remaining links at price D each. The full set is A,
the free links are implicit in each w z. -/
theorem collision (A : Finset (Link L)) (h : 0 < L)
    (w : Axis × Fin L → Finset (Link L) → ℝ) (D q : ℝ)
    (hd : 1 ≤ D) (hq : 0 ≤ q)
    (h0 : ∀ z, w z ∅ ≤ 1)
    (step : ∀ z, ∀ B ⊆ A.filter (fun e => ¬ lines z e), ∀ e ∈ B,
      w z B ≤ D * w z (B.erase e))
    (m : ℝ) (hm : 0 ≤ m)
    (full : ∀ z, m ≤ w z (A.filter (fun e => ¬ lines z e))) :
    (q^A.card * m)^(4*L) ≤ (q^(4*L) * D^(3*L+1))^A.card := by
  obtain ⟨z,hz⟩ := paid A h
  have d := zero_le_one.trans hd
  have pt := (full z).trans (expose _ (fun _ => 0) _ _ d (h0 z)
    (fun B hb e he _ => step z B hb e he))
  rw [mul_pow,mul_pow,← pow_mul,← pow_mul,Nat.mul_comm A.card]
  apply mul_le_mul_of_nonneg_left _ (pow_nonneg hq _)
  apply (pow_le_pow_left₀ hm pt (4*L)).trans
  rw [← pow_mul,Nat.mul_comm _ (4*L),← pow_mul]
  exact pow_le_pow_right₀ hd hz

#print axioms collision
#print axioms nearer
#print axioms expose
#print axioms alternatives
end HaarLists
