import WilsonShearProfile

/-! The two active axes have the same scalar kernel. Tensoring
with the identity on two further axes gives a covariance dominated
by four times the identity for all spacetime coefficients. -/
noncomputable section
open Finset
namespace ObliqueWilson.Time.Shear.Comparison
variable {N t B : ℕ} [NeZero N] (p : 0 < t)

def lift {E : Type} (t : ℕ) (H : E → E → ℝ) (f g : ZMod N → E) :=
  ∑ x, ∑ y, K t x y * H (f x) (g y)

def line (t : ℕ) := lift (N:=N) t (fun x y : ℝ => x*y)

abbrev Plane (N : ℕ) := ZMod N → ZMod N → ℝ
abbrev Coeff (N : ℕ) := ZMod N × ZMod N → Plane N

def cov (t : ℕ) (f g : Coeff N) :=
  ∑ z, lift t (line t) (f z) (g z)

theorem line_symm (t : ℕ) (f g : ZMod N → ℝ) : line t f g = line t g f := by
  unfold line lift
  rw [sum_comm]
  apply sum_congr rfl
  intro x _
  apply sum_congr rfl
  intro y _
  dsimp only
  rw [symmetric,mul_comm (f y)]

include p
theorem lift_bound {E : Type} {H : E → E → ℝ}
    (h : ∀ x y, 2 * |H x y| ≤ H x x + H y y) (f : ZMod N → E) :
    0 ≤ lift t H f f ∧ lift t H f f ≤ 2 * ∑ x, H (f x) (f x) := by
  let a (x y : ZMod N) := tail t (y-x)
  let b x := H (f x) (f x)
  have pos x : 0 ≤ b x := by unfold b; linarith only [h (f x) (f x),abs_nonneg (H (f x) (f x))]
  have e : (∑ x, ∑ y, a x y * b x) ≤ ∑ x, b x := by
    apply sum_le_sum
    intro x _
    have r : ∑ y, a x y = ∑ z : ZMod N, tail t z := Equiv.sum_comp (Equiv.subRight x) (tail t)
    rw [← sum_mul,r]
    exact mul_le_of_le_one_left (pos x) (total p)
  have v : (∑ x, ∑ y, a x y * b y) ≤ ∑ x, b x := by
    rw [sum_comm]
    have s (x y) : a x y = a y x := by unfold a; rw [← even t (y-x),neg_sub]
    exact le_trans (le_of_eq (sum_congr rfl fun x _ =>
      sum_congr rfl fun y _ => congrArg (· * b x) (s y x))) e
  let D := ∑ x, ∑ y, a x y * H (f x) (f y)
  have k (x y : ZMod N) :
      2 * |a x y * H (f x) (f y)| ≤ a x y * b x + a x y * b y := by
    have q : 0 ≤ a x y := (limits p _).1
    rw [abs_mul,abs_of_nonneg q,mul_left_comm,← mul_add]
    exact mul_le_mul_of_nonneg_left (h _ _) q
  have r : |D| ≤ ∑ x, b x := by
    have w : 2 * |D| ≤ ∑ x, ∑ y, (a x y * b x + a x y * b y) := by
      apply le_trans (mul_le_mul_of_nonneg_left (abs_sum_le_sum_abs _ _) (by norm_num : (0:ℝ) ≤ 2))
      rw [mul_sum]
      apply sum_le_sum
      intro x _
      apply le_trans (mul_le_mul_of_nonneg_left (abs_sum_le_sum_abs _ _) (by norm_num : (0:ℝ) ≤ 2))
      rw [mul_sum]
      exact sum_le_sum fun y _ => k x y
    simp only [sum_add_distrib] at w
    linarith only [w,e,v]
  have u : lift t H f f = (∑ x, b x) - D := by
    simp [lift,K,sub_mul,ite_mul,sum_sub_distrib,b,D,a]
  rw [u]
  change 0 ≤ (∑ x, b x) - D ∧ (∑ x, b x) - D ≤ 2 * ∑ x, b x
  constructor <;> linarith only [abs_le.mp r]

theorem line_bound (f : ZMod N → ℝ) :
    0 ≤ line t f f ∧ line t f f ≤ 2 * ∑ x, f x ^ 2 := by
  simp_rw [sq]
  exact lift_bound p (H:=fun x y : ℝ => x*y) (by
    intro x y
    rw [abs_mul]
    nlinarith only [sq_nonneg (|x|-|y|),sq_abs x,sq_abs y]) f

theorem polar (f g : ZMod N → ℝ) :
    2 * |line t f g| ≤ line t f f + line t g g := by
  have a := (line_bound p (f-g)).1
  have b := (line_bound p (f+g)).1
  have e := line_symm t f g
  simp only [line,lift,Pi.sub_apply,Pi.add_apply,sub_mul,mul_sub,add_mul,mul_add,
    sum_add_distrib,sum_sub_distrib] at a b e ⊢
  rcases le_total 0 (line t f g) with k|k
  · unfold line lift at k
    rw [abs_of_nonneg k]
    linarith only [a,e]
  unfold line lift at k
  rw [abs_of_nonpos k]
  linarith only [b,e]

theorem operator (f : Coeff N) :
    0 ≤ cov t f f ∧ cov t f f ≤ 4 * ∑ z, ∑ x, ∑ y, f z x y ^ 2 := by
  have h (z) := lift_bound p (polar p) (f z)
  constructor
  · exact sum_nonneg fun z _ => (h z).1
  rw [mul_sum]
  apply sum_le_sum
  intro z _
  have r := sum_le_sum (s:=univ) (fun x _ => (line_bound p (f z x)).2)
  rw [← mul_sum] at r
  linarith only [(h z).2,r]

#print axioms lift_bound
#print axioms operator
end ObliqueWilson.Time.Shear.Comparison
