import WilsonTimeInkForm
import WilsonTimeInkWord

/-!
Write the same cyclic product with the two marked sites
explicit. The two open paths are read in opposite orders.
Compute the generating function in these coordinates as well.
-/
noncomputable section
open Matrix Finset
namespace ObliqueWilson.Time.Ink

variable {m n : ℕ}

theorem expand (A B : Letter → Mat) (X : Word m → Mat) (Y : Word n → Mat) :
    (∑ a, A a) * (∑ x, X x) * (∑ b, B b) * (∑ y, Y y) =
    ∑ a, ∑ x, ∑ b, ∑ y, A a * X x * B b * Y y := by
  rw [sum_mul,sum_mul,sum_mul]
  refine sum_congr rfl fun a _ => ?_
  rw [mul_sum _ X,sum_mul,sum_mul]
  refine sum_congr rfl fun x _ => ?_
  rw [mul_sum _ B,sum_mul]
  exact sum_congr rfl fun b _ => mul_sum _ _ _

def avg (r : ℝ) (m n : ℕ) (F : Letter → Word m → Letter → Word n → ℝ) :=
  ∑ a, ∑ x, ∑ b, ∑ y, F a x b y * weight r m n a b x y

def sumM (r : ℝ) (f : Letter → ℝ) := ∑ a, f a • M r a
def sumL (r : ℝ) (g : Word m → ℝ) := ∑ x, g x • line r m x

theorem contract (r : ℝ) (f h : Letter → ℝ) (g : Word m → ℝ) (k : Word n → ℝ) :
    avg r m n (fun a x b y => f a * g x * h b * k y) =
    trace (sumM r f * sumL r g * sumM r h * (sumL r k)ᵀ) / (1+r^(m+n+2)) := by
  rw [sumM,sumM,sumL,sumL,Matrix.transpose_sum,expand]
  simp only [avg,Matrix.trace_sum,sum_div,Matrix.transpose_smul,Matrix.smul_mul,
    Matrix.mul_smul,Matrix.trace_smul,smul_eq_mul,weight]
  refine sum_congr rfl fun a _ => sum_congr rfl fun x _ =>
    sum_congr rfl fun b _ => sum_congr rfl fun y _ => ?_
  ring

theorem pgf {r : ℝ} (lo : 1/2 ≤ r) (m n : ℕ) (z : ℝ) :
    avg r m n (fun a x b y => z^(a.val + degree x + b.val + degree y)) =
      scalar z ^ (m+n+2) := by
  have rp : 0 < r := by linarith
  have e : (tilt r z)ᵀ = tilt r z := by
    simp only [tilt,Matrix.transpose_sum,Matrix.transpose_smul,symmetric]
  simp only [pow_add z]
  rw [contract r (fun a => z^a.val) (fun a => z^a.val) (fun x => z^degree x)
    (fun y => z^degree y)]
  unfold sumL sumM
  rw [transform,transform,Matrix.transpose_pow,e]
  change trace (tilt r z * tilt r z ^ m * tilt r z * tilt r z ^ n) / _ = _
  rw [← pow_succ',← pow_succ,← pow_add,show m+1+1+n=m+n+2 by omega,generating]
  exact mul_div_cancel_right₀ _ (by positivity)

theorem probability {r : ℝ} (lo : 1/2 ≤ r) (m n : ℕ) :
    avg r m n (fun _ _ _ _ => 1) = 1 := by
  simpa [show scalar 1 = 1 by norm_num [scalar]] using pgf lo m n 1

#print axioms expand
#print axioms contract
#print axioms pgf
#print axioms probability
end ObliqueWilson.Time.Ink
