import WilsonShearExampleGram

/-! The comparison kernel can have a reflected pair of order
t⁻⁴ for the same two cube averages. This is a statement about the
bounds used after the link calculation, not a Wilson lower bound. -/
noncomputable section
open Finset
namespace ObliqueWilson.Time.Shear.Comparison
variable {N t B : ℕ} [NeZero N] (p : 0 < t)

def interval (N t : ℕ) : Finset (ZMod N) := (range t).image Nat.cast

omit [NeZero N] in
theorem length (fit : t ≤ N) : (interval N t).card = t := by
  apply (card_image_of_injOn _).trans (card_range _)
  intro x hx y hy e
  have a := congrArg ZMod.val e
  simpa only [ZMod.val_natCast,Nat.mod_eq_of_lt ((mem_range.mp hx).trans_le fit),
    Nat.mod_eq_of_lt ((mem_range.mp hy).trans_le fit)] using a

def block (t : ℕ) (x : ZMod N) : ℝ := if x ∈ interval N t then 1/(t:ℝ)^3 else 0

def box (t : ℕ) (a : ZMod N) : Coeff N := fun z x =>
  if z ∈ interval N t ×ˢ interval N t then (if x = a then block t else 0) else 0

theorem box_cov (t : ℕ) (a b : ZMod N) :
    cov t (box t a) (box t b) = ((interval N t).card:ℝ)^2 *
      (K t a b * line t (block (N:=N) t) (block t)) := by
  have left (f : ZMod N → ℝ) : line t 0 f = 0 := by simp [line,lift]
  have right (f : ZMod N → ℝ) : line t f 0 = 0 := by simp [line,lift]
  have h (z : ZMod N × ZMod N) :
      lift t (line t) (box t a z) (box t b z) =
        if z ∈ interval N t ×ˢ interval N t then
          K t a b * line t (block (N:=N) t) (block t) else 0 := by
    by_cases e : z ∈ interval N t ×ˢ interval N t
    · simp only [lift,box,e,↓reduceIte,apply_ite,right,mul_zero]
      simp
      rw [sum_eq_single_of_mem a (mem_univ _)]
      · simp
      intro x _ ne
      simp [ne,left]
    simp only [lift,box,if_neg e,left,mul_zero,sum_const_zero]
  rw [cov]
  simp_rw [h]
  let D := interval N t ×ˢ interval N t
  rw [← sum_filter,show univ.filter (· ∈ D) = D by ext; simp,sum_const,nsmul_eq_mul]
  rw [show D.card = _ from card_product _ _,Nat.cast_mul,sq]

include p
theorem normalized (fit : t ≤ N) (a : ZMod N) :
    (∑ z, ∑ x, ∑ y, box t a z x y) = 1 := by
  have h : (∑ y : ZMod N, block t y) = (t:ℝ) * (1/(t:ℝ)^3) := by
    simp [block,length fit]
  have r (z : ZMod N × ZMod N) :
      (∑ x, ∑ y, box t a z x y) = if z ∈ interval N t ×ˢ interval N t then
        (t:ℝ) * (1/(t:ℝ)^3) else 0 := by
    by_cases k : z ∈ interval N t ×ˢ interval N t
    · rw [sum_eq_single_of_mem a (mem_univ _)]
      · simpa only [box,if_pos k,↓reduceIte] using h
      intro x _ ne
      simp [box,k,ne]
    simp [box,k]
  simp_rw [r]
  let D := interval N t ×ˢ interval N t
  rw [← sum_filter,show univ.filter (· ∈ D) = D by ext; simp,sum_const,nsmul_eq_mul]
  rw [show D.card = _ from card_product _ _,length fit,Nat.cast_mul]
  field_simp

theorem spatial_lower (fit : t ≤ N) :
    1/(2*(t:ℝ)^5) ≤ line t (block (N:=N) t) (block t) := by
  let I := interval N t
  have n : (I.card:ℝ) = t := by rw [show I.card = t from length fit]
  have w (x : ZMod N) (e : x ∈ I) : 1/2 ≤ ∑ y ∈ I, K t x y := by
    have k := sum_le_sum (s:=I) (fun y _ => (limits p (y-x)).2)
    rw [sum_const,nsmul_eq_mul,n,show (t:ℝ) * (1/(2*(t:ℝ))) = 1/2 by field_simp] at k
    unfold K
    rw [sum_sub_distrib,show (∑ y ∈ I, if x = y then (1:ℝ) else 0) = 1 by simp [e]]
    linarith only [k]
  have r : (t:ℝ) * (1/2) ≤ ∑ x ∈ I, ∑ y ∈ I, K t x y := by
    have v := sum_le_sum w
    rwa [sum_const,nsmul_eq_mul,n] at v
  have k : line t (block (N:=N) t) (block t) =
      (∑ x ∈ I, ∑ y ∈ I, K t x y) * (1/(t:ℝ)^3 * (1/(t:ℝ)^3)) := by
    unfold line lift
    rw [sum_mul]
    symm
    have zero (x) (n : x ∉ I) : block t x = 0 := if_neg n
    have value (x) (h : x ∈ I) : block t x = 1/(t:ℝ)^3 := if_pos h
    refine Eq.trans ?_ (sum_subset (s₁:=I) (subset_univ _) (f:=fun x =>
      ∑ y, K t x y * (block t x * block t y)) (by intro x _ h; simp [zero x h]))
    apply sum_congr rfl
    intro x hx
    rw [sum_mul]
    refine Eq.trans ?_ (sum_subset (s₁:=I) (subset_univ _) (f:=fun y =>
      K t x y * (block t x * block t y)) (by intro y _ h; simp [zero y h]))
    exact sum_congr rfl fun y hy => by rw [value x hx,value y hy]
  rw [k]
  apply le_trans _ (mul_le_mul_of_nonneg_right r (by positivity))
  field_simp
  exact le_rfl

theorem sharp (fit : t < N) :
    1/16 ≤ (t:ℝ)^4 * -cov t (box t (0:ZMod N)) (box t t) := by
  have a : (t:ZMod N) ≠ 0 := by
    intro e
    have k := congrArg ZMod.val e
    rw [ZMod.val_zero,ZMod.val_natCast,Nat.mod_eq_of_lt fit] at k
    omega
  rw [box_cov,length fit.le,← mul_neg,← neg_mul,separated t a.symm,sub_zero]
  have k := mul_le_mul (visible p fit) (spatial_lower p fit.le) (by positivity) (limits p _).1
  apply le_trans _ (mul_le_mul_of_nonneg_left
    (mul_le_mul_of_nonneg_left k (sq_nonneg (t:ℝ))) (by positivity : 0 ≤ (t:ℝ)^4))
  field_simp
  norm_num

#print axioms normalized
#print axioms spatial_lower
#print axioms sharp
end ObliqueWilson.Time.Shear.Comparison
