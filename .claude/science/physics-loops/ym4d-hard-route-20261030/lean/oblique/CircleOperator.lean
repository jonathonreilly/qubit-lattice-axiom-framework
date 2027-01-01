import WilsonShearTensor
import CircleForm

/-! Two identical active directions, with independent copies
in the remaining directions. -/
noncomputable section
open MeasureTheory Real Finset StressCharge Filter Topology
namespace ObliqueWilson.Time.Shear.Probe.LocalTime
open Smear
namespace Circle
variable {N : ℕ} [NeZero N]

def line (f g : ZMod N → ℝ) := form (fun x y : ℝ => x*y) f g
def cov (f g : Comparison.Coeff N) := ∑ z, form line (f z) (g z)

theorem bound (f : ZMod N → ℝ) : 0 ≤ line f f ∧ line f f ≤ 2 * ∑ x, f x ^ 2 := by
  simp_rw [sq]
  exact form_bound (H:=fun x y : ℝ => x*y) (by
    intro x y
    rw [abs_mul]
    nlinarith only [sq_nonneg (|x|-|y|),sq_abs x,sq_abs y]) f

theorem exchange (f g : ZMod N → ℝ) : line f g = line g f := by
  unfold line form
  rw [sum_comm]
  exact sum_congr rfl fun x _ => sum_congr rfl fun y _ => by dsimp only; rw [symm,mul_comm (f y)]

theorem polar (f g : ZMod N → ℝ) : 2 * |line f g| ≤ line f f + line g g := by
  have a := (bound (f-g)).1
  have b := (bound (f+g)).1
  have e := exchange f g
  rw [← abs_of_nonneg (show (0:ℝ) ≤ 2 by norm_num),← abs_mul,abs_le]
  simp only [line,form,Pi.sub_apply,Pi.add_apply,sub_mul,mul_sub,add_mul,mul_add,
    sum_add_distrib,sum_sub_distrib] at a b e ⊢
  constructor <;> linarith only [a,b,e]

theorem operator (f : Comparison.Coeff N) :
    0 ≤ cov f f ∧ cov f f ≤ 4 * ∑ z, ∑ x, ∑ y, f z x y ^ 2 := by
  have h (z) := form_bound polar (f z)
  refine ⟨sum_nonneg fun z _ => (h z).1,?_⟩
  rw [mul_sum]
  apply sum_le_sum
  intro z _
  have e := sum_le_sum (s:=univ) (fun x _ => (bound (f z x)).2)
  rw [← mul_sum] at e
  linarith only [(h z).2,e]

theorem squares (s : Finset ℕ) (f : ℕ → ZMod N → ℝ) (c : ℕ → ℝ) :
    0 ≤ ∑ x ∈ s, ∑ y ∈ s, c x * c y * line (f x) (f y) := by
  have l (g : ZMod N → ℝ) :
      line (∑ x ∈ s, c x • f x) g = ∑ x ∈ s, c x * line (f x) g := by
    induction s using Finset.induction_on with
    | empty => simp [line,form]
    | @insert x s h ih =>
      rw [sum_insert h,sum_insert h,← ih]
      simp only [line,form,Pi.add_apply,Pi.smul_apply,smul_eq_mul,add_mul,mul_add,sum_add_distrib]
      simp only [mul_sum,mul_assoc,mul_left_comm (c x)]
  have h := (bound (∑ x ∈ s, c x • f x)).1
  rw [l] at h
  refine h.trans_eq (sum_congr rfl (fun x _ => ?_))
  rw [exchange,l,mul_sum]
  exact sum_congr rfl fun y _ => by rw [exchange,mul_assoc]

#print axioms polar
#print axioms operator
#print axioms squares
end Circle
end ObliqueWilson.Time.Shear.Probe.LocalTime
