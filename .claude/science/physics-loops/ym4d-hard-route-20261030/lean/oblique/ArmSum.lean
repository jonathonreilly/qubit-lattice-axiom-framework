import ArmMirror

/-! Keep all three colors and both orientations in each of
the spatial directions 1 and 3. The clover carries the same β
as the corrected score. -/
noncomputable section
open MeasureTheory YangMills.Wilson Finset
namespace ObliqueWilson.Time.Shear.Ward
open Fold Wave Response Columns Information Information.Junction Overlap.Two
attribute [local instance] Response.countable Response.prob
namespace Arm
variable {N : ℕ} [NeZero N] (β : ℝ)

def combineAll (u : Fin 3 → Fin 4 → Obs G N) : Obs G N :=
  (1/4:ℝ) • ∑ j : Fin 3,
    ((u j 1 + turnBack 1 (u j 1)) + (u j 3 + turnBack 3 (u j 3)))

def stress (N : ℕ) := β • clover N
def wallScore (s N : ℕ) [NeZero N] :=
  combineAll (fun j i => localScore β s j i N)

omit [NeZero N] in
theorem stress_eq : combineAll (fun j i => signal β j i N) = stress β N := by
  ext U
  rw [combineAll,ContinuousMap.smul_apply,ContinuousMap.sum_apply]
  change (1/4:ℝ) * (∑ j : Fin 3, (signal β j 1 N U + backward β j 1 N U +
    (signal β j 3 N U + backward β j 3 N U))) = β * clover N U
  rw [four_terms]
  ring

omit [NeZero N] in
theorem combine_add (u v : Fin 3 → Fin 4 → Obs G N) :
    combineAll (fun j i => u j i + v j i) = combineAll u + combineAll v := by
  unfold combineAll
  rw [← smul_add,← sum_add_distrib]
  congr 1
  apply sum_congr rfl
  intro j _
  dsimp only
  rw [map_add,map_add]
  abel

theorem combine_bound (H : Obs G N) (u : Fin 3 → Fin 4 → Obs G N)
    {A : ℝ} (k : ∀ j i, i = 1 ∨ i = 3 →
      (bil β H (u j i))^2 ≤ A ∧ (bil β H (turnBack i (u j i)))^2 ≤ A) :
    (bil β H (combineAll u))^2 ≤ 9 * A := by
  have b (x : ℝ) (e : x^2 ≤ A) : |x| ≤ Real.sqrt A :=
    Real.le_sqrt_of_sq_le (by rwa [sq_abs])
  have a : 0 ≤ A := le_trans (sq_nonneg _) (k 0 1 (Or.inl rfl)).1
  let v := fun j : Fin 3 =>
    bil β H ((u j 1 + turnBack 1 (u j 1)) + (u j 3 + turnBack 3 (u j 3)))
  have c (j : Fin 3) : |v j| ≤ 4 * Real.sqrt A := by
    have p := k j 1 (Or.inl rfl)
    have r := k j 3 (Or.inr rfl)
    unfold v
    rw [map_add,map_add,map_add,abs_le]
    constructor <;> linarith only [abs_le.mp (b _ p.1),abs_le.mp (b _ p.2),
      abs_le.mp (b _ r.1),abs_le.mp (b _ r.2)]
  have m := (abs_sum_le_sum_abs v univ).trans (sum_le_sum (fun j _ => c j))
  rw [sum_const,card_univ,Fintype.card_fin,nsmul_eq_mul] at m
  rw [combineAll,map_smul,smul_eq_mul,map_sum]
  change ((1/4:ℝ) * ∑ j, v j)^2 ≤ _
  have d := pow_le_pow_left₀ (abs_nonneg _) m 2
  rw [sq_abs] at d
  push_cast at d
  nlinarith only [d,Real.sq_sqrt a]

#print axioms stress_eq
#print axioms combine_add
#print axioms combine_bound
end Arm
end ObliqueWilson.Time.Shear.Ward
