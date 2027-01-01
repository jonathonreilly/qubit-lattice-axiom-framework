import ArmBackward

/-! Apply positivity only at the degree needed by the
earlier offset and the finite matched table. -/
noncomputable section
open MeasureTheory Real Finset StressCharge Filter Topology
namespace ObliqueWilson.Time.Shear.Probe.LocalTime
open Smear Polynomial Moments
namespace Earlier

def collect (n i : ℕ) (g : ℕ → ℝ) :=
  ∑ s ∈ range (lengthAt i+1), (reach n i).coeff s * g s

def difference (n i : ℕ) : ℝ[X] := 1 - X^(2*n) * (reach n i).comp (X^2)

theorem size_difference (n i : ℕ) : (difference n i).natDegree ≤ 2*(n+lengthAt i) := by
  unfold difference
  apply (natDegree_sub_le _ _).trans
  refine max_le (by simp) (natDegree_mul_le.trans ?_)
  rw [natDegree_pow,natDegree_X,natDegree_comp,natDegree_pow,natDegree_X]
  have := len n i
  omega

theorem apply_order (n i : ℕ) (g : ℕ → ℝ)
    (h : Positive (functional g) (n+lengthAt i)) :
    collect n i (fun s => g (2*n+2*s)) ≤ g 0 := by
  have a (x : ℝ) : 0 ≤ (difference n i).eval x := by
    rw [difference,eval_sub,eval_one,eval_mul,eval_comp,eval_pow,eval_X,eval_pow,eval_X,pow_mul]
    exact sub_nonneg.mpr (safe n i (sq_nonneg x))
  have m := Moments.positive _ h (size_difference n i) a
  rw [difference,map_sub,← pow_zero (X : ℝ[X]),on_power,representation _ 2 (len n i),
    mul_sum,map_sum] at m
  refine le_trans (le_of_eq ?_) (sub_nonneg.mp m)
  apply sum_congr rfl
  intro s _
  rw [← on_monomial]
  apply congrArg
  rw [pow_add]
  ring

#print axioms size_difference
#print axioms apply_order
end Earlier
end ObliqueWilson.Time.Shear.Probe.LocalTime
