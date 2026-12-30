import WilsonTimeInk

/-!
A uniform fugacity produces a scaled orthogonal conjugation.
Compute traces of powers without dividing by the scaling factor.
-/
noncomputable section
open Matrix Finset
namespace ObliqueWilson.Time.Ink

def tilt (r z : ℝ) := ∑ i : Letter, z^i.val • M r i
def scalar (z : ℝ) := (5 + 6*z + 5*z^2)/16
def U (z : ℝ) : Mat := !![(1+z)/2, -(1-z)/4; (1-z)/4,(1+z)/2]

theorem unitary (z : ℝ) : (U z)ᵀ * U z = scalar z • (1 : Mat) := by
  ext i j
  fin_cases i <;> fin_cases j <;>
    norm_num [U,Matrix.mul_apply,Fin.sum_univ_two,Matrix.one_apply,scalar] <;> ring

theorem conjugate (r z : ℝ) : tilt r z = U z * T r * (U z)ᵀ := by
  ext i j
  fin_cases i <;> fin_cases j <;>
    norm_num [tilt,Fin.sum_univ_three,M,show (2:Letter) ≠ 1 by decide,
      show (2:Letter) ≠ 0 by decide,Matrix.mul_apply,Fin.sum_univ_two,U,T] <;> ring

theorem zero_tilt (r : ℝ) : tilt r 1 = T r := by
  have e : U 1 = 1 := by
    ext i j
    fin_cases i <;> fin_cases j <;> norm_num [U,Matrix.one_apply]
  rw [conjugate,e,transpose_one,one_mul,mul_one]

theorem tp (r s : ℝ) : T r * T s = T (r*s) := by
  ext i j
  fin_cases i <;> fin_cases j <;> norm_num [T,Matrix.mul_apply,Fin.sum_univ_two] <;> ring

theorem power (r : ℝ) (n : ℕ) : T r ^ n = T (r^n) := by
  induction n with
  | zero =>
    rw [pow_zero,pow_zero]
    ext i j
    fin_cases i <;> fin_cases j <;> norm_num [T,Matrix.one_apply]
  | succ n ih => rw [pow_succ,pow_succ,ih,tp]

theorem cycle (A B : Mat) (n : ℕ) : trace ((A*B)^n) = trace ((B*A)^n) := by
  cases n with
  | zero => simp
  | succ n =>
    rw [pow_succ,← mul_assoc,show (A*B)^n*A = A*(B*A)^n from
      by
        induction n with
        | zero => simp
        | succ n ih =>
          rw [pow_succ',pow_succ',mul_assoc,ih]
          simp only [mul_assoc]]
    rw [trace_mul_cycle,pow_succ']

theorem generating (r z : ℝ) (n : ℕ) :
    trace (tilt r z ^ n) = scalar z ^ n * (1+r^n) := by
  rw [conjugate,cycle,← mul_assoc,unitary,Matrix.smul_mul,one_mul,smul_pow,
    power,Matrix.trace_smul,smul_eq_mul,trace_fin_two]
  simp only [T,Matrix.of_apply,Matrix.cons_val_zero,Matrix.cons_val_one]
  ring

#print axioms unitary
#print axioms conjugate
#print axioms power
#print axioms cycle
#print axioms generating
end ObliqueWilson.Time.Ink
