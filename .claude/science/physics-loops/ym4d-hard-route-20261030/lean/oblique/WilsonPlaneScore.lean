import WilsonPlanePin

/-! A single estimate applies to every test function on the near state.
No bound on the amplitude of that test is used. -/
noncomputable section
open Matrix
namespace ObliqueWilson.Time.Rare
open Finset

def numerator (k n a b : ℕ) (g : State → ℝ) :=
  ∑ x, (joint k n a x - joint k n b x) * g x

def denominator (k n : ℕ) (g : State → ℝ) := ∑ x, pin k n x * g x ^ 2

def score (k n a b : ℕ) (g : State → ℝ) :=
  (numerator k n a b g / Z k n)^2 / (denominator k n g / Z k n)

variable {k n a b : ℕ} (h : 0 < k) (l : 0 < a) (u : a < n) (p : 0 < b) (q : b < n)
include h l u p q

theorem square_pin (x : State) :
    (joint k n a x - joint k n b x)^2 ≤ 64 * r k^6 * pin k n x := by
  have d := (abs_sub _ _).trans (add_le_add (small_joint h l u x) (small_joint h p q x))
  have t := pow_le_pow_left₀ (abs_nonneg _) d 2
  rw [sq_abs] at t
  linarith only [t,mul_le_mul_of_nonneg_left (pin_floor h (by omega : 0 < n) x)
    (show 0 ≤ r k^6 by positivity)]

theorem bounded (g : State → ℝ) :
    numerator k n a b g ^ 2 ≤ 256 * r k^6 * denominator k n g := by
  let y := fun x => (joint k n a x - joint k n b x) * g x
  have m := sum_mul_sq_le_sq_mul_sq (univ : Finset State) (fun _ => (1:ℝ)) y
  simp only [one_mul,one_pow,sum_const,card_univ,Fintype.card_prod,Fintype.card_bool,
    nsmul_eq_mul,Nat.cast_mul,Nat.cast_ofNat,mul_one] at m
  apply m.trans
  have v : ∑ x, y x ^ 2 ≤ 64 * r k^6 * denominator k n g := by
    rw [denominator,Finset.mul_sum]
    apply sum_le_sum
    intro x _
    rw [show y x = _ from rfl,mul_pow,← mul_assoc]
    exact mul_le_mul_of_nonneg_right (square_pin h l u p q x) (sq_nonneg _)
  linarith only [v]

theorem uniform (g : State → ℝ) :
    0 ≤ score k n a b g ∧ score k n a b g ≤ 256 * r k^6 := by
  have e : 0 < n := by omega
  have z := (partition h e).1
  have zp : 0 < Z k n := zero_lt_one.trans_le z
  have d : 0 ≤ denominator k n g :=
    sum_nonneg fun x _ => mul_nonneg (positive h e x x).le (sq_nonneg _)
  unfold score
  constructor
  · positivity
  rcases d.eq_or_lt with m|m
  · rw [← m,zero_div,div_zero]
    positivity
  rw [div_le_iff₀ (by positivity),div_pow]
  field_simp
  have t := mul_le_mul_of_nonneg_left z (show 0 ≤ 256 * r k ^ 6 * denominator k n g by positivity)
  linarith only [t,bounded h l u p q g]

#print axioms square_pin
#print axioms bounded
#print axioms uniform
end ObliqueWilson.Time.Rare
