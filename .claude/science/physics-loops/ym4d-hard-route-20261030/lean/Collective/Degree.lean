import Mathlib

/-! Derivative preservation under repeated compression in an
operator algebra. A level is a set of operators with range in a
specified subspace. Only its additive structure is needed. -/
open Finset
namespace Collective
noncomputable section

variable {R : Type*} [NormedRing R] [NormedAlgebra ℂ R] [CompleteSpace R]

/-- Transfer along k edges with an invariant end P. -/
def arc (A : ℂ → R) (P : R) : ℕ → ℂ → R
  | 0 => fun _ => P
  | k+1 => A * arc A P k

omit [NormedAlgebra ℂ R] [CompleteSpace R] in
theorem arcPower (A : ℂ → R) (P : R) (k : ℕ) (z : ℂ) :
    arc A P k z = A z ^ k * P := by
  induction k with
  | zero => simp [arc]
  | succ k ih => simp [arc, ih, pow_succ', mul_assoc]

omit [CompleteSpace R] in
theorem arcDiff (A : ℂ → R) (P : R) (d : Differentiable ℂ A) (k : ℕ) :
    Differentiable ℂ (arc A P k) := by
  induction k with
  | zero => exact differentiable_const _
  | succ k ih => exact d.mul ih

/-- If a derivative of order i raises the level by at most i,
projecting after every edge leaves all derivatives through m
unchanged. Neither a spectral gap nor a trace estimate is required. -/
theorem arcDegree (A : ℂ → R) (P C : R) (W : ℕ → AddSubmonoid R)
    (m : ℕ) (d : Differentiable ℂ A)
    (initial : ∀ j ≤ m, P ∈ W j)
    (step : ∀ i j, i+j ≤ m → ∀ x ∈ W j, iteratedDeriv i A 0 * x ∈ W (i+j))
    (fix : ∀ j ≤ m, ∀ x ∈ W j, C*x = x)
    (k : ℕ) : ∀ j ≤ m,
    iteratedDeriv j (arc A P k) 0 ∈ W j ∧
    iteratedDeriv j (arc (fun z => C*A z) P k) 0 =
      iteratedDeriv j (arc A P k) 0 := by
  induction k with
  | zero =>
    intro j hj
    refine ⟨?_, rfl⟩
    cases j with
    | zero => simpa [arc] using initial 0 hj
    | succ j =>
      simp [arc, iteratedDeriv_succ', (W (j+1)).zero_mem]
  | succ k ih =>
    intro j hj
    have lower (i : ℕ) (hi : i ∈ range (j+1)) :
        iteratedDeriv i A 0 * iteratedDeriv (j-i) (arc A P k) 0 ∈ W j := by
      have hi' : i ≤ j := by simpa using hi
      have h := step i (j-i) (by omega) _ (ih (j-i) (by omega)).1
      rwa [show i+(j-i)=j by omega] at h
    have dc : Differentiable ℂ (fun z => C*A z) := (differentiable_const C).mul d
    have f := arcDiff A P d k
    have g := arcDiff _ P dc k
    rw [arc, arc, iteratedDeriv_mul d.contDiff.contDiffAt f.contDiff.contDiffAt,
        iteratedDeriv_mul dc.contDiff.contDiffAt g.contDiff.contDiffAt]
    constructor
    · refine (W j).sum_mem fun i hi => ?_
      rw [mul_assoc, ← nsmul_eq_mul]
      exact (W j).nsmul_mem (lower i hi) _
    · refine sum_congr rfl fun i hi => ?_
      rw [iteratedDeriv_const_mul C d.contDiff.contDiffAt,
        (ih (j-i) (by omega)).2, mul_assoc, mul_assoc C,
        fix j hj _ (lower i hi), mul_assoc]

/-- In the application the linear functional includes the
positive-length complement, so it is continuous in operator norm. -/
theorem readDerivative (l : R →L[ℂ] ℂ) (f : ℂ → R) (d : Differentiable ℂ f)
    (j : ℕ) : iteratedDeriv j (fun z => l (f z)) 0 = l (iteratedDeriv j f 0) := by
  induction j generalizing f with
  | zero => simp
  | succ j ih =>
    have h : deriv (fun z => l (f z)) = fun z => l (deriv f z) := by
      funext z
      have a := (hasDerivAt_const (𝕜 := ℂ) z l).clm_apply (d z).hasDerivAt
      simpa using a.deriv
    rw [iteratedDeriv_succ', iteratedDeriv_succ', h, ih _ d.deriv]

#print axioms arcPower
#print axioms arcDiff
#print axioms arcDegree
#print axioms readDerivative
end
end Collective
