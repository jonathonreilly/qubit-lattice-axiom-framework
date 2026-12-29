import WilsonDifference

/-!
Square of the sum after multiplication by an invariant observable.
Keep the signed identity before estimating each term.
-/
noncomputable section
open YangMills.Wilson MeasureTheory Finset
namespace ObliqueWilson.Wave
open Fold
variable {G : GaugeModel} {N : ℕ} [NeZero N] [SecondCountableTopology G.Carrier]
  (d : Depth N) (ct : Continuous G.normalizedRealTrace) (β : ℝ)
  [IsProbabilityMeasure (law G N β)] {K : ℕ → Bool} {b : ℕ} (h : Grid K b)
  {f a : Obs G N} (hf : Kept d (walls b 0) f) (symm : SymmTrace G) (ha : Stable d K b a)
include h hf symm ha

theorem tilted_square (m : ℕ) :
    let μ := law G N β
    let F := flow d ct β K b f m
    test μ (a*F) (a*F) = 4 * test μ (a*a*f) f +
      ∑ j ∈ range m, test μ (a*a*f) (jump d ct β K b j * f) := by
  let μ := law G N β
  let F := flow d ct β K b f m
  have p : test μ (a*a*F) f = 2 * test μ (a*a*f) f := by
    rw [symmetry,slide]
    exact tilted_pair d ct β h hf (ha.mul ha) m
  have q : test μ (a*a*F) F = 2 * test μ (a*a*F) f +
      ∑ j ∈ range m, test μ (a*a*F) (edge d ct β K b f j) := by
    conv => lhs; arg 2; unfold F flow
    rw [map_add,map_smul,smul_eq_mul,map_sum]
  dsimp only
  rw [slide,← mul_assoc,q,p,← mul_assoc,show (2:ℝ)*2 = 4 by norm_num]
  exact congrArg (_ + ·) (sum_congr rfl fun _ e =>
    tilted_edge d ct β h hf symm (ha.mul ha) (mem_range.mp e))

theorem tilted_bound (m : ℕ) :
    let μ := law G N β
    let F := flow d ct β K b f m
    test μ (a*F) (a*F) ≤ test μ (a*a*f) ((4:ℝ) • f + width d ct β K b m * f) := by
  let μ := law G N β
  dsimp only
  rw [tilted_square d ct β h hf symm ha,map_add,map_smul,smul_eq_mul,width,sum_mul,map_sum]
  apply add_le_add le_rfl
  apply sum_le_sum
  intro j _
  apply integral_mono (mul_int μ _ _) (mul_int μ _ _)
  intro U
  have e : jump d ct β K b j U ≤ load d ct β K b j U :=
    add_le_add (le_abs_self _) (le_abs_self _)
  simp only [ContinuousMap.mul_apply]
  linarith only [mul_le_mul_of_nonneg_right e (sq_nonneg (a U * f U))]

#print axioms tilted_square
#print axioms tilted_bound
end ObliqueWilson.Wave
