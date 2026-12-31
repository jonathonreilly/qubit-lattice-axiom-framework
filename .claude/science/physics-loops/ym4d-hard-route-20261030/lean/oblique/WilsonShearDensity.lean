import WilsonShearBarrier
import WilsonShearResolvent

/-! Geometric spatial smearing for the comparison model.
Use a second derivation of the square mass by telescoping. -/
noncomputable section
open Finset
namespace ObliqueWilson.Time.Shear.Comparison
open Smear (w)
variable {N t d : ℕ} [NeZero N]

def sigma (N t : ℕ) [NeZero N] := ∑ z : ZMod N, w t z ^ 2

theorem sigma_floor (p : 0 < t) : 1 ≤ (2*(t:ℝ)+1)*sigma N t := by
  have step (z : ZMod N) : (if z = 0 then (1:ℝ) else 0) ≤
      ((t:ℝ)+1)^2 * w t z ^ 2 - (t:ℝ)^2 * w t (z-1) ^ 2 := by
    have e := Smear.difference t z
    split_ifs at e ⊢
    · have a := mul_nonneg (Nat.cast_nonneg (α:=ℝ) t) (Smear.w_pos p (z-1)).le
      rw [← mul_pow,← mul_pow,show ((t:ℝ)+1)*w t z = 1+t*w t (z-1) by linarith only [e]]
      nlinarith only [a]
    rw [← mul_pow,← mul_pow,sub_eq_zero.mp e,sub_self]
  have h := sum_le_sum (s:=univ) (fun z _ => step z)
  have eq : (∑ z : ZMod N, w t (z-1) ^ 2) = sigma N t :=
    Equiv.sum_comp (Equiv.subRight (1:ZMod N)) (fun z => w t z ^ 2)
  rw [sum_sub_distrib,← mul_sum,← mul_sum,eq] at h
  simp only [sum_ite_eq',mem_univ,↓reduceIte] at h
  unfold sigma at *
  linarith only [h]

theorem filtered_line (hd : 0 < d) (ht : 0 < t) :
    sigma N t - 1/(2*(d:ℝ)) ≤ line d (w (N:=N) t) (w t) ∧
      line d (w (N:=N) t) (w t) ≤ sigma N t := by
  let a (x y : ZMod N) := tail d (y-x)*(w t x*w t y)
  have eq : line d (w (N:=N) t) (w t) = sigma N t - ∑ x, ∑ y, a x y := by
    simp [line,lift,K,sub_mul,sum_sub_distrib,a,sigma,sq]
  have lo : 0 ≤ ∑ x, ∑ y, a x y := sum_nonneg fun x _ => sum_nonneg fun y _ =>
    mul_nonneg (limits hd _).1 (mul_nonneg (Smear.w_pos ht _).le (Smear.w_pos ht _).le)
  have hi : ∑ x, ∑ y, a x y ≤ 1/(2*(d:ℝ)) := by
    have k := sum_le_sum (s:=univ) fun x _ => sum_le_sum (s:=univ) fun y _ =>
      (show a x y ≤ 1/(2*(d:ℝ))*(w t x*w t y) from mul_le_mul_of_nonneg_right
        (limits hd _).2 (mul_nonneg (Smear.w_pos ht _).le (Smear.w_pos ht _).le))
    simpa only [← mul_sum,Smear.mass,mul_one] using k
  rw [eq]
  exact ⟨by linarith only [hi],sub_le_self _ lo⟩

#print axioms sigma_floor
#print axioms filtered_line
end ObliqueWilson.Time.Shear.Comparison
