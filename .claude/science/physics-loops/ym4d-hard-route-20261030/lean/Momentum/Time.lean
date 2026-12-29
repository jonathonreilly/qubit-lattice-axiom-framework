import Mean
import Orbit

/-! A common rate on any invariant subspace from one bounded step.
The tangent estimate applies to an individual vector at any time scale. -/

open Filter TorusRedraw.Transfer Excitation
open scoped Topology InnerProductSpace NNReal
namespace Momentum
noncomputable section
variable {E : Type*} [NormedAddCommGroup E] [InnerProductSpace ℂ E]
    {T : ℝ≥0 → E →L[ℂ] E} {Ω : E}

def rate (N : ℕ) := -Real.log (ratio N) / 2

theorem positive_rate (N : ℕ) : 0 < rate N :=
  half_pos (neg_pos.mpr (Real.log_neg (ratio_bounds N).1 (ratio_bounds N).2))

theorem exponent (N : ℕ) : Real.exp (-rate N)^2 = ratio N := by
  rw [sq,← Real.exp_add,show -rate N + -rate N = Real.log (ratio N) by unfold rate; ring,
    Real.exp_log (ratio_bounds N).1]

theorem real_time (d : Dynamics T Ω) {m : ℝ} (hm : 0 < m) {x : E}
    (h : ∀ k : ℕ, ‖T 1 (T k x)‖^2 ≤ Real.exp (-m)^2 * ‖T k x‖^2) (t : ℝ≥0) :
    ‖T t x‖ ≤ Real.exp (-m * (t:ℝ)) * ‖x‖ := by
  have int (k : ℕ) : ‖T (k:ℝ≥0) x‖ ≤ Real.exp (-m*(k:ℝ)) * ‖x‖ := by
    induction k with
    | zero => simp [d.zero]
    | succ k ih =>
      rw [advance d,Nat.cast_succ,mul_add,mul_one,add_comm _ (-m),Real.exp_add,mul_assoc]
      apply le_trans _ (mul_le_mul_of_nonneg_left ih (Real.exp_pos _).le)
      apply (sq_le_sq₀ (norm_nonneg _) (by positivity)).mp
      rw [mul_pow]
      exact h k
  have bound (s : ℝ≥0) : ‖T s x‖ ≤ Real.exp (-m * (s:ℝ) + m) * ‖x‖ := by
    let k := ⌊(s:ℝ)⌋₊
    have hk : (k:ℝ≥0) ≤ s := by exact_mod_cast (Nat.floor_le s.2)
    have hl : (s:ℝ) < (k:ℝ)+1 := Nat.lt_floor_add_one _
    calc
      _ = ‖T (s-k) (T (k:ℝ≥0) x)‖ := by rw [← d.add, tsub_add_cancel_of_le hk]
      _ ≤ ‖T (k:ℝ≥0) x‖ := d.contraction _ _
      _ ≤ _ := (int k).trans (mul_le_mul_of_nonneg_right
        (Real.exp_le_exp.mpr (by nlinarith)) (norm_nonneg _))
  let S : ℝ≥0 → E →L[ℂ] E := fun s => T (s*t)
  have ds : Dynamics S Ω :=
    ⟨by simp [S,d.zero],by simp [S,add_mul,d.add],fun _ => d.symm _,fun _ => d.contraction _,
      fun _ => d.fixed _,d.unit⟩
  let r := Real.exp (-m * (t:ℝ))^2
  have hr : 0 < r := by unfold r; positivity
  have hh (k : ℕ) : orbit S x k ≤ r^k * (Real.exp m * ‖x‖)^2 := by
    unfold orbit S r
    rw [← pow_mul, mul_comm 2 k, pow_mul, ← mul_pow, ← Real.exp_nat_mul,
      ← mul_assoc, ← Real.exp_add]
    have e := bound ((k:ℝ≥0)*t)
    rw [NNReal.coe_mul,NNReal.coe_natCast,show -m * ((k:ℝ)*t) = k * (-m*(t:ℝ)) by ring] at e
    exact pow_le_pow_left₀ (norm_nonneg _) e _
  have hfirst : orbit S x 1 ≤ r * orbit S x 0 := by
    by_contra! hgt
    let a := orbit S x 1 - r * orbit S x 0
    have ha : 0 < a := sub_pos.mpr hgt
    obtain ⟨k,hk⟩ := exists_nat_gt ((r * (Real.exp m * ‖x‖)^2) / a)
    have hl := tangent hr (fun n => sq_nonneg ‖S n x‖) (curved ds x r) k
    change (k:ℝ) * max a 0 ≤ r * (orbit S x k / r^k) at hl
    rw [max_eq_left ha.le] at hl
    exact ((div_lt_iff₀ ha).mp hk).not_ge (hl.trans (mul_le_mul_of_nonneg_left
      ((div_le_iff₀ (pow_pos hr k)).mpr (by rw [mul_comm];exact hh k)) hr.le))
  apply (sq_le_sq₀ (norm_nonneg _) (by positivity)).mp
  simpa only [orbit,S,r,Nat.cast_one,one_mul,Nat.cast_zero,zero_mul,d.zero,mul_pow] using hfirst

#print axioms positive_rate
#print axioms exponent
#print axioms real_time
end
end Momentum
