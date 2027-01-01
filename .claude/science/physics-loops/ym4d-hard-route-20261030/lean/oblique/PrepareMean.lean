import PrepareCube

/-! A bounded spatial difference contributes only a surface term.
A one-sided estimate suffices for the comparison. -/
noncomputable section
open Finset Filter
namespace StressCharge.Preparation

theorem boundary_mean {f p : Site → ℝ} {C : ℝ} (b : ∀ i, |f i| ≤ C)
    (e : ∀ᶠ n in atTop, ∀ i : Site, n ≤ i.1 →
      p i ≤ 3/8 + (f (i + (1,0,0)) - f i)) :
    ∀ᶠ n in atTop, total p n ≤ (n:ℝ)^3 * (1/2) := by
  filter_upwards [e,tendsto_natCast_atTop_atTop.eventually (eventually_ge_atTop (16*C))]
    with n h hn
  have row (y z : ℕ) : (∑ j ∈ range n, p (n+j,y,z)) ≤ (n:ℝ) * (1/2) := by
    let q := fun j => f (n+j,y,z)
    have a (j : ℕ) (_ : j ∈ range n) : p (n+j,y,z) ≤ 3/8 + (q (j+1) - q j) := by
      simpa only [q,Prod.mk_add_mk,add_zero,add_assoc] using
        h (n+j,y,z) (Nat.le_add_right _ _)
    refine (sum_le_sum a).trans ?_
    rw [sum_add_distrib,sum_range_sub, sum_const,card_range,nsmul_eq_mul]
    have l : |q 0| ≤ C := b _
    have r : |q n| ≤ C := b _
    linarith [(abs_le.mp l).1,(abs_le.mp r).2]
  simp only [total,block,cube,sum_product,zero_add]
  rw [sum_comm]
  have a (y : ℕ) (_ : y ∈ range n) :
      ∑ j ∈ range n, ∑ z ∈ range n, p (n+j,y,z) ≤ (n:ℝ)*(n*(1/2)) := by
    rw [sum_comm]
    simpa only [sum_const,card_range,nsmul_eq_mul] using
      sum_le_sum (s := range n) (fun z _ => row y z)
  refine (sum_le_sum a).trans_eq ?_
  rw [sum_const,card_range,nsmul_eq_mul]
  ring

#print axioms boundary_mean
end StressCharge.Preparation
