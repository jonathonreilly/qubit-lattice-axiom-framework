import Std

namespace Horizon

-- Allow k required successes, with at most l failures.
-- When a = 1/rho and b = 1+1/rho this is the coefficient norm
-- majorant obtained by splitting the trial polynomial at trial one.
def box (a b : Rat) : Nat → Nat → Rat
  | 0, _ => 1
  | k+1, 0 => a * box a b k 0
  | k+1, l+1 => a * box a b k (l+1) + b * box a b (k+1) l

theorem scaled (v t : Rat) (hv : v ≤ 1) (ht : 0 ≤ t) : v*t ≤ t := by
  have hh := Rat.mul_nonneg (show 0 ≤ 1-v by grind) ht
  grind
#print axioms scaled

theorem powers (z : Rat) (hz : 0 ≤ z) (hz' : z ≤ 1) (l : Nat) :
    z^l ≤ 1 := by
  induction l with
  | zero => simp
  | succ l ih =>
    rw [Rat.pow_succ]
    exact Rat.le_trans (scaled _ _ ih hz) hz'
#print axioms powers

theorem cost (a b w z : Rat) (ha : 0 ≤ a) (hb : 0 ≤ b)
    (hw : 0 ≤ w) (hz : 0 ≤ z) (hz' : z ≤ 1)
    (room : a*w + b*z ≤ 1) (k l : Nat) :
    box a b k l * w^k * z^l ≤ 1 := by
  have hw' := Rat.mul_nonneg ha hw
  have hz'' := Rat.mul_nonneg hb hz
  induction k generalizing l with
  | zero =>
    simp only [box, Rat.pow_zero, Rat.mul_one, Rat.one_mul]
    exact powers z hz hz' l
  | succ k ih =>
    induction l with
    | zero =>
      have u := scaled _ _ (ih 0) hw'
      simp only [box, Rat.pow_succ, Rat.pow_zero, Rat.mul_one] at u ⊢
      grind
    | succ l il =>
      have u := scaled _ _ (ih (l+1)) hw'
      have v := scaled _ _ il hz''
      rw [box, Rat.pow_succ, Rat.pow_succ]
      rw [Rat.pow_succ] at u v
      grind
#print axioms cost

end Horizon
