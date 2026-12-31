import WilsonShearDifference

/-! Integration by parts for functions with a centered difference
linear in the sine. Use arbitrarily small finite rotations and a
uniform exponential remainder. No limit passes under the integral. -/
noncomputable section
open MeasureTheory YangMills.Wilson Finset
namespace ObliqueWilson.Time.Shear
open Fold Wave Response Columns
attribute [local instance] Response.countable Response.prob
variable {N : ℕ} [NeZero N] (β : ℝ)

namespace Ward
open Information Information.Junction Overlap.Two
local notation "R" => Time.reflect (G:=G) (N:=N) 0
variable {B : ℕ} (per : N = 2*B) (d : Step) (j : Fin 3) (i : Fin 4)

variable (f g : Obs G N)

def linear_response : Prop :=
  ∀ d (U : Field G N), f (act d j i true U) - f (act d j i false U) = 2*d.y * g U

def remainder (U : Field G N) :=
  (Junction.relative ct β (Tangent.moveLeg d j i true) 0 U -
   Junction.relative ct β (Tangent.moveLeg d j i false) 0 U -
   2*d.y*score β j i U) * f U

theorem remainder_int (h : linear_response j i f g) :
    (∫ U, remainder β d j i f U ∂law G N β) =
      -(2*d.y) * ∫ U, score β j i U * f U + g U ∂law G N β := by
  let μ := law G N β
  let r (s) := Junction.relative ct β (Tangent.moveLeg d j i s) 0 (N:=N)
  have a (s) : Integrable (fun U => r s U * f U) μ := mul_int μ (r s) f
  have b (s) : Integrable (fun U => f (act d j i s U)) μ :=
    (f.continuous.comp (change_cont _ _)).integrable_of_hasCompactSupport
      (HasCompactSupport.of_compactSpace _)
  have c : Integrable (fun U => score β j i U * f U) μ :=
    ((score_cont β j i).mul f.continuous).integrable_of_hasCompactSupport
      (HasCompactSupport.of_compactSpace _)
  have k : Integrable g μ :=
    g.continuous.integrable_of_hasCompactSupport (HasCompactSupport.of_compactSpace _)
  have e (U : Field G N) : remainder β d j i f U =
      (r true U * f U - r false U * f U) - 2*d.y * (score β j i U * f U) := by
    simp only [remainder,r,sub_mul,mul_assoc]
  have w (U : Field G N) : f (act d j i false U) - f (act d j i true U) = -(2*d.y) * g U := by
    rw [← neg_sub,neg_mul,h d U]
  simp_rw [e]
  have rel : Integrable (fun U => r true U * f U - r false U * f U) μ :=
    (a true).sub (a false)
  rw [integral_sub rel (c.const_mul (2*d.y)),integral_sub (a true) (a false),
    integral_const_mul,integral_add c k]
  unfold r
  rw [ratio,ratio,Bool.not_true,Bool.not_false,← integral_sub (b false) (b true)]
  simp_rw [w]
  rw [integral_const_mul]
  ring

theorem tiny (bp : 0 ≤ β) {C t : ℝ} (p : 0 ≤ C) (h : 0 < t) :
    ∃ u : Step, 0 < u.y ∧ 160 * (β*u.y) ≤ 1 ∧ C*u.y < t := by
  let z := min 1 (min (1/(160*β+1)) (t/(C+1)))
  obtain ⟨y,a,b⟩ := exists_between (show 0 < z by unfold z; positivity)
  obtain ⟨k,l,m⟩ := (show y < 1 ∧ y < 1/(160*β+1) ∧ y < t/(C+1) by
    simpa only [z,lt_min_iff] using b)
  have n : 0 ≤ 1-y^2 := by nlinarith
  refine ⟨⟨Real.sqrt (1-y^2),y,?_,Real.sqrt_nonneg _,?_⟩,a,?_,?_⟩
  · rw [Real.sq_sqrt n]; ring
  · exact Real.sqrt_le_iff.mpr ⟨by norm_num,by nlinarith⟩
  · change 160*(β*y) ≤ 1
    linarith only [a,(lt_div_iff₀ (by positivity : 0 < 160*β+1)).mp l]
  change C*y < t
  linarith only [a,(lt_div_iff₀ (by positivity : 0 < C+1)).mp m]

theorem parts (hn : 2 ≤ N) (bp : 0 ≤ β) (h : linear_response j i f g) :
    (∫ U, score β j i U * f U + g U ∂law G N β) = 0 := by
  by_contra bad
  obtain ⟨u,dy,small,w⟩ := tiny β bp (show 0 ≤ (160*β)^2 * ‖f‖ by positivity) (abs_pos.mpr bad)
  have q : ∀ᵐ U ∂law G N β, ‖remainder β u j i f U‖ ≤ 2*(160*(β*u.y))^2 * ‖f‖ := by
    filter_upwards with U
    rw [remainder,norm_mul,Real.norm_eq_abs]
    exact mul_le_mul (approx β u j i hn bp dy small U) (f.norm_coe_le_norm U)
      (norm_nonneg _) (by positivity)
  have r := norm_integral_le_of_norm_le_const q
  rw [remainder_int β u j i f g h,Real.norm_eq_abs,abs_mul,abs_neg,abs_of_pos (by positivity :
    0 < 2*u.y),probReal_univ,mul_one] at r
  linarith only [r,mul_lt_mul_of_pos_left w dy]

#print axioms remainder_int
#print axioms parts
end Ward
end ObliqueWilson.Time.Shear
