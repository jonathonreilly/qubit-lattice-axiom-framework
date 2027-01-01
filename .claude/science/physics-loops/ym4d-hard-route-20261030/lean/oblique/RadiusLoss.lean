import RadiusCuts

/-! A fixed additive tolerance costs a fixed fraction of the error
floor at each step, even if the comparison constants vary. -/
noncomputable section
open MeasureTheory YangMills.Wilson Finset
namespace ObliqueWilson.Time.Staple.Radius
open Fold Wave Information Response Columns Shear
open Strip _root_.ObliqueWilson.Time.Staple.Binary
attribute [local instance] Response.countable Response.prob
variable {N : ℕ} [NeZero N] (β : ℝ) {f : Obs G N}

variable {A B H : Region N} {K δ : ℝ} (h : Cuts β A B H K δ) (p : 0 ≤ K)
  {x y : Obs G N} (r : A.reads x) (t : B.reads y)

include h p r t

theorem recover (a : ∀ U, |x U| ≤ 16) (b : ∀ U, |y U| ≤ 16)
    {ε : ℝ} (e : 0 < ε) :
    ∃ z : Obs G N, H.reads z ∧ err β x z ≤ K*err β x y + 32*δ + ε := by
  obtain ⟨m,hm⟩ := exists_nat_gt ((K+2)/ε)
  have pos : 0 < (m:ℝ) := lt_trans (by positivity) hm
  have fit (g : Obs G N) (l : ∀ U, |g U| ≤ 16) :
      fits (Binary.shift m 16 g) (32*m) := by
    intro U
    change 0 ≤ (m:ℝ)*(g U+16) ∧ (m:ℝ)*(g U+16) ≤ ((32*m:ℕ):ℝ)
    push_cast
    have w := abs_le.mp (l U)
    constructor
    · exact mul_nonneg pos.le (by linarith only [w])
    rw [mul_comm]
    exact mul_le_mul_of_nonneg_right (by linarith only [w]) pos.le
  obtain ⟨v,k,d⟩ := Radius.coarse β h p (shift_reads r m 16) (shift_reads t m 16)
    (fit x a) (fit y b)
  let z : Obs G N := ⟨fun U => v U/m - 16,(v.continuous.div_const _).sub continuous_const⟩
  refine ⟨z,?_,?_⟩
  · intro U V
    change v _ / m - 16 = v U / m - 16
    rw [k U V]
  have l (U) : |Binary.shift m 16 x U - v U| = m * |x U - z U| := by
    rw [show m * |x U - z U| = |(m:ℝ)*(x U-z U)| by rw [abs_mul,abs_of_pos pos]]
    apply congrArg abs
    change (m:ℝ)*(x U+16)-v U = m*(x U-(v U/m-16))
    field_simp
    ring
  have j (U) : |Binary.shift m 16 x U - Binary.shift m 16 y U| = m * |x U-y U| := by
    change |(m:ℝ)*(x U+16)-m*(y U+16)| = _
    rw [← mul_sub,add_sub_add_right_eq_sub,abs_mul,abs_of_pos pos]
  simp only [err,l,j,integral_const_mul,Nat.cast_mul,Nat.cast_ofNat] at d
  apply le_of_mul_le_mul_left _ pos
  unfold err
  linarith only [d,(div_lt_iff₀ e).mp hm]

theorem loss (a : ∀ U, |x U| ≤ 4) (b : ∀ U, |y U| ≤ 4)
    (z : H.given ct β x = 0) (c : Q β y ≤ Q β x) :
    Q β x ≤ 16*K^2*Q β (x-y) + 128*δ := by
  have d (g : Obs G N) (l : ∀ U, |g U| ≤ 4) (U) : |transform g U| ≤ 16 := by
    change |g U * (|g U|)| ≤ 16
    rw [abs_mul,abs_abs]
    exact (mul_self_le_mul_self (abs_nonneg _) (l U)).trans (by norm_num)
  have j : Q β x ≤ 2*K*err β (transform x) (transform y) + 64*δ := by
    by_contra! bad
    let ε := (Q β x - (2*K*err β (transform x) (transform y) + 64*δ))/4
    have e : 0 < ε := div_pos (sub_pos.mpr bad) (by norm_num)
    obtain ⟨v,hv,k⟩ := Radius.recover β h p (acts r) (acts t) (d x a) (d y b) e
    have m := (Strip.optimal β H x _ (Binary.back hv)).trans (lower_int β x v)
    rw [z,show Q β (0 : Obs G N) = 0 from map_zero _] at m
    unfold ε at k e
    linarith only [m,k,e]
  linarith only [c,j,upper_int β p x y]

#print axioms recover
#print axioms loss
end ObliqueWilson.Time.Staple.Radius
