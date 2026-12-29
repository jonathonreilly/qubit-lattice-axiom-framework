import Power

/-! Each spatial difference gains a full time moment, including the
endpoint beyond the pointwise power estimate. -/

open Filter Module
open scoped Topology InnerProductSpace ComplexConjugate

namespace SpatialRank
noncomputable section

def weight (n t : ℕ) : ℝ := Nat.choose (t+n) n

theorem pascal (n t : ℕ) : weight (n+1) (t+1) = weight (n+1) t + weight n (t+1) := by
  unfold weight
  rw [show t+1+(n+1) = (t+(n+1)).succ by omega,show t+1+n = t+(n+1) by omega,
    ← Nat.cast_add,add_comm (Nat.choose _ _)]
  exact congrArg (Nat.cast : ℕ → ℝ) (Nat.choose_succ_succ (t+(n+1)) n)

theorem by_parts (n l : ℕ) (f : ℕ → ℝ) :
    (∑ t ∈ Finset.range l, weight (n+1) t * (f t - f (t+1))) +
      weight (n+1) l * f l = ∑ t ∈ Finset.range (l+1), weight n t * f t := by
  induction l with
  | zero => simp [weight]
  | succ l ih =>
    rw [Finset.sum_range_succ,Finset.sum_range_succ _ (l+1),← ih,pascal]
    ring

variable {e : ℕ → ℕ → ℝ} {C : ℝ}

theorem partial_bound (h : Estimates C e) (hc : 0 ≤ C) (n l : ℕ) :
    ∑ t ∈ Finset.range l, weight n t * e (n+1) t ≤ C^(n+1) * e 0 0 := by
  induction n generalizing l with
  | zero =>
    simp only [weight,Nat.choose_zero_right,Nat.cast_one,one_mul,Nat.zero_add,pow_one]
    calc
      _ ≤ ∑ t ∈ Finset.range l, C * (e 0 t - e 0 (t+1)) :=
        Finset.sum_le_sum fun i _ => h.loss 0 i
      _ ≤ _ := by
        rw [← Finset.mul_sum,Finset.sum_range_sub']
        exact mul_le_mul_of_nonneg_left (sub_le_self _ (h.pos _ _)) hc
  | succ n ih =>
    have hp (i) : 0 ≤ weight (n+1) i := Nat.cast_nonneg _
    calc
      _ ≤ ∑ t ∈ Finset.range l, C * (weight (n+1) t * (e (n+1) t - e (n+1) (t+1))) := by
        refine Finset.sum_le_sum fun t _ => ?_
        rw [mul_left_comm C]
        exact mul_le_mul_of_nonneg_left (h.loss (n+1) t) (hp _)
      _ ≤ C * (C^(n+1) * e 0 0) := by
        rw [← Finset.mul_sum]
        apply mul_le_mul_of_nonneg_left _ hc
        have hb := ih (l+1)
        rw [← by_parts n l (e (n+1))] at hb
        exact (le_add_of_nonneg_right (mul_nonneg (hp _) (h.pos _ _))).trans hb
      _ = _ := by rw [pow_succ' C (n+1),mul_assoc]

theorem integrated (h : Estimates C e) (hc : 0 ≤ C) (n : ℕ) :
    Summable (fun t => weight n t * e (n+1) t) ∧
      ∑' t, weight n t * e (n+1) t ≤ C^(n+1) * e 0 0 := by
  have hp (i) : 0 ≤ weight n i * e (n+1) i := mul_nonneg (Nat.cast_nonneg _) (h.pos _ _)
  have hs := summable_of_sum_range_le hp (partial_bound h hc n)
  exact ⟨hs,le_of_tendsto hs.hasSum.tendsto_sum_nat (Eventually.of_forall (partial_bound h hc n))⟩

#print axioms pascal
#print axioms by_parts
#print axioms partial_bound
#print axioms integrated
end
end SpatialRank
