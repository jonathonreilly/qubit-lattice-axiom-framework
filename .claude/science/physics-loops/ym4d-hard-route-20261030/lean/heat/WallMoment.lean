import Mathlib.MeasureTheory.Integral.Bochner.Set
import Mathlib.Analysis.SpecialFunctions.Pow.Real
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Positivity
import Mathlib.Tactic.GCongr
import Mathlib.Tactic.Ring

/-!
Move a spatial momentum bound at a long distance to a fixed positive
distance on the same straight torus. The spectral measure includes
the earlier weight. The propagation multiplier may exceed one.
-/
noncomputable section
open MeasureTheory
namespace WallMoment

/-- The three heat weights relative to the first one are 1, x, x^k. -/
theorem heat (s h E : ℝ) (k : ℕ) :
    Real.exp (-(s+k*h)*E) = Real.exp (-s*E) * (Real.exp (-h*E))^k := by
  rw [← Real.exp_nat_mul, ← Real.exp_add]
  congr 1
  ring

theorem mode (q k : ℕ) (hk : 1 ≤ k) (x d L : ℝ)
    (hx : 0 ≤ x) (hd : 0 ≤ d) (hL : 0 < L) :
    x*d^q ≤ L + L/(L^k) * (x^k*d^(q*k)) := by
  have one : 0 ≤ x*d^q := by positivity
  by_cases h : x*d^q ≤ L
  · exact h.trans (le_add_of_nonneg_right (by positivity))
  have b : L ≤ x*d^q := le_of_not_ge h
  have a : 1 ≤ x*d^q/L := (one_le_div hL).mpr b
  have c : x*d^q/L ≤ (x*d^q/L)^k := by
    simpa only [pow_one] using pow_le_pow_right₀ a hk
  have m := mul_le_mul_of_nonneg_left c hL.le
  rw [div_pow, mul_pow, ← pow_mul] at m
  refine le_add_of_nonneg_of_le hL.le ?_
  calc
    _ = L*(x*d^q/L) := by field_simp
    _ ≤ _ := m
    _ = _ := by ring

/-- At radius k*r, Cauchy's factorial estimate pays for order 2*q*k. -/
theorem cauchy (q k : ℕ) (hk : 1 ≤ k) (r : ℝ) (hr : 0 < r) :
    ((2*q*k).factorial:ℝ) / ((k:ℝ)*r)^(2*q*k) ≤
      (((2:ℝ)*q/r)^(2*q))^k := by
  have kp : (0:ℝ) < k := by exact_mod_cast hk
  have fn : ((2*q*k).factorial:ℝ) ≤ ((↑(2*q*k):ℝ))^(2*q*k) := by
    exact_mod_cast Nat.factorial_le_pow (2*q*k)
  refine (div_le_div_of_nonneg_right fn (by positivity)).trans ?_
  rw [← div_pow, ← pow_mul]
  have d : ((↑(2*q*k):ℝ)) / ((k:ℝ)*r) = 2*q/r := by
    push_cast
    field_simp
  rw [d]

variable {Ω : Type*} [MeasurableSpace Ω]

/-- One large *spatial* moment and two ordinary heat integrability
conditions are used. Constants have no dependence on k. -/
theorem transport (μ : Measure Ω) [IsFiniteMeasure μ]
    (x d : Ω → ℝ) (q k : ℕ) (hk : 1 ≤ k)
    (hx : ∀ i, 0 ≤ x i) (hd : ∀ i, 0 ≤ d i)
    (L C : ℝ) (hL : 0 < L)
    (now : Integrable (fun i => x i * d i ^ q) μ)
    (late : Integrable (fun i => x i ^ k * d i ^ (q*k)) μ)
    (high : (∫ i, x i ^ k * d i ^ (q*k) ∂μ) ≤ C * L^k) :
    (∫ i, x i * d i ^ q ∂μ) ≤ L * (μ.real Set.univ + C) := by
  have a := integral_mono now ((integrable_const L).add (late.const_mul (L / L^k)))
    (fun i => mode q k hk (x i) (d i) L (hx i) (hd i) hL)
  simp only [Pi.add_apply, integral_add (integrable_const L) (late.const_mul (L / L^k)),
    integral_const_mul, integral_const, smul_eq_mul] at a
  refine a.trans ?_
  calc
    _ ≤ μ.real Set.univ * L + L/L^k * (C*L^k) := by gcongr
    _ = _ := by field_simp

theorem uniform (μ : Measure Ω) [IsFiniteMeasure μ]
    (x d : Ω → ℝ) (q k : ℕ) (hq : 0 < q) (hk : 1 ≤ k)
    (hx : ∀ i, 0 ≤ x i) (hd : ∀ i, 0 ≤ d i)
    (r C : ℝ) (hr : 0 < r) (hc : 0 ≤ C)
    (now : Integrable (fun i => x i * d i ^ q) μ)
    (late : Integrable (fun i => x i ^ k * d i ^ (q*k)) μ)
    (high : (∫ i, x i ^ k * d i ^ (q*k) ∂μ) ≤
      C * (((2*q*k).factorial:ℝ) / ((k:ℝ)*r)^(2*q*k))) :
    (∫ i, x i * d i ^ q ∂μ) ≤ (2*q/r)^(2*q) * (μ.real Set.univ + C) := by
  exact transport μ x d q k hk hx hd _ C (by positivity) now late
    (high.trans (mul_le_mul_of_nonneg_left (cauchy q k hk r hr) hc))

#print axioms heat
#print axioms mode
#print axioms cauchy
#print axioms transport
#print axioms uniform
end WallMoment
