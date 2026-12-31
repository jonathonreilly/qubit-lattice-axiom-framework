import WilsonShearPenalty

/-! The degree of the subtracted term still fits in the matching
grid. The part above it is paid by the one long Wilson pair. -/
noncomputable section
open MeasureTheory Real Finset StressCharge Filter Topology
namespace ObliqueWilson.Time.Shear.Probe.LocalTime
open Smear
namespace Moments
open Polynomial

def deduction (k : ℕ) (f : ℕ → ℝ) :=
  ∑ i ∈ range (2*width (k+1)+1), (delta k).coeff i * f i

def diff (k : ℕ) : ℝ[X] := X^(2*after (k+1)) + (delta k).comp (X^2) -
  ((pulse (k+1)).comp (X^2))^2

theorem fits (k : ℕ) : (diff k).natDegree ≤ 2*after (k+1) := by
  have w : 2*width (k+1) ≤ after (k+1) :=
    Nat.mul_le_mul_left _ (pow_le_pow_right₀ (one_le_pow₀ (by decide : 1 ≤ (2:ℕ)))
      (by decide : 4 ≤ 6))
  have a := degree k
  have b := length (k+1)
  unfold diff
  apply (natDegree_sub_le _ _).trans
  refine max_le ((natDegree_add_le _ _).trans (max_le (by simp) ?_)) ?_
  · rw [natDegree_comp,natDegree_pow,natDegree_X]
    omega
  · rw [natDegree_pow,natDegree_comp,natDegree_pow,natDegree_X]
    omega

theorem harmless (k : ℕ) (x : ℝ) : 0 ≤ (diff k).eval x := by
  rw [diff,eval_sub,eval_add,eval_pow,eval_X,eval_comp,eval_pow,eval_X,eval_pow,
    eval_comp,eval_pow,eval_X,pow_mul]
  exact sub_nonneg.mpr (covered k _ (sq_nonneg x))

theorem split (k : ℕ) (g : ℕ → ℝ)
    (h : Positive (functional g) (after (k+1))) :
    form (k+1) (fun i => g (2*i)) ≤ g (2*after (k+1)) +
      deduction k (fun i => g (2*i)) := by
  have v : functional g ((delta k).comp (X^2)) = deduction k (fun i => g (2*i)) := by
    rw [representation _ 2 (degree k),map_sum,deduction]
    exact sum_congr rfl fun i _ => on_monomial _ _ _
  have z := positive _ h (fits k) (harmless k)
  rw [diff,map_sub,map_add,on_power,v] at z
  have q := spaced g _ 2 0 (length (k+1))
  simp only [pow_zero,one_mul,zero_add] at q
  rw [q] at z
  exact sub_nonneg.mp z

#print axioms fits
#print axioms harmless
#print axioms split
end Moments
end ObliqueWilson.Time.Shear.Probe.LocalTime
