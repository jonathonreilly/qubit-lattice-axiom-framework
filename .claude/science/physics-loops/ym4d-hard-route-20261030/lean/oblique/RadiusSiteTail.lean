import RadiusSiteBound

/-! A joint exponential bound for every set of origins. The threshold applies to the sum of the local action, without any separation condition. -/
noncomputable section
open MeasureTheory YangMills.Wilson Finset
namespace ObliqueWilson.Time.Staple.Radius
open Fold Wave Information Response Shear
open Strip _root_.ObliqueWilson.Time.Staple.Binary
attribute [local instance] Response.countable Response.prob
variable {N : ℕ} [NeZero N] (β : ℝ) {f : Obs G N}

namespace Board
open Columns
variable {B : ℕ}

variable (s : Finset (Site N))

def portion (U : Field G N) := ∑ x ∈ s, localAction x U

omit [NeZero N] in
theorem portion_cont : Continuous (portion s) :=
  continuous_finsetSum _ (fun _ _ => continuous_finsetSum _ (fun _ _ => face_cont G ct _))

theorem site_bill (c : ℝ) (U : Field G N) :
    bill (fun x => decide (x ∈ s)) c U = c * portion s U - 3500 * s.card := by
  simp only [bill,decide_eq_true_eq,← sum_filter,filter_univ_mem,sum_sub_distrib,sum_const,
    nsmul_eq_mul,mul_comm (3500:ℝ),← mul_sum,portion]

variable (per : N = 2*B) (bp : 0 ≤ β) (side : β/2 ≤ 2^N)
include per bp side

theorem set_exp :
    (∫ U, Real.exp (β/32 * portion s U) ∂law G N β) ≤ Real.exp (3500 * s.card) := by
  have a := selected β per bp side (fun x => decide (x ∈ s))
  unfold score at a
  simp_rw [site_bill,Real.exp_sub] at a
  rw [integral_div,div_le_one (Real.exp_pos _)] at a
  exact a

theorem joint_tail (r : ℝ) :
    (law G N β).real {U | 32 * (3500+r) * s.card ≤ β * portion s U} ≤
      Real.exp (-r * s.card) := by
  let z := (3500+r) * s.card
  have c : Continuous (fun U => Real.exp (β/32 * portion s U)) :=
    Real.continuous_exp.comp (continuous_const.mul (portion_cont s))
  have i := c.integrable_of_hasCompactSupport (μ:=law G N β) (HasCompactSupport.of_compactSpace _)
  have a := (mul_meas_ge_le_integral_of_nonneg
    (ae_of_all _ (fun _ => (Real.exp_pos _).le)) i (Real.exp z)).trans
    (set_exp β s per bp side)
  have w (U) : z ≤ β/32 * portion s U ↔ 32*(3500+r)*s.card ≤ β * portion s U := by
    unfold z
    constructor <;> intro e <;> linarith only [e]
  simp only [Real.exp_le_exp,w] at a
  rw [show -r*(s.card:ℝ) = 3500*s.card - z by unfold z; ring,
    Real.exp_sub,le_div_iff₀ (Real.exp_pos _),mul_comm]
  exact a

theorem all_large (r : ℝ) :
    (law G N β).real {U | ∀ x ∈ s, 32 * (3500+r) ≤ β * localAction x U} ≤
      Real.exp (-r * s.card) := by
  refine le_trans (measureReal_mono ?_) (joint_tail β s per bp side r)
  intro U h
  have a := sum_le_sum (s:=s) (fun x hx => h x hx)
  rw [sum_const,nsmul_eq_mul,mul_comm (s.card:ℝ),← mul_sum] at a
  exact a

#print axioms portion_cont
#print axioms site_bill
#print axioms set_exp
#print axioms joint_tail
#print axioms all_large
end Board
end ObliqueWilson.Time.Staple.Radius
