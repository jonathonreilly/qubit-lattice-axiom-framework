import WilsonTimeInkSplit

/-!
All normalized uniform-source generating functions agree.
A two-site measurement detects the free parameter.
-/
noncomputable section
open Matrix Finset
namespace ObliqueWilson.Time.Ink

def label (a : Letter) : ℝ := (a.val : ℝ) - 1
def D (r : ℝ) : Mat := !![(1-r)/4,0; 0,-(1-r)/4]

theorem bounded (a : Letter) : |label a| ≤ 1 := by
  fin_cases a <;> norm_num [label]

theorem mark (r : ℝ) : sumM r label = D r := by
  ext i j
  fin_cases i <;> fin_cases j <;>
    norm_num [sumM,Fin.sum_univ_three,M,label,D,show (2:Letter) ≠ 1 by decide,
      show (2:Letter) ≠ 0 by decide] <;> ring

theorem base (r : ℝ) : sumM r (fun _ => 1) = T r := by
  simpa only [sumM,tilt,one_pow] using zero_tilt r

theorem insert (r : ℝ) (m n : ℕ) (f h : Letter → ℝ) :
    avg r m n (fun a _ b _ => f a * h b) =
    trace (sumM r f * T (r^m) * sumM r h * T (r^n)) / (1+r^(m+n+2)) := by
  have e (s : ℝ) : (T s)ᵀ = T s := by
    ext i j
    fin_cases i <;> fin_cases j <;> rfl
  simpa only [mul_one,sumL,one_smul,summed,e] using
    contract r f h (fun _ : Word m => 1) (fun _ : Word n => 1)

theorem centered (r : ℝ) (m n : ℕ) :
    avg r m n (fun a _ _ _ => label a) = 0 := by
  have h := insert r m n label (fun _ => 1)
  simp only [mul_one,mark,base,mul_assoc,tp] at h
  rw [h]
  apply div_eq_zero_iff.mpr
  left
  simp [trace_fin_two,D,T]
  ring

def pair (r : ℝ) (m n : ℕ) := avg r m n (fun a _ b _ => label a * label b)

theorem correlation (r : ℝ) (m n : ℕ) :
    pair r m n = ((1-r)/4)^2 * (r^m + r^n) / (1+r^(m+n+2)) := by
  rw [pair,insert,mark,trace_fin_two]
  congr 1
  simp [D,T,Matrix.mul_apply,Fin.sum_univ_two]
  ring

theorem different (m n : ℕ) :
    (∀ z, avg (1/2) m n (fun a x b y => z^(a.val + degree x + b.val + degree y)) =
      avg 1 m n (fun a x b y => z^(a.val + degree x + b.val + degree y))) ∧
    pair 1 m n = 0 ∧ 0 < pair (1/2) m n := by
  refine ⟨fun z => ?_,?_,?_⟩
  · rw [pgf le_rfl,pgf (by norm_num)]
  · simp [correlation]
  · rw [correlation]
    norm_num
    positivity

#print axioms mark
#print axioms insert
#print axioms centered
#print axioms correlation
#print axioms different
end ObliqueWilson.Time.Ink
