import Mathlib

/-! A diagnostic finite transfer model, independent of the gauge
construction. Each step has weight two for holding the state
and one for either change. An insertion uses the orientation of
the states two steps apart. -/
noncomputable section
open Matrix Finset
namespace ObliqueWilson.Time.Staple.Cycle

abbrev State := Fin 3
abbrev Mat := Matrix State State ℝ

def T : Mat := !![2,1,1; 1,2,1; 1,1,2]
def C : Mat := !![0,1,-1; -1,0,1; 1,-1,0]
def marked : Mat := fun i j => (T^2) i j * C i j

theorem reflection (i j : State) : C j i = -C i j := by
  fin_cases i <;> fin_cases j <;> norm_num [C]

theorem step : T * marked = marked ∧ marked * T = marked ∧ trace (marked * marked) = -150 := by
  have e : marked = (5:ℝ) • C := by
    ext i j
    fin_cases i <;> fin_cases j <;>
      norm_num [marked,T,C,sq,Matrix.mul_apply,Fin.sum_univ_succ]
  rw [e]
  refine ⟨?_,?_,?_⟩
  · ext i j
    fin_cases i <;> fin_cases j <;> norm_num [T,C,Matrix.mul_apply,Fin.sum_univ_succ]
  · ext i j
    fin_cases i <;> fin_cases j <;> norm_num [T,C,Matrix.mul_apply,Fin.sum_univ_succ]
  · norm_num [C,Matrix.trace,Matrix.mul_apply,Fin.sum_univ_succ]

theorem travel (a b : ℕ) : T^a * marked * T^b = marked := by
  have l (n : ℕ) : T^n * marked = marked := by
    induction n with
    | zero => simp
    | succ n ih => rw [pow_succ,mul_assoc,step.1,ih]
  rw [l]
  induction b with
  | zero => simp
  | succ b ih => rw [pow_succ,← mul_assoc,ih,step.2.1]

theorem one_plane (a b : ℕ) (i : State) : (T^a * marked * T^b) i i = 0 := by
  rw [travel,marked]
  have e := reflection i i
  exact mul_eq_zero_of_right _ (by linarith only [e])

/-- The two insertions use two steps each. There are a and b
ordinary steps on the two complementary arcs. -/
def pair (a b : ℕ) :=
  -trace (marked * T^a * marked * T^b) / trace (T^(a+b+4))

theorem ordinary (n : ℕ) : trace (T^n) = (4:ℝ)^n + 2 := by
  let J : Mat := !![1,1,1; 1,1,1; 1,1,1]
  have e : T = 1 + J := by
    ext i j
    fin_cases i <;> fin_cases j <;> norm_num [T,J,Matrix.one_apply]
  have z : T * J = (4:ℝ) • J := by
    ext i j
    fin_cases i <;> fin_cases j <;> norm_num [T,J,Matrix.mul_apply,Fin.sum_univ_succ]
  have p (k : ℕ) : T^k * J = (4:ℝ)^k • J := by
    induction k with
    | zero => simp
    | succ k ih => rw [pow_succ',mul_assoc,ih,Matrix.mul_smul,z,smul_smul,pow_succ]
  induction n with
  | zero => norm_num [Matrix.trace,Fin.sum_univ_succ]
  | succ n ih =>
    have t : T^(n+1) = T^n + (4:ℝ)^n • J := by
      rw [pow_succ,show T^n * T = T^n * (1 + J) from congrArg (T^n * ·) e,
        Matrix.mul_add,Matrix.mul_one,p]
    have j : trace J = 3 := by norm_num [J,Matrix.trace,Fin.sum_univ_succ]
    rw [t,trace_add,ih,trace_smul,smul_eq_mul,j,pow_succ]
    ring

theorem plateau (a b : ℕ) : pair a b = 150 / ((4:ℝ)^(a+b+4) + 2) := by
  have k (n : ℕ) : marked * T^n = marked := by simpa using travel 0 n
  rw [pair,k,Matrix.mul_assoc,k,step.2.2,neg_neg,ordinary]

theorem no_drop (a b : ℕ) {q : ℝ} (h : q < 1) :
    q * pair a (b+1) < pair (a+1) b := by
  rw [plateau,plateau,show a+1+b = a+(b+1) by omega]
  exact mul_lt_of_lt_one_left (by positivity) h

#print axioms one_plane
#print axioms plateau
#print axioms no_drop
end ObliqueWilson.Time.Staple.Cycle
