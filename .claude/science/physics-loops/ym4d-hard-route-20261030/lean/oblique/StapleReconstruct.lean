import StapleCompare

/-! A fixed additive error for bounded nonnegative scores goes
to zero after translating and rescaling. -/
noncomputable section
open MeasureTheory YangMills.Wilson Finset
namespace ObliqueWilson.Time.Staple
open Fold Wave Information Response Columns Shear
attribute [local instance] Response.countable Response.prob
variable {N : ℕ} [NeZero N] (β : ℝ) {f : Obs G N}
namespace Binary

variable {A B H : Region N} {K : ℝ} (hp : 0 ≤ K) (a : Compare β A B H K)
  {x y : Obs G N} (r : A.reads x) (t : B.reads y)

include hp a r t in
theorem coarse {n : ℕ} (b : fits x n) (c : fits y n) :
    ∃ z : Obs G N, H.reads z ∧ err β x z ≤ K*err β x y + (K+2) := by
  let ε : ℝ := 1/(n+1:ℝ)
  have e : 0 < ε := by unfold ε; positivity
  choose v kv dv using fun i => a x y r t i ε e
  refine ⟨∑ i ∈ range n, v i,?_,?_⟩
  · intro U V
    simp only [ContinuousMap.sum_apply,show ∀ i, v i (sew H.d H.k U V) = v i U from fun i => kv i U V]
  have j := sum_le_sum (s:=range n) fun i _ => dv i
  rw [sum_add_distrib,← mul_sum,sum_const,card_range,nsmul_eq_mul] at j
  have d : ((n:ℝ)+1)*ε = 1 := mul_div_cancel₀ _ (by positivity)
  linarith only [total β x v n b,j,mul_le_mul_of_nonneg_left (cost β x y n b c) hp,d,e]

def shift (s m : ℝ) (x : Obs G N) : Obs G N :=
  ⟨fun U => s * (x U + m), continuous_const.mul (x.continuous.add continuous_const)⟩

omit [NeZero N] in
theorem shift_reads {A : Region N} {g : Obs G N} (k : A.reads g) (s m : ℝ) :
    A.reads (shift s m g) := by
  intro U V
  change s * (g _ + m) = s * (g U + m)
  rw [k U V]

include hp a r t in
theorem recover {δ : ℝ} (d : 0 < δ) :
    ∃ z : Obs G N, H.reads z ∧ err β x z ≤ K * err β x y + δ := by
  let s := (K+2)/δ
  have p : 0 < s := by unfold s; positivity
  let m := ‖x‖ + ‖y‖
  obtain ⟨n,hn⟩ := exists_nat_ge (s*(m+m))
  have fit (g : Obs G N) (l : ‖g‖ ≤ m) : fits (shift s m g) n := by
    intro U
    have h : |g U| ≤ m := by
      rw [← Real.norm_eq_abs]
      exact (g.norm_coe_le_norm U).trans l
    change 0 ≤ s*(g U+m) ∧ s*(g U+m) ≤ n
    exact ⟨mul_nonneg p.le (by linarith only [(abs_le.mp h).1]),
      (mul_le_mul_of_nonneg_left (add_le_add_left (abs_le.mp h).2 _) p.le).trans hn⟩
  obtain ⟨v,k,b⟩ := coarse β hp a (shift_reads r s m) (shift_reads t s m)
    (fit x (le_add_of_nonneg_right (norm_nonneg _))) (fit y (le_add_of_nonneg_left (norm_nonneg _)))
  let z : Obs G N := ⟨fun U => v U/s - m,(v.continuous.div_const _).sub continuous_const⟩
  refine ⟨z,?_,?_⟩
  · intro U V
    change v _ / s - m = v U / s - m
    rw [k U V]
  have l (U) : |shift s m x U - v U| = s * |x U - z U| := by
    rw [show s * |x U - z U| = |s*(x U-z U)| by rw [abs_mul,abs_of_pos p]]
    apply congrArg abs
    change s*(x U+m)-v U = s*(x U-(v U/s-m))
    field_simp
    ring
  have j (U) : |shift s m x U - shift s m y U| = s * |x U-y U| := by
    change |s*(x U+m)-s*(y U+m)| = _
    rw [← mul_sub,add_sub_add_right_eq_sub,abs_mul,abs_of_pos p]
  simp only [err,l,j,integral_const_mul] at b
  have e : s*δ = K+2 := div_mul_cancel₀ _ d.ne'
  apply le_of_mul_le_mul_left _ p
  unfold err
  linarith only [b,e]

#print axioms coarse
#print axioms recover
end Binary
end ObliqueWilson.Time.Staple
