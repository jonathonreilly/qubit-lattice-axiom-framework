import WilsonShearOdd

/-! Arbitrary signed rows in an odd direction. Summation leaves
a susceptibility with a favorable sign. -/
noncomputable section
open MeasureTheory YangMills.Wilson Finset
namespace ObliqueWilson.Time.Shear
open Fold Wave Response Columns
attribute [local instance] Response.countable Response.prob
variable {N : ℕ} [NeZero N] (β : ℝ)

variable {B : ℕ} (per : N = 2*B) {j : Fin 4}
  (f : ZMod N → Obs G N) (h : ∀ t, rotate j (f t) ∈ oddSlab)
include per h

theorem row (d : ℕ) (hd : d ∈ range B) :
    2 * (∑ t, bil β (slide j t (f t)) (slide j (t+2*(d:ZMod N)) (f (t+2*(d:ZMod N))))) ≤
      ∑ t, ((if d ∈ fringe B then 4 * Q β (f t) else 0) -
        2 * cross β j (f t) (f t) (2*(d:ZMod N))) := by
  let q (t : ZMod N) := (if d ∈ fringe B then 2 * Q β (f t) else 0) -
    cross β j (f t) (f t) (2*(d:ZMod N))
  have k (t r : ZMod N) : 2 * cross β j (f t) (f r) (2*(d:ZMod N)) ≤ q t + q r := by
    unfold q
    split_ifs with e
    · linarith only [contact β j (2*(d:ZMod N)) (f t) (f r),
        contact β j (2*(d:ZMod N)) (f t) (f t),contact β j (2*(d:ZMod N)) (f r) (f r)]
    simp only [fringe,mem_filter,hd,true_and,not_not] at e
    linarith only [pair β per (h t) (h r) e.1 e.2]
  simp only [shift_pair,mul_sum]
  apply (sum_le_sum (s:=univ) (fun t _ => k t (t+2*(d:ZMod N)))).trans_eq
  rw [sum_add_distrib,cycle (2*(d:ZMod N)) q,← sum_add_distrib]
  apply sum_congr rfl
  intro t _
  unfold q
  split_ifs <;> ring

theorem rows :
    Q β (combine j f) + 2 * ∑ t, chi β B j (f t) ≤ 32 * ∑ t, Q β (f t) := by
  have a := retain β per (fun t => slide j t (f t))
  rw [mul_sum] at a
  apply (add_le_add_left (a.trans (sum_le_sum (Shear.row β per f h))) _).trans
  rw [sum_comm,mul_sum,← sum_add_distrib,mul_sum]
  apply sum_le_sum
  intro t _
  rw [sum_sub_distrib,← mul_sum,total β per,sub_add_cancel,← sum_filter,
    show (range B).filter (· ∈ fringe B) = fringe B by
      ext i; simp only [fringe,mem_filter,and_self_left],sum_const,nsmul_eq_mul]
  have n : ((fringe B).card:ℝ) ≤ 8 := by exact_mod_cast width B
  linarith only [mul_le_mul_of_nonneg_right n (nonneg β (f t))]

theorem operator_bound :
    Q β (combine j f) ≤ 32 * ∑ t, Q β (f t) :=
  le_trans (le_add_of_nonneg_right (mul_nonneg (by norm_num)
    (sum_nonneg fun t _ => div_nonneg (nonneg β _) (Nat.cast_nonneg B)))) (rows β per f h)

#print axioms row
#print axioms rows
#print axioms operator_bound
end ObliqueWilson.Time.Shear
