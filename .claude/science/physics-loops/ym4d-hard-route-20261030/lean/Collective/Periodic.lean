import Degree
import Moment

/-! A periodic moment estimate from growth of the compressed trace. -/
open Real
namespace Collective
noncomputable section

variable {R : Type*} [NormedRing R]

theorem insertCompression (A C P : R) (cc : C*C = C) (cp : C*P = P)
    (k : ℕ) : (C*A)^k * P = (C*A*C)^k * P := by
  have eq (j : ℕ) : C*((C*A)^j * P) = (C*A)^j * P := by
    cases j with
    | zero => simpa using cp
    | succ j => rw [pow_succ', ← mul_assoc C, ← mul_assoc C, ← mul_assoc C, cc]
  induction k with
  | zero => simp
  | succ k ih =>
    rw [pow_succ', pow_succ', mul_assoc, mul_assoc (C*A*C), ← ih, mul_assoc (C*A) C, eq]

variable [NormedAlgebra ℂ R] [CompleteSpace R]

/-- l contains the normalized complementary part of the trace.
Only the compression with degree cutoff 2*r needs a growth bound. -/
theorem periodicMoment (A : ℂ → R) (P C : R) (W : ℕ → AddSubmonoid R)
    (l : R →L[ℂ] ℂ) (k r : ℕ) (hr : 0 < r)
    (d : Differentiable ℂ A) (cc : C*C = C)
    (initial : ∀ j ≤ 2*r, P ∈ W j)
    (step : ∀ i j, i+j ≤ 2*r → ∀ x ∈ W j, iteratedDeriv i A 0 * x ∈ W (i+j))
    (fix : ∀ j ≤ 2*r, ∀ x ∈ W j, C*x = x)
    {D L v : ℝ} (hv : 0 < v)
    (growth : ∀ z : ℂ, ‖l ((C * A z * C)^k * P)‖ ≤ D^(2*r) * exp (L*v*‖z‖^2)) :
    ‖iteratedDeriv (2*r) (fun z => l (A z ^ k * P)) 0‖ ≤
      (4 * r * v * D^2 * exp L)^r := by
  have dc : Differentiable ℂ (fun z => C*A z) := (differentiable_const C).mul d
  have g := arcDiff _ P dc k
  have f := arcDiff _ P d k
  have cp := fix 0 (Nat.zero_le _) P (initial 0 (Nat.zero_le _))
  have replace : (fun z => l (A z ^ k * P)) = fun z => l (arc A P k z) := by
    funext z
    rw [arcPower]
  rw [replace, readDerivative l _ f,
    ← (arcDegree A P C W (2*r) d initial step fix k (2*r) le_rfl).2,
    ← readDerivative l _ g]
  refine cauchyMoment _ r hr hv (l.differentiable.comp g) ?_
  intro z
  rw [arcPower, insertCompression _ _ _ cc cp]
  exact growth z

#print axioms insertCompression
#print axioms periodicMoment
end
end Collective
