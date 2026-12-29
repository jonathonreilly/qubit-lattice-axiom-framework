import WilsonPrimitive

/-!
The fourth power of a geometric sum tested on a decreasing
sequence of moments. The weight counts quadruples by their
maximum, so no logarithm is lost at the critical exponent.
-/
noncomputable section
open Finset
namespace ObliqueWilson.Wave
variable {V : Type*} [AddCommGroup V] [Module ℝ V]
  (A : Module.End ℝ V) (f : V) (L : V →ₗ[ℝ] ℝ)

def sums (n : ℕ) := ∑ j ∈ range n, A^j
def moment (j : ℕ) := L ((A^j) f)
def count (m n : ℕ) := ((n:ℝ)+1)^m - (n:ℝ)^m
theorem count_nn (m n : ℕ) : 0 ≤ count m n :=
  sub_nonneg.mpr (pow_le_pow_left₀ (by positivity) (by linarith) _)
def total (n : ℕ) := ∑ j ∈ range n, count 4 j * moment A f L j
def part (m n z : ℕ) := L (((sums A n)^m) ((A^z) f))

theorem expand (m n z : ℕ) :
    part A f L (m+1) n z = ∑ j ∈ range n, part A f L m n (z+j) := by
  rw [part,pow_succ,Module.End.mul_apply,show sums A n ((A^z) f) =
      ∑ j ∈ range n, (A^(z+j)) f by
    simp only [sums,LinearMap.sum_apply,show ∀ j, A^(z+j) = A^j * A^z from
      fun j => by rw [Nat.add_comm,pow_add],Module.End.mul_apply]]
  rw [map_sum,map_sum]
  rfl

variable (anti : Antitone (moment A f L))
include anti
theorem part_le (m n z : ℕ) :
    part A f L m n z ≤ (n:ℝ)^m * moment A f L z := by
  induction m generalizing z with
  | zero => simp [part,moment]
  | succ m ih =>
    rw [expand]
    refine (sum_le_sum (g := fun _ => (n:ℝ)^m * moment A f L z)
      (fun j _ => (ih (z+j)).trans
        (mul_le_mul_of_nonneg_left (anti (by omega)) (by positivity)))).trans ?_
    rw [sum_const,card_range,nsmul_eq_mul,pow_succ]
    exact le_of_eq (by ring)

theorem grow (m n z : ℕ) :
    part A f L m (n+1) z ≤ part A f L m n z + count m n * moment A f L (z+n) := by
  induction m generalizing z with
  | zero => simp [part,count]
  | succ m ih =>
    rw [expand,expand,sum_range_succ]
    have a := sum_le_sum (s := range n) (f := fun j => part A f L m (n+1) (z+j))
      (g := fun j => part A f L m n (z+j) + count m n * moment A f L (z+n))
      (fun j _ => (ih (z+j)).trans (add_le_add le_rfl
        (mul_le_mul_of_nonneg_left (anti (by omega)) (count_nn m n))))
    rw [sum_add_distrib,sum_const,card_range,nsmul_eq_mul] at a
    have b := part_le A f L anti m (n+1) (z+n)
    rw [Nat.cast_succ] at b
    refine (add_le_add a b).trans (le_of_eq ?_)
    unfold count
    ring

theorem upper (n : ℕ) :
    L (((sums A n)^4) f) ≤ total A f L n := by
  induction n with
  | zero => simp [sums,total]
  | succ n ih =>
    have h := grow A f L anti 4 n 0
    simp only [part,Nat.zero_add,pow_zero,Module.End.one_apply] at h
    rw [total,sum_range_succ]
    exact h.trans (add_le_add ih le_rfl)

theorem lower (n : ℕ) :
    (n:ℝ)^4 * moment A f L (2*n) ≤ total A f L n := by
  have c (n : ℕ) : ∑ j ∈ range n, count 4 j = (n:ℝ)^4 := by
    induction n with
    | zero => simp
    | succ n ih => rw [sum_range_succ,ih,Nat.cast_succ,count]; ring
  rw [← c n,sum_mul]
  exact sum_le_sum fun j hj => mul_le_mul_of_nonneg_left
    (anti (by have := mem_range.mp hj; omega)) (count_nn _ _)

#print axioms upper
#print axioms lower
end ObliqueWilson.Wave
