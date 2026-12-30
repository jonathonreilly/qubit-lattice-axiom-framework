import WilsonTimeInk

/-!
For two fixed boundary letters, the sum against a test and
its reflection is a nonnegative matrix quadratic form.
-/
noncomputable section
open Matrix Finset
namespace ObliqueWilson.Time.Ink

def Form (B : Mat) (x y : ℝ) :=
  x * (B 0 0 * x + B 0 1 * y) + y * (B 1 0 * x + B 1 1 * y)

theorem quadratic {B : Mat} (b : Dom B) (x y : ℝ) : 0 ≤ Form B x y := by
  obtain ⟨h,p,q,s⟩ := b
  have v := add_nonneg (mul_nonneg p (sq_nonneg (x+y)))
    (add_nonneg (mul_nonneg (sub_nonneg.mpr q) (sq_nonneg x))
      (mul_nonneg (sub_nonneg.mpr s) (sq_nonneg y)))
  apply v.trans_eq
  rw [Form,← h]
  ring

theorem sandwich {A B : Mat} (a : Dom A) (b : Dom B) (X : Mat) :
    0 ≤ trace (A * X * B * Xᵀ) := by
  obtain ⟨h,p,q,s⟩ := a
  have v := add_nonneg
    (mul_nonneg p (quadratic b (X 0 0 + X 1 0) (X 0 1 + X 1 1)))
    (add_nonneg (mul_nonneg (sub_nonneg.mpr q) (quadratic b (X 0 0) (X 0 1)))
      (mul_nonneg (sub_nonneg.mpr s) (quadratic b (X 1 0) (X 1 1))))
  apply v.trans_eq
  simp only [Form,trace_fin_two,Matrix.mul_apply,Fin.sum_univ_two,transpose_apply,← h]
  ring

def weight (r : ℝ) (m n : ℕ) (a b : Letter) (x : Word m) (y : Word n) :=
  trace (M r a * line r m x * M r b * (line r n y)ᵀ) / (1+r^(m+n+2))

variable {r : ℝ} (lo : 1/2 ≤ r) (hi : r ≤ 1)
include lo hi

theorem prob (m n : ℕ) (a b : Letter) (x : Word m) (y : Word n) :
    0 ≤ weight r m n a b x y := by
  have rp : 0 < r := by linarith
  unfold weight
  apply div_nonneg _ (by positivity)
  rw [Matrix.trace]
  apply sum_nonneg
  intro j _
  rw [Matrix.diag_apply,Matrix.mul_apply]
  apply sum_nonneg
  intro k _
  apply mul_nonneg _ (line_nn lo hi _ _ _ _)
  rw [Matrix.mul_apply]
  apply sum_nonneg
  intro i _
  apply mul_nonneg _ (entries lo hi _ _ _)
  rw [Matrix.mul_apply]
  exact sum_nonneg fun _ _ => mul_nonneg (entries lo hi _ _ _) (line_nn lo hi _ _ _ _)

theorem reflect (n : ℕ) (F : Letter → Letter → Word n → ℝ) :
    0 ≤ ∑ a, ∑ b, ∑ x, ∑ y, F a b x * F a b y * weight r n n a b x y := by
  have rp : 0 < r := by linarith
  refine sum_nonneg fun a _ => sum_nonneg fun b _ => ?_
  have p := sandwich (dom lo hi a) (dom lo hi b) (∑ x, F a b x • line r n x)
  have q := div_nonneg p (by positivity : 0 ≤ 1+r^(n+n+2))
  apply q.trans_eq
  simp only [Matrix.transpose_sum,Matrix.transpose_smul,mul_sum,sum_mul,
    Matrix.trace_sum,Matrix.smul_mul,Matrix.mul_smul,Matrix.trace_smul,
    smul_eq_mul,weight,sum_div,mul_div_assoc,mul_assoc]
  rw [Finset.sum_comm]
  refine sum_congr rfl fun x _ => sum_congr rfl fun y _ => ?_
  ring

#print axioms quadratic
#print axioms sandwich
#print axioms prob
#print axioms reflect
end ObliqueWilson.Time.Ink
