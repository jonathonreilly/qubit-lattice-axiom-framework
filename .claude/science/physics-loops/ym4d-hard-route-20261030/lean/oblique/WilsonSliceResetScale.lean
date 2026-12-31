import WilsonSliceResetReading

/-!
The dyadic samples stay bounded above and away from zero after
critical rescaling, uniformly through the last available mode.
-/
noncomputable section
open Finset
namespace ObliqueWilson.Time.Reset

theorem at_scale (m : ℕ) : stay m ^ (2*2^m) = 1/1024 := by
  rw [stay,← Real.exp_nat_mul]
  push_cast
  rw [show 2*2^m*(-Real.log 32/2^m) = -(2*Real.log 32) by field_simp,
    Real.exp_neg,show (2:ℝ) = ↑(2:ℕ) by norm_num,Real.exp_nat_mul,Real.exp_log (by norm_num)]
  norm_num

theorem doubling (j : ℕ) : stay (j+1) ^ 2 = stay j := by
  rw [stay,← Real.exp_nat_mul,stay,pow_succ]
  congr 1
  push_cast
  field_simp

theorem first (m : ℕ) : 256^m * stay 0 ^ (2*2^m) ≤ (1/2:ℝ)^m := by
  have a : stay 0 ^ 2 = 1/1024 := by simpa using at_scale 0
  rw [pow_mul,a]
  have b : m ≤ (2:ℕ)^m := (Nat.lt_two_pow_self).le
  have c : (1/1024:ℝ)^(2^m) ≤ (1/512:ℝ)^m :=
    (pow_le_pow_of_le_one (by norm_num : (0:ℝ) ≤ 1/1024) (by norm_num) b).trans
      (pow_le_pow_left₀ (by norm_num) (by norm_num) _)
  exact (mul_le_mul_of_nonneg_left c (by positivity : 0 ≤ (256:ℝ)^m)).trans_eq
    (by rw [← mul_pow]; norm_num)

theorem recurrence (K n : ℕ) :
    raw (K+1) (2*n) = stay 0 ^ (2*(2*n)) + raw K n / 256 := by
  rw [raw,sum_range_succ',raw,sum_div,add_comm]
  have z : mass 0 = 1 := by norm_num [mass]
  rw [z,one_mul]
  apply congrArg (_ + ·)
  apply sum_congr rfl
  intro j _
  rw [pow_mul,doubling,mass,mass,pow_succ]
  ring

theorem upper (K m : ℕ) (h : m ≤ K) :
    256^m * raw K (2^m) ≤ 4 - 2 * (1/2:ℝ)^m := by
  induction m generalizing K with
  | zero =>
    norm_num
    apply le_trans _ (size K).2
    apply sum_le_sum
    intro i _
    exact mul_le_of_le_one_right (by unfold mass; positivity)
      (pow_le_one₀ (live i).1.le (live i).2.le)
  | succ m ih =>
    cases K with
    | zero => omega
    | succ K =>
      have t := first (m+1)
      rw [pow_succ' 2 m] at t
      rw [pow_succ' 2 m,recurrence]
      rw [pow_succ (256:ℝ),pow_succ (1/2:ℝ)] at t ⊢
      linarith only [t,ih K (by omega),show 0 ≤ (1/2:ℝ)^m by positivity]

theorem band (K m : ℕ) (h : m ≤ K) :
    1/2048 ≤ 256^m * signal K (2^m) ∧ 256^m * signal K (2^m) ≤ 4 := by
  have z := total_pos K
  rw [signal_eq,← mul_div_assoc,le_div_iff₀ z,div_le_iff₀ z]
  constructor
  · have a : mass m * stay m ^ (2*2^m) ≤ raw K (2^m) := by
      exact single_le_sum (f:=fun j => mass j * stay j ^ (2*2^m))
        (fun j _ => mul_nonneg (by unfold mass; positivity) (pow_nonneg (live j).1.le _))
        (mem_range.mpr (Nat.lt_succ_of_le h))
    have v := mul_le_mul_of_nonneg_left a (by positivity : 0 ≤ (256:ℝ)^m)
    rw [at_scale,← mul_assoc,mass,← mul_pow,show (256:ℝ)*(1/256)=1 by norm_num,one_pow] at v
    linarith only [v,(size K).2]
  linarith only [upper K m h,(size K).1,show 0 ≤ (1/2:ℝ)^m by positivity]

#print axioms at_scale
#print axioms recurrence
#print axioms upper
#print axioms band
end ObliqueWilson.Time.Reset
