import WilsonScreenFamily

/-!
A simultaneous test of all subsets. Its price is a sum of squares.
In particular, a multiplicative choice of coefficients has a
product price with no linear term.
-/
noncomputable section
open YangMills.Wilson MeasureTheory Finset
namespace ObliqueWilson.Response.Screen
open Overlap.Two Fold Wave

variable {N : ℕ} [NeZero N] (β : ℝ)
attribute [local instance] countable prob

def trial (D : Finset (Face N)) (c : Finset (Face N) → ℝ) (g : Obs G N) :=
  ∑ A ∈ D.powerset, c A • mixed β A g

def bill (D : Finset (Face N)) (c : Finset (Face N) → ℝ) :=
  ∑ A ∈ D.powerset, c A ^ 2 * 2^A.card

theorem trial_read (D : Finset (Face N)) (c : Finset (Face N) → ℝ) (g f : Obs G N) :
    test (law G N β) (trial β D c g) f =
      ∑ A ∈ D.powerset, c A * test (law G N β) (mixed β A g) f := by
  rw [symmetry,trial,map_sum]
  apply sum_congr rfl
  intro A _
  rw [map_smul,smul_eq_mul,symmetry]

variable {D : Finset (Face N)} {g : Obs G N}

theorem budget (hn : 2 ≤ N) (sep : spaced D) (out : ∀ p ∈ D, outside p g)
    (c : Finset (Face N) → ℝ) :
    test (law G N β) (trial β D c g) (trial β D c g) ≤
      bill D c * test (law G N β) g g := by
  classical
  let μ := law G N β
  rw [trial_read,bill,sum_mul]
  apply sum_le_sum
  intro A ha
  have e : test μ (mixed β A g) (trial β D c g) =
      c A * test μ (mixed β A g) (mixed β A g) := by
    rw [symmetry,trial_read,sum_eq_single_of_mem A ha]
    intro B hb ne
    rw [orthogonal β sep out out (mem_powerset.mp hb) (mem_powerset.mp ha) ne,mul_zero]
  rw [e,← mul_assoc,← sq,mul_assoc]
  exact mul_le_mul_of_nonneg_left (energy β hn sep out A (mem_powerset.mp ha)) (sq_nonneg _)

theorem witness (hn : 2 ≤ N) (sep : spaced D) (out : ∀ p ∈ D, outside p g)
    (c : Finset (Face N) → ℝ) (f : Obs G N) :
    test (law G N β) (trial β D c g) f ^ 2 ≤
      bill D c * test (law G N β) g g * test (law G N β) f f :=
  (Orbit.cs β _ _).trans (mul_le_mul_of_nonneg_right (budget β hn sep out c)
    ((Wave.square _).pos _))

omit [NeZero N] in
theorem sum_pow (D : Finset (Face N)) (x : ℝ) :
    (∑ A ∈ D.powerset, x^A.card) = (1+x)^D.card := by
  simpa using (prod_one_add (f := fun _ => x) D).symm

def coeff (t : ℝ) (A : Finset (Face N)) := t^A.card

omit [NeZero N] in
theorem product_bill (D : Finset (Face N)) (t : ℝ) :
    bill D (coeff t) = (1+2*t^2)^D.card := by
  rw [bill,← sum_pow]
  apply sum_congr rfl
  intro A _
  rw [coeff,mul_pow,← pow_mul,mul_comm A.card,← pow_mul,mul_comm]

#print axioms trial_read
#print axioms budget
#print axioms witness
#print axioms product_bill
end ObliqueWilson.Response.Screen
