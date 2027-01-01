import CircleProfile

/-! The positive and norm bounds in both active directions.
Each removed row has mass at most one. -/
noncomputable section
open MeasureTheory Real Finset StressCharge Filter Topology
namespace ObliqueWilson.Time.Shear.Probe.LocalTime
open Smear
namespace Circle
variable {N : ℕ} [NeZero N]

theorem symm (x y : ZMod N) : K x y = K y x := by
  rw [K,K,← even (y-x),neg_sub]
  by_cases h : x = y
  · subst y; rfl
  simp [h,Ne.symm h]

theorem rows (x : ZMod N) : ∑ y, wrap (y-x) ≤ 1 :=
  (Equiv.sum_comp (Equiv.subRight x) wrap).trans_le mass

theorem cols (y : ZMod N) : ∑ x, wrap (y-x) ≤ 1 := by
  refine le_trans (le_of_eq (sum_congr rfl fun x _ => ?_)) (rows y)
  rw [← even (y-x),neg_sub]

theorem absolute (x : ZMod N) : ∑ y, |K x y| ≤ 2 := by
  have a (y : ZMod N) (_ : y ∈ univ) :
      |K x y| ≤ (if x=y then 1 else 0) + wrap (y-x) := by
    apply (abs_sub _ _).trans
    rw [abs_of_nonneg (nn _)]
    split <;> simp
  apply (sum_le_sum a).trans
  rw [sum_add_distrib]
  simp only [sum_ite_eq,mem_univ,if_true]
  linarith only [rows x]

def form {E : Type} (H : E → E → ℝ) (f g : ZMod N → E) :=
  ∑ x, ∑ y, K x y * H (f x) (g y)

theorem form_bound {E : Type} {H : E → E → ℝ}
    (h : ∀ x y, 2 * |H x y| ≤ H x x + H y y) (f : ZMod N → E) :
    0 ≤ form H f f ∧ form H f f ≤ 2 * ∑ x, H (f x) (f x) := by
  let b (x) := H (f x) (f x)
  have p x : 0 ≤ b x := by unfold b; linarith only [h (f x) (f x),abs_nonneg (H (f x) (f x))]
  have a : (∑ x, ∑ y, wrap (y-x) * b x) ≤ ∑ x, b x := by
    simp_rw [← sum_mul]
    exact sum_le_sum fun x _ => mul_le_of_le_one_left (p x) (rows x)
  have c : (∑ x, ∑ y, wrap (y-x) * b y) ≤ ∑ y, b y := by
    rw [sum_comm]
    simp_rw [← sum_mul]
    exact sum_le_sum fun y _ => mul_le_of_le_one_left (p y) (cols y)
  have q (s : ℝ) (hs : |s| = 1) :
      2*s*(∑ x, ∑ y, wrap (y-x)*H (f x) (f y)) ≤ 2*∑ x, b x := by
    have t (x y) : 2*s*(wrap (y-x)*H (f x) (f y)) ≤ wrap (y-x)*b x + wrap (y-x)*b y := by
      have d := le_abs_self (s*H (f x) (f y))
      rw [abs_mul,hs,one_mul] at d
      have e := mul_le_mul_of_nonneg_left
        (show 2*(s*H (f x) (f y)) ≤ b x+b y by linarith only [d,h (f x) (f y)]) (nn (y-x))
      linarith only [e]
    simp only [mul_sum]
    have u := sum_le_sum (s:=univ) fun x _ => sum_le_sum (s:=univ) fun y _ => t x y
    simp only [sum_add_distrib] at u
    rw [← mul_sum]
    linarith only [a,c,u]
  have l := q 1 (by norm_num)
  have u := q (-1) (by norm_num)
  simp only [form,K,sub_mul,ite_mul,zero_mul,one_mul,sum_sub_distrib]
  simp only [sum_ite_eq,mem_univ,if_true]
  unfold b at *
  constructor <;> linarith only [l,u]

#print axioms absolute
#print axioms form_bound
end Circle
end ObliqueWilson.Time.Shear.Probe.LocalTime
