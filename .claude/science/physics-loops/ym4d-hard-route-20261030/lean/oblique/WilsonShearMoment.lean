import WilsonShearPositivity

/-! Test the same Hankel form on a square with arbitrary integer
spacing and offset. -/
noncomputable section
open MeasureTheory Real Finset StressCharge Filter Topology
namespace ObliqueWilson.Time.Shear.Probe.LocalTime
open Smear
namespace Moments
open Polynomial

variable (g : ℕ → ℝ) (p : ℝ[X]) {d : ℕ}

theorem on_power (i : ℕ) : functional g (X^i) = g i := by
  simpa using on_monomial g i 1

theorem on_scalar (s : ℝ) : functional g (C s) = s * g 0 := by
  simpa using on_monomial g 0 s

theorem representation (n : ℕ) (k : p.natDegree ≤ d) :
    p.comp (X^n) = ∑ i ∈ range (d+1), C (p.coeff i) * X^(n*i) := by
  have a := p.as_sum_range_C_mul_X_pow' (Nat.lt_succ_of_le k)
  calc
    _ = compRingHom (X^n) (∑ i ∈ range (d+1), C (p.coeff i) * X^i) :=
      congrArg (compRingHom (X^n)) a
    _ = _ := by
      rw [map_sum]
      refine sum_congr rfl fun i _ => ?_
      change (C (p.coeff i) * X^i).comp (X^n) = _
      rw [mul_comp,C_comp,pow_comp,X_comp,pow_mul]

theorem spaced (n r : ℕ) (k : p.natDegree ≤ d) :
    functional g (X^r * p.comp (X^n)^2) =
      ∑ i ∈ range (d+1), ∑ l ∈ range (d+1), p.coeff i * p.coeff l * g (r+n*(i+l)) := by
  rw [representation p n k,sq,Finset.sum_mul_sum,mul_sum,map_sum]
  refine sum_congr rfl fun i _ => ?_
  rw [mul_sum,map_sum]
  refine sum_congr rfl fun l _ => ?_
  rw [← on_monomial]
  apply congrArg
  rw [map_mul,mul_add,pow_add,pow_add]
  ring

theorem hankel (k : p.natDegree ≤ d) :
    functional g (p^2) =
      ∑ i ∈ range (d+1), ∑ l ∈ range (d+1), p.coeff i * p.coeff l * g (i+l) := by
  simpa using spaced g p 1 0 k

#print axioms spaced
#print axioms hankel
end Moments
end ObliqueWilson.Time.Shear.Probe.LocalTime
