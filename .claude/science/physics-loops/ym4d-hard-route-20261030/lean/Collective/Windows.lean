import Mathlib

/-! Bounds for connected panels and many independent hidden interiors.
Independence of the exterior defects is not used. -/
open Finset Real
namespace Collective
noncomputable section

/-- Products at fixed exterior. m counts components, not sites. -/
theorem panels {I : Type*} (s : Finset I) (A B : I → ℝ) {r : ℝ}
    (hr : 0 ≤ r) (ha : ∀ i ∈ s, 0 ≤ A i) (hb : ∀ i ∈ s, 0 ≤ B i)
    (h : ∀ i ∈ s, A i ≤ (1+r)*B i) (small : s.card * r ≤ 1/2) :
    (∏ i ∈ s, A i) ≤ (1+2*s.card*r)*(∏ i ∈ s, B i) := by
  have t : (1+r)^s.card ≤ exp (s.card*r) := by
    rw [Real.exp_nat_mul]
    exact pow_le_pow_left₀ (by positivity) (by linarith [Real.add_one_le_exp r]) _
  have z := Real.add_one_le_exp (-(s.card*r))
  rw [Real.exp_neg] at z
  have m := mul_le_mul_of_nonneg_right z (Real.exp_pos (s.card*r)).le
  rw [inv_mul_cancel₀ (Real.exp_pos _).ne'] at m
  have l : exp (s.card*r) ≤ 1+2*s.card*r := by
    apply le_of_mul_le_mul_left _ (show 0 < 1-s.card*r by linarith)
    nlinarith [mul_nonneg (show 0 ≤ (s.card:ℝ)*r by positivity)
      (show 0 ≤ 1-2*(s.card:ℝ)*r by linarith)]
  refine (prod_le_prod ha h).trans ?_
  rw [prod_mul_distrib, prod_const]
  exact mul_le_mul_of_nonneg_right (t.trans l) (prod_nonneg hb)

/-- If there are 2k windows and k bad ones, specify a witness face
in each of k windows. The 4^k counts candidate subsets. -/
theorem witnesses {v w r : ℝ} (k : ℕ) (hv : 0 ≤ v) (hw : 0 ≤ w)
    (price : 4*v*w ≤ r) :
    2^(2*k) * v^k * w^k ≤ r^k := by
  rw [pow_mul, ← mul_pow, ← mul_pow]
  exact pow_le_pow_left₀ (by positivity) (by norm_num; exact price) _

/-- Arbitrary gaps between favourable windows are allowed. The
cost trace e is read after each favourable window. -/
theorem amplify (e : ℕ → ℝ) {r : ℝ} (hr : 0 ≤ r)
    (first : e 1 ≤ r) (next : ∀ j : ℕ, 1 ≤ j → e (j+1) ≤ e j*r/2) :
    ∀ j : ℕ, 1 ≤ j → e j ≤ r^j := by
  intro j hj
  induction j, hj using Nat.le_induction with
  | base => simpa using first
  | succ j hj ih =>
    have d := mul_le_mul_of_nonneg_right ih hr
    rw [pow_succ]
    linarith [next j hj, show 0 ≤ r^j*r by positivity]

/-- Uniform bound for one active panel after restoring the two cuts. -/
theorem restoredPrice {p e r : ℝ} (hp : 0 ≤ p)
    (hr : 0 ≤ r) (small : r ≤ 1) (pc : p ≤ r/8) (ec : e ≤ r/4) :
    (1+e)/(1-p)^2 - 1 ≤ r := by
  have h : 0 < 1-p := by linarith
  rw [sub_le_iff_le_add, div_le_iff₀ (by positivity)]
  nlinarith [mul_nonneg (show 0 ≤ 1-r by linarith) hp,
    mul_nonneg hr (sq_nonneg p)]

#print axioms panels
#print axioms witnesses
#print axioms amplify
#print axioms restoredPrice
end
end Collective

namespace Collective
noncomputable section

/-- T is the total number of steps. The unused remainder is less
than two windows including the reserved spacers. -/
theorem windowRate {T F b l : ℝ} (k : ℕ)
    (hb : 0 < b) (hF : 0 < F) (hk : 1 ≤ k)
    (size : l+1 ≤ 2*b^2*F) (rest : T < 2*(k+1:ℝ)*(l+1)) :
    Real.exp (-F/100)^k ≤ Real.exp (-T/(800*b^2)) := by
  rw [← Real.exp_nat_mul, Real.exp_le_exp, le_div_iff₀ (by positivity)]
  have h : 1 ≤ (k:ℝ) := by exact_mod_cast hk
  have x := mul_le_mul_of_nonneg_left size (show 0 ≤ 2*((k:ℝ)+1) by positivity)
  have y := mul_le_mul_of_nonneg_right h (show 0 ≤ b^2*F by positivity)
  linarith

/-- Price of radial propagation from one interior cut to the other. -/
theorem propagationRate {b F : ℝ} (m : ℕ)
    (hb : 2 ≤ b) (size : b^2*F ≤ m) :
    (1-1/(12*b^2))^m ≤ Real.exp (-F/12) := by
  calc
    _ ≤ Real.exp (-(1/(12*b^2))) ^ m := by
      have h : 1/(12*b^2) ≤ 1 :=
        (div_le_one (by positivity)).mpr (by nlinarith)
      apply pow_le_pow_left₀ (by linarith)
      linarith [Real.add_one_le_exp (-(1/(12*b^2)))]
    _ ≤ _ := by
      rw [← Real.exp_nat_mul, Real.exp_le_exp]
      field_simp
      linarith

/-- Both terms in the response have a common exponential scale F.
H collects the angular integration and weight factors. -/
theorem middlePrice {F H a b : ℝ} (hF : 0 ≤ F) (hH : 0 ≤ H)
    (cost : 16*H ≤ Real.exp (F/100)) (ha : a ≤ Real.exp (-F/12))
    (hb : b ≤ Real.exp (-F/12)) :
    Real.exp (H*(a+b)) - 1 ≤ Real.exp (-F/100)/4 := by
  let r := Real.exp (-F/100)
  have hr : 0 < r := Real.exp_pos _
  have hr1 : r ≤ 1 := Real.exp_le_one_iff.mpr (by linarith)
  have small : H*(a+b) ≤ r/8 := by
    have e := mul_le_mul_of_nonneg_left (add_le_add ha hb) hH
    have p := mul_le_mul_of_nonneg_right cost (Real.exp_pos (-F/12)).le
    rw [← Real.exp_add] at p
    have v : Real.exp (F/100 + -F/12) ≤ r :=
      Real.exp_le_exp.mpr (by linarith)
    linarith
  have z := Real.add_one_le_exp (-(r/8))
  rw [Real.exp_neg] at z
  have p := mul_le_mul_of_nonneg_right z (Real.exp_pos (r/8)).le
  rw [inv_mul_cancel₀ (Real.exp_pos _).ne'] at p
  have t : Real.exp (r/8) ≤ 1+r/4 := by
    apply le_of_mul_le_mul_left _ (show 0 < 1-r/8 by linarith)
    nlinarith
  change _ ≤ r/4
  linarith [Real.exp_le_exp.mpr small]

#print axioms windowRate
#print axioms propagationRate
#print axioms middlePrice
end
end Collective
