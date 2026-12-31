import WilsonShearMinimum

/-! A finite positive Hankel form is nonnegative on every
pointwise nonnegative polynomial within twice its order. -/
noncomputable section
open MeasureTheory Real Finset StressCharge Filter Topology
namespace ObliqueWilson.Time.Shear.Probe.LocalTime
open Smear
namespace Moments
open Polynomial

variable {d : ℕ} (φ : ℝ[X] →ₗ[ℝ] ℝ)

def Positive (d : ℕ) := ∀ q : ℝ[X], q.natDegree ≤ d → 0 ≤ φ (q^2)

theorem weighted (pos : Positive φ d) (n : ℕ) (p q : ℝ[X])
    (h : ∀ x, 0 ≤ p.eval x) (a : p.natDegree ≤ n)
    (size : p.natDegree + 2*q.natDegree ≤ 2*d) : 0 ≤ φ (p * q^2) := by
  induction n generalizing p q with
  | zero =>
    have k := eq_C_of_natDegree_eq_zero (Nat.eq_zero_of_le_zero a)
    have v := h 0
    rw [k,eval_C] at v
    rw [k,← smul_eq_C_mul,map_smul,smul_eq_mul]
    exact mul_nonneg v (pos q (by omega))
  | succ n ih =>
    by_cases z : p.natDegree = 0
    · exact ih p q h (by omega) size
    obtain ⟨u,r,eq,deg,non⟩ := peel (Nat.pos_of_ne_zero z) h
    have b : (q*(X-C u)).natDegree ≤ q.natDegree + 1 := by
      exact natDegree_mul_le.trans (Nat.add_le_add_left (natDegree_X_sub_C u).le _)
    have y := ih r (q*(X-C u)) non (by omega) (by omega)
    have g : p*q^2 = p.eval u • q^2 + r*(q*(X-C u))^2 := by
      rw [smul_eq_C_mul]
      calc
        _ = (C (p.eval u)+(X-C u)^2*r)*q^2 := congrArg (· * q^2) eq
        _ = _ := by ring
    rw [g,map_add,map_smul,smul_eq_mul]
    exact add_nonneg (mul_nonneg (h u) (pos q (by omega))) y

theorem positive (pos : Positive φ d) {p : ℝ[X]} (size : p.natDegree ≤ 2*d)
    (h : ∀ x, 0 ≤ p.eval x) : 0 ≤ φ p := by
  simpa using weighted φ pos _ p 1 h le_rfl (by simpa using size)

def functional (g : ℕ → ℝ) : ℝ[X] →ₗ[ℝ] ℝ :=
  lsum fun i => (g i) • LinearMap.id

theorem on_monomial (g : ℕ → ℝ) (i : ℕ) (c : ℝ) :
    functional g (C c * X^i) = c * g i := by
  rw [functional,lsum_apply,C_mul_X_pow_eq_monomial,sum_monomial_index]
  · simp [mul_comm]
  simp

#print axioms positive
#print axioms on_monomial
end Moments
end ObliqueWilson.Time.Shear.Probe.LocalTime
