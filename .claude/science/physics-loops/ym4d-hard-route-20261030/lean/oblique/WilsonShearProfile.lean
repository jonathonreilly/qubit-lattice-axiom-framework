import WilsonShearCube

/-! A comparison kernel, separate from the Wilson law. Subtract
a periodic exponential from the diagonal. Its range parameter t
can be much smaller than the half period. -/
noncomputable section
open Finset
namespace ObliqueWilson.Time.Shear.Comparison
variable {N t B : ℕ} [NeZero N] (p : 0 < t)

def q (t : ℕ) : ℝ := 1 - 1/(2*(t:ℝ))

def tail (t : ℕ) (z : ZMod N) :=
  (q t ^ z.val + q t ^ (N-z.val)) / (4*(t:ℝ))

def K (t : ℕ) (x y : ZMod N) := (if x = y then 1 else 0) - tail t (y-x)

theorem even (t : ℕ) (z : ZMod N) : tail t (-z) = tail t z := by
  by_cases e : z = 0
  · rw [e,neg_zero]
  have v := z.val_lt
  have h : 0 < z.val := Nat.pos_of_ne_zero (by simpa using e)
  rw [tail,tail,Wall.val_neg h,show N-(N-z.val) = z.val by omega,add_comm]

theorem symmetric (t : ℕ) (x y : ZMod N) : K t x y = K t y x := by
  rw [K,K,← even t (y-x),neg_sub]
  split_ifs <;> first | rfl | grind

include p
theorem decay : 0 ≤ q t ∧ q t ≤ 1 := by
  have h : 1 ≤ (t:ℝ) := by exact_mod_cast p
  unfold q
  constructor
  · exact sub_nonneg.mpr ((div_le_iff₀ (by positivity : 0 < 2*(t:ℝ))).mpr (by linarith))
  exact sub_le_self _ (by positivity)

omit [NeZero N] in
theorem limits (z : ZMod N) : 0 ≤ tail t z ∧ tail t z ≤ 1/(2*(t:ℝ)) := by
  have a := (decay p).1
  have h (n : ℕ) : q t ^ n ≤ 1 := pow_le_one₀ a (decay p).2
  unfold tail
  constructor
  · positivity
  rw [div_le_div_iff₀ (by positivity) (by positivity)]
  linarith only [mul_le_mul_of_nonneg_right (h z.val) (Nat.cast_nonneg (α:=ℝ) t),
    mul_le_mul_of_nonneg_right (h (N-z.val)) (Nat.cast_nonneg (α:=ℝ) t)]

omit [NeZero N] in
theorem visible (fit : t < N) : 1/(8*(t:ℝ)) ≤ tail t (t:ZMod N) := by
  have k : 1/2 ≤ q t ^ t := by
    have a := (decay p).1
    unfold q at a ⊢
    rw [sub_eq_add_neg]
    refine le_trans ?_ (one_add_mul_le_pow (by linarith) t)
    have v : (t:ℝ) ≠ 0 := by positivity
    field_simp
    linarith
  have h := (decay p).1
  have v : 0 < (t:ℝ) := by positivity
  rw [tail,ZMod.val_natCast,Nat.mod_eq_of_lt fit,div_le_div_iff₀ (by positivity) (by positivity)]
  linarith only [mul_le_mul_of_nonneg_right k v.le,mul_nonneg (pow_nonneg h (N-t)) v.le]

theorem geometric (n : ℕ) : ∑ i ∈ range n, q t ^ i ≤ 2*(t:ℝ) := by
  have a := mul_geom_sum (q t) n
  rw [show q t - 1 = -(1/(2*(t:ℝ))) by unfold q; ring] at a
  have h : (1/(2*(t:ℝ))) * ∑ i ∈ range n, q t ^ i ≤ 1 := by
    linarith only [a,pow_nonneg (decay p).1 n]
  rw [one_div,inv_mul_le_iff₀ (by positivity : 0 < 2*(t:ℝ)),mul_one] at h
  exact h

theorem total : ∑ z : ZMod N, tail t z ≤ 1 := by
  have c (f : ZMod N → ℕ) (i : Function.Injective f) (k : ∀ z, f z ≤ N) :
      ∑ z, q t ^ f z ≤ 2*(t:ℝ) := by
    rw [← sum_image (f:=fun z => q t ^ z) i.injOn]
    apply le_trans _ (geometric p (N+1))
    refine sum_le_sum_of_subset_of_nonneg ?_ (fun n _ _ => pow_nonneg (decay p).1 _)
    intro z hz
    obtain ⟨y,_,rfl⟩ := mem_image.mp hz
    exact mem_range.mpr (Nat.lt_succ_of_le (k y))
  have a := c ZMod.val (ZMod.val_injective N) (fun z => z.val_lt.le)
  have b := c (fun z => N-z.val) (by
    intro x y h
    apply ZMod.val_injective N
    have := x.val_lt
    have := y.val_lt
    dsimp only at h
    omega) (fun _ => Nat.sub_le _ _)
  simp only [tail,← sum_div,sum_add_distrib]
  rw [div_le_iff₀ (by positivity : 0 < 4*(t:ℝ))]
  linarith only [a,b]

#print axioms visible
#print axioms total
end ObliqueWilson.Time.Shear.Comparison
