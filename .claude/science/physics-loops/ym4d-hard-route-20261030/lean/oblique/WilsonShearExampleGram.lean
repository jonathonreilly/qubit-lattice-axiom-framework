import WilsonShearTensor

/-! In each active direction the off-plane covariance has the
odd sign. The reflected matrix at arbitrary interior heights is a
sum of two positive forms, with a feature for each wall. -/
noncomputable section
open Finset
namespace ObliqueWilson.Time.Shear.Comparison
variable {N t B : ℕ} [NeZero N] (p : 0 < t)

omit [NeZero N] in
theorem separated (t : ℕ) {x y : ZMod N} (ne : x ≠ y) :
    -K t x y = tail t (y-x) := by simp [K,ne]

omit [NeZero N] in
theorem reflected (t : ℕ) (per : N = 2*B) {x y : ℕ}
    (a : x ∈ Ioo 0 B) (b : y ∈ Ioo 0 B) :
    -K t (-(x:ZMod N)) y =
      (q t ^ x * q t ^ y + q t ^ (B-x) * q t ^ (B-y)) / (4*(t:ℝ)) := by
  have hx := mem_Ioo.mp a
  have hy := mem_Ioo.mp b
  have r : (y:ZMod N) - (-x:ZMod N) = ↑(x+y:ℕ) := by push_cast; ring
  have v : ((y:ZMod N) - (-x:ZMod N)).val = x+y := by
    rw [r,ZMod.val_natCast,Nat.mod_eq_of_lt (by omega)]
  have n : -(x:ZMod N) ≠ (y:ZMod N) := by
    intro e
    rw [e,sub_self,ZMod.val_zero] at v
    omega
  rw [separated t n,tail,v,show N-(x+y) = B-x+(B-y) by omega,pow_add,pow_add]

theorem lin (t : ℕ) (s : Finset ℕ) (f : ℕ → ZMod N → ℝ) (c : ℕ → ℝ)
    (g : ZMod N → ℝ) :
    line t (∑ x ∈ s, c x • f x) g = ∑ x ∈ s, c x * line t (f x) g := by
  induction s using Finset.induction_on with
  | empty => simp [line,lift]
  | @insert x s h ih =>
    rw [sum_insert h,sum_insert h,← ih]
    simp only [line,lift,Pi.add_apply,Pi.smul_apply,smul_eq_mul,add_mul,mul_add,sum_add_distrib]
    simp only [mul_sum,mul_assoc,mul_left_comm (c x)]

include p
theorem rank (s : Finset ℕ) (f : ℕ → ZMod N → ℝ) (c : ℕ → ℝ) :
    0 ≤ ∑ x ∈ s, ∑ y ∈ s, c x * c y * line t (f x) (f y) := by
  have h := (line_bound p (∑ x ∈ s, c x • f x)).1
  rw [lin] at h
  refine h.trans_eq ?_
  apply sum_congr rfl
  intro x _
  rw [line_symm,lin,mul_sum]
  apply sum_congr rfl
  intro y _
  rw [line_symm,mul_assoc]

theorem gram (per : N = 2*B) (f : ℕ → ZMod N → ℝ) :
    0 ≤ ∑ x ∈ Ioo 0 B, ∑ y ∈ Ioo 0 B,
      -K t (-(x:ZMod N)) (y:ZMod N) * line t (f x) (f y) := by
  let u x := q t ^ x
  let v x := q t ^ (B-x)
  let s := Ioo 0 B
  let A (c : ℕ → ℝ) := ∑ x ∈ s, ∑ y ∈ s, c x * c y * line t (f x) (f y)
  have r : 0 ≤ (A u + A v) / (4*(t:ℝ)) :=
    div_nonneg (add_nonneg (rank p s f u) (rank p s f v)) (by positivity)
  refine r.trans_eq ?_
  simp only [A,s,← sum_add_distrib,sum_div]
  apply sum_congr rfl
  intro x hx
  apply sum_congr rfl
  intro y hy
  rw [reflected t per hx hy,div_mul_eq_mul_div,add_mul]

theorem absolute (f : ZMod N → ℝ) (x : ZMod N) :
    ∑ y, |K t x y * line t f f| ≤ 2 * line t f f := by
  have e : ∑ y, tail t (y-x) ≤ 1 := (Equiv.sum_comp (Equiv.subRight x) (tail t)).trans_le (total p)
  have h (y : ZMod N) (_ : y ∈ univ) : |K t x y * line t f f| ≤
      ((if x = y then (1:ℝ) else 0) + tail t (y-x)) * line t f f := by
    rw [abs_mul,abs_of_nonneg (line_bound p f).1]
    apply mul_le_mul_of_nonneg_right _ (line_bound p f).1
    apply (abs_sub _ _).trans
    rw [abs_of_nonneg (limits p _).1]
    split <;> simp
  apply (sum_le_sum h).trans
  rw [← sum_mul,sum_add_distrib]
  apply mul_le_mul_of_nonneg_right _ (line_bound p f).1
  simp
  linarith only [e]

#print axioms gram
#print axioms absolute
end ObliqueWilson.Time.Shear.Comparison
