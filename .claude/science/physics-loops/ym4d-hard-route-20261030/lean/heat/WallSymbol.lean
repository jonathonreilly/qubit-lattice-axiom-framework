import Mathlib.Analysis.Complex.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Positivity
import Mathlib.Tactic.GCongr
import Mathlib.Tactic.Ring

/-!
A central difference along a lattice diagonal has a complex symbol Z in the
ordinary time transfer representation. It need not have a positive sign.
Its signed n-th power and an ordinary time moment control the positive
spatial moment of the same order. No dispersion relation is assumed.
-/
noncomputable section
namespace WallSymbol

/-- Use x = cosh(aE), y = sinh(aE), c = cos(ap), s = sin(ap).
The signs of both E and p are free. The mesh denominator is suppressed. -/
def Z (x y c s : ℝ) : ℂ := ⟨2 - 2*x*c, 2*y*s⟩

theorem symbols (x y c s : ℝ) (hyp : x^2-y^2 = 1) (wave : c^2+s^2 = 1) (hx : 1 ≤ x) :
    0 ≤ 2*(1-c) ∧ 0 ≤ 2*(x-1) ∧
    ‖Z x y c s‖ = 2*(1-c) + 2*(x-1) ∧
    ‖Z x y c s - (↑(2*(1-c)) : ℂ)‖^2 ≤
      (2*(x-1))^2 + 4*(2*(x-1))*(2*(1-c)) := by
  have hc : c ≤ 1 := by nlinarith [sq_nonneg s]
  have hs : 0 ≤ 2*(1-c) := by linarith
  have hg : 0 ≤ 2*(x-1) := by linarith
  have e : y^2*s^2 = (x^2-1)*(1-c^2) := by
    rw [show y^2 = x^2 - 1 by linarith, show s^2 = 1 - c^2 by linarith]
  refine ⟨hs, hg, ?_, ?_⟩
  · have sq : ‖Z x y c s‖^2 = (2*(1-c) + 2*(x-1))^2 := by
      rw [← Complex.normSq_eq_norm_sq, Complex.normSq_apply]
      simp only [Z]
      nlinarith only [e]
    nlinarith [norm_nonneg (Z x y c s)]
  · rw [← Complex.normSq_eq_norm_sq, Complex.normSq_apply]
    simp only [Z, Complex.sub_re, Complex.sub_im, Complex.ofReal_re, Complex.ofReal_im]
    nlinarith only [e, mul_nonneg (sub_nonneg.mpr hx) (sq_nonneg (1-c))]

theorem power_error (z : ℂ) (u δ : ℝ) (hu : 0 ≤ u)
    (size : ‖z‖ ≤ 2*u) (close : ‖z - ↑u‖ ≤ δ*u) (n : ℕ) :
    ‖z^n - (↑u : ℂ)^n‖ ≤ (2^n - 1)*δ*u^n := by
  induction n with
  | zero => simp
  | succ n ih =>
    rw [show z^(n+1) - (↑u : ℂ)^(n+1) =
      (z^n - ↑u^n)*z + (↑u : ℂ)^n*(z-↑u) by ring]
    refine (norm_add_le _ _).trans ?_
    rw [norm_mul, norm_mul, norm_pow (↑u : ℂ), Complex.norm_real, Real.norm_eq_abs, abs_of_nonneg hu]
    calc
      _ ≤ (2^n - 1)*δ*u^n * (2*u) + u^n * (δ*u) :=
        add_le_add (mul_le_mul ih size (norm_nonneg _) ((norm_nonneg _).trans ih))
          (mul_le_mul_of_nonneg_left close (by positivity))
      _ = _ := by ring

def scale (n : ℕ) : ℝ := 5*(2*2^n)^2
def cost (n : ℕ) : ℝ := 3*(scale n + 1)^n

/-- The diagonal term is signed, so this estimate survives integration
even if no uniform bound on its absolute variation is available. -/
theorem signed (z : ℂ) (u g : ℝ) (hu : 0 ≤ u) (hg : 0 ≤ g)
    (size : ‖z‖ = u+g) (diff : ‖z - ↑u‖^2 ≤ g^2 + 4*g*u) (n : ℕ) :
    u^n ≤ 2*(z^n).re + cost n*g^n := by
  have a : 1 ≤ (2:ℝ)^n := one_le_pow₀ (by norm_num)
  have sk : 1 ≤ scale n := by unfold scale; nlinarith
  by_cases h : scale n*g ≤ u
  · have gu : g ≤ u := (le_mul_of_one_le_left hg sk).trans h
    have cl : ‖z - ↑u‖ ≤ (1/(2*2^n))*u := by
      rw [one_div, le_inv_mul_iff₀ (by positivity)]
      have sq : ((2:ℝ)*2^n * ‖z - ↑u‖)^2 ≤ u^2 := by
        calc
          _ ≤ ((2:ℝ)*2^n)^2 * (5*g*u) := by
            rw [mul_pow]
            gcongr
            nlinarith
          _ = scale n*g*u := by unfold scale; ring
          _ ≤ _ := by nlinarith
      nlinarith
    have b := power_error z u (1/(2*2^n)) hu (by linarith) cl n
    have p : u^n - (z^n).re ≤ (2^n-1)*(1/(2*2^n))*u^n := by
      rw [norm_sub_rev] at b
      simpa only [Complex.sub_re, ← Complex.ofReal_pow, Complex.ofReal_re] using
        (Complex.re_le_norm _).trans b
    have c : (2^n-1)*(1/(2*2^n))*u^n ≤ (1/2)*u^n := by
      apply mul_le_mul_of_nonneg_right _ (by positivity)
      rw [← mul_div_assoc, div_le_iff₀ (by positivity)]
      linarith
    have q : 0 ≤ cost n*g^n := by unfold cost scale; positivity
    linarith
  · have a₁ : u+g ≤ (scale n+1)*g := by linarith
    have a₂ : ‖z^n‖ ≤ ((scale n+1)*g)^n := by rw [norm_pow, size]; gcongr
    have a₃ : u^n ≤ ((scale n+1)*g)^n :=
      pow_le_pow_left₀ hu (by linarith) n
    have b := (abs_le.mp ((Complex.abs_re_le_norm _).trans a₂)).1
    unfold cost
    rw [mul_pow] at b a₃
    linarith

theorem control (x y c s : ℝ) (hyp : x^2-y^2 = 1) (wave : c^2+s^2 = 1)
    (hx : 1 ≤ x) (n : ℕ) :
    (2*(1-c))^n ≤ 2*((Z x y c s)^n).re + cost n*(2*(x-1))^n := by
  obtain ⟨a,b,d,e⟩ := symbols x y c s hyp wave hx
  exact signed _ _ _ a b d e n

#print axioms symbols
#print axioms power_error
#print axioms signed
#print axioms control
end WallSymbol
