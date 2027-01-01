import StapleReconstruct

/-! Signed squaring preserves the order of threshold events.
Its inverse costs a factor of two in the squared error. -/
noncomputable section
open MeasureTheory YangMills.Wilson Finset
namespace ObliqueWilson.Time.Staple
open Fold Wave Information Response Columns Shear
attribute [local instance] Response.countable Response.prob
variable {N : ℕ} [NeZero N] (β : ℝ) {f : Obs G N}
namespace Binary

def signed (x : ℝ) := x * |x|
def root (y : ℝ) := Real.sqrt y - Real.sqrt (-y)

theorem inverse (y : ℝ) : signed (root y) = y := by
  rcases le_total 0 y with p|p
  · rw [root,Real.sqrt_eq_zero_of_nonpos (neg_nonpos.mpr p),sub_zero,
      signed,abs_of_nonneg (Real.sqrt_nonneg _),Real.mul_self_sqrt p]
  rw [root,Real.sqrt_eq_zero_of_nonpos p,zero_sub,signed,abs_neg,
    abs_of_nonneg (Real.sqrt_nonneg _),neg_mul,Real.mul_self_sqrt (neg_nonneg.mpr p),neg_neg]

theorem lower (x y : ℝ) : (x-y)^2 ≤ 2 * |signed x - signed y| := by
  have l := le_abs_self (signed x - signed y)
  have r := neg_le_abs (signed x - signed y)
  unfold signed at l r ⊢
  rcases le_total 0 x with a|a <;> rcases le_total 0 y with b|b
  · rw [abs_of_nonneg a,abs_of_nonneg b] at l r ⊢
    rcases le_total x y with h|h
    · linarith only [r,mul_nonneg (sub_nonneg.mpr h) a,sq_nonneg (x-y)]
    · linarith only [l,mul_nonneg (sub_nonneg.mpr h) b,sq_nonneg (x-y)]
  · rw [abs_of_nonneg a,abs_of_nonpos b] at l ⊢
    linarith only [l,sq_nonneg (x+y)]
  · rw [abs_of_nonpos a,abs_of_nonneg b] at r ⊢
    linarith only [r,sq_nonneg (x+y)]
  rw [abs_of_nonpos a,abs_of_nonpos b] at l r ⊢
  rcases le_total x y with h|h
  · linarith only [r,mul_nonneg (sub_nonneg.mpr h) (neg_nonneg.mpr b),sq_nonneg (x-y)]
  · linarith only [l,mul_nonneg (sub_nonneg.mpr h) (neg_nonneg.mpr a),sq_nonneg (x-y)]

theorem upper {K : ℝ} (p : 0 ≤ K) (x y : ℝ) :
    8*K * |signed x - signed y| ≤ 32*K^2 * ((x-y)*(x-y)) + (x*x+y*y) := by
  have a : |signed x-signed y| ≤ |x| * |x-y| + |x-y| * |y| := by
    refine (abs_sub_le _ (x * |y|) _).trans ?_
    rw [signed,signed,← mul_sub,← sub_mul,abs_mul,abs_mul,abs_abs]
    exact add_le_add (mul_le_mul_of_nonneg_left (abs_abs_sub_abs_le_abs_sub _ _) (abs_nonneg _))
      le_rfl
  have l := sq_nonneg (4*K * |x-y| - |x|)
  have r := sq_nonneg (4*K * |x-y| - |y|)
  rw [sub_sq,mul_pow,sq_abs,sq_abs] at l r
  linarith only [l,r,mul_le_mul_of_nonneg_left a (show 0 ≤ 8*K by positivity)]

def transform (x : Obs G N) : Obs G N :=
  ⟨fun U => signed (x U), x.continuous.mul x.continuous.abs⟩

def restore (y : Obs G N) : Obs G N :=
  ⟨fun U => root (y U), y.continuous.sqrt.sub y.continuous.neg.sqrt⟩

omit [NeZero N] in
theorem acts {A : Region N} (k : A.reads f) : A.reads (transform f) :=
  fun U V => congrArg signed (k U V)

omit [NeZero N] in
theorem back {A : Region N} (k : A.reads f) : A.reads (restore f) :=
  fun U V => congrArg root (k U V)

#print axioms inverse
#print axioms lower
#print axioms upper
end Binary
end ObliqueWilson.Time.Staple
