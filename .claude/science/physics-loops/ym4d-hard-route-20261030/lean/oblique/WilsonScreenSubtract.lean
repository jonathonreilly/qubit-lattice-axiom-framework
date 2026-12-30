import WilsonScreenDelete

/-!
In coefficient space, remove any orthogonal list of annihilating
tests from the constant vector. Orthogonality is for the upper
bound on the second moment, with weight two per site.
-/
noncomputable section
open YangMills.Wilson MeasureTheory Finset
namespace ObliqueWilson.Response.Screen
open Overlap.Two Fold Wave

variable {N : ℕ} [NeZero N] (β : ℝ)
attribute [local instance] countable prob

variable {ι : Type*} (I : Finset ι) (x : ι → Face N → ℝ) (b : ι → ℝ)

def remove (A : Finset (Face N)) := spike A - ∑ i ∈ I, b i * monomial (x i) A

variable (D : Finset (Face N))

omit [NeZero N] in
theorem symmetry_dot (c d : Finset (Face N) → ℝ) : dot D c d = dot D d c := by
  unfold dot
  apply sum_congr rfl
  intro A _
  rw [mul_comm (c A)]

omit [NeZero N] in
theorem dot_remove (d : Finset (Face N) → ℝ) :
    dot D (remove I x b) d = d ∅ - ∑ i ∈ I, b i * dot D (monomial (x i)) d := by
  rw [← spike_dot D d]
  simp only [dot,remove,sub_mul,sum_mul,sum_sub_distrib,mul_sum]
  congr 1
  rw [sum_comm]
  apply sum_congr rfl
  intro i _
  apply sum_congr rfl
  intro A _
  ring

omit [NeZero N] in
theorem saved (sep : ∀ i ∈ I, ∀ j ∈ I, i ≠ j → ∃ p ∈ D, x i p*x j p*2 = -1)
    (size : ∀ i ∈ I, b i * (∏ p ∈ D, (1+x i p*x i p*2)) = 1) :
    bill D (remove I x b) = 1 - ∑ i ∈ I, b i := by
  classical
  have z (i : ι) (hi : i ∈ I) : dot D (monomial (x i)) (remove I x b) = 0 := by
    rw [symmetry_dot,dot_remove,sum_eq_single_of_mem i hi]
    · rw [product_dot,size i hi]
      simp [monomial]
    intro j hj ne
    obtain ⟨p,hp,k⟩ := sep j hj i hi ne
    rw [product_dot,prod_eq_zero hp (by rw [k]; norm_num),mul_zero]
  have e : bill D (remove I x b) = dot D (remove I x b) (remove I x b) := by
    simp only [bill,dot,sq]
  rw [e,dot_remove,sum_eq_zero (fun i hi => by rw [z i hi,mul_zero])]
  simp [remove,monomial,spike]

variable {D} {g f : Obs G N}

theorem read_remove (D : Finset (Face N)) (g f : Obs G N) :
    test (law G N β) (trial β D (remove I x b) g) f =
      test (law G N β) g f -
        ∑ i ∈ I, b i * test (law G N β) (trial β D (monomial (x i)) g) f := by
  conv_rhs => rw [← spike_read β D g f]
  simp only [trial_read,remove,sub_mul,sum_mul,sum_sub_distrib,mul_sum]
  congr 1
  rw [sum_comm]
  apply sum_congr rfl
  intro i _
  apply sum_congr rfl
  intro A _
  ring

#print axioms dot_remove
#print axioms saved
#print axioms read_remove
end ObliqueWilson.Response.Screen
