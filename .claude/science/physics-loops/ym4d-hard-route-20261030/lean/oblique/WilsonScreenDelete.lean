import WilsonScreenRate

/-!
A test that annihilates a summand as soon as one required site
is deleted. No condition on that summand at other sites is needed.
-/
noncomputable section
open YangMills.Wilson MeasureTheory Finset
namespace ObliqueWilson.Response.Screen
open Overlap.Two Fold Wave

variable {N : ℕ} [NeZero N] (β : ℝ)
attribute [local instance] countable prob

def monomial (x : Face N → ℝ) (A : Finset (Face N)) := ∏ p ∈ A, x p

def dot (D : Finset (Face N)) (c b : Finset (Face N) → ℝ) :=
  ∑ A ∈ D.powerset, c A * b A * 2^A.card

omit [NeZero N] in
theorem product_dot (D : Finset (Face N)) (x y : Face N → ℝ) :
    dot D (monomial x) (monomial y) = ∏ p ∈ D, (1+x p*y p*2) := by
  rw [dot,prod_one_add]
  apply sum_congr rfl
  intro A _
  rw [prod_mul_distrib,prod_mul_distrib,prod_const]
  rfl

def spike (A : Finset (Face N)) : ℝ := if A = ∅ then 1 else 0

omit [NeZero N] in
theorem spike_dot (D : Finset (Face N)) (c : Finset (Face N) → ℝ) :
    dot D spike c = c ∅ := by
  simp [dot,spike,ite_mul]

theorem spike_read (D : Finset (Face N)) (g f : Obs G N) :
    test (law G N β) (trial β D spike g) f = test (law G N β) g f := by
  rw [trial_read]
  simp [spike,ite_mul,mixed]

variable {β} {D : Finset (Face N)} {g f : Obs G N}

theorem delete (sep : spaced D) (out : ∀ p ∈ D, outside p g)
    (x : Face N → ℝ) (p : Face N) (hp : p ∈ D)
    (kill : x p * gapStep β = -1) (h : harmonic (choose β) p f) :
    test (law G N β) (trial β D (monomial x) g) f = 0 := by
  classical
  let μ := law G N β
  let v := fun A => monomial x A * test μ (mixed β A g) f
  rw [trial_read]
  change (∑ A ∈ D.powerset, v A) = 0
  conv_lhs => arg 1; rw [← insert_erase hp]
  rw [sum_powerset_insert (notMem_erase _ _) v,← sum_add_distrib]
  apply sum_eq_zero
  intro A ha
  have s := mem_powerset.mp ha
  have a := s.trans (erase_subset p D)
  have b : p ∉ A := fun k => notMem_erase p D (s k)
  have u := avoid β p A (apart sep hp a b) (out p hp)
  dsimp only [v,monomial]
  rw [prod_insert b,insert_score β b,active β p u h]
  linear_combination (∏ q ∈ A, x q) * test μ (mixed β A g) f * kill

#print axioms product_dot
#print axioms spike_dot
#print axioms spike_read
#print axioms delete
end ObliqueWilson.Response.Screen
