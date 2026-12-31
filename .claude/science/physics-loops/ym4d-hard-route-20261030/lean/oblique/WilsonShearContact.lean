import WilsonShearPlane

/-! Absolute estimates for the unnormalized clover, without
any input on the joint law of the faces. -/
noncomputable section
open MeasureTheory YangMills.Wilson Finset
namespace ObliqueWilson.Time.Shear
open Fold Wave Response Columns
attribute [local instance] Response.countable Response.prob
variable {N : ℕ} [NeZero N] (β : ℝ)

open Tangent Overlap.Two

theorem contraction_bound (a b : SU) : |contraction a b| ≤ 1 := by
  have p (x : SU) : ∑ j : Fin 3, coord x j.succ ^ 2 ≤ 1 := by
    have e := Response.norm x
    rw [Fin.sum_univ_succ] at e
    linarith only [e,sq_nonneg (coord x 0)]
  rw [three]
  have u := abs_sum_le_sum_abs (fun j : Fin 3 => coord a j.succ * coord b j.succ) univ
  have v : ∑ j : Fin 3, |coord a j.succ * coord b j.succ| ≤
      ∑ j : Fin 3, (coord a j.succ ^ 2 + coord b j.succ ^ 2)/2 := by
    apply sum_le_sum
    intro j _
    rw [abs_le]
    constructor <;> nlinarith [sq_nonneg (coord a j.succ + coord b j.succ),
      sq_nonneg (coord a j.succ - coord b j.succ)]
  rw [← sum_div,sum_add_distrib] at v
  linarith only [u,v,p a,p b]

theorem alt_bound {F : Bool → Bool → ℝ} (h : ∀ s t, |F s t| ≤ 1) :
    |alt F| ≤ 1 := by
  unfold alt
  rw [abs_le]
  constructor <;> linarith only [abs_le.mp (h true true),abs_le.mp (h true false),
    abs_le.mp (h false true),abs_le.mp (h false false)]

omit [NeZero N] in
theorem bounded (U : Field G N) : |clover N U| ≤ 2 := by
  have a (b : Fin 4) : |term U b| ≤ 1 :=
    alt_bound (fun _ _ => alt_bound (fun _ _ => contraction_bound _ _))
  exact (abs_add_le (term U 1) (term U 3)).trans (by linarith only [a 1,a 3])

theorem moment (N : ℕ) [NeZero N] : Q β (clover N) ≤ 4 := by
  let μ := law G N β
  have a : ∀ U : Field G N, clover N U * clover N U ≤ 4 := by
    intro U
    nlinarith only [abs_le.mp (bounded U)]
  have b := integral_mono (mul_int μ (clover N) (clover N)) (integrable_const 4) a
  rw [integral_const,probReal_univ,one_smul] at b
  exact b

theorem uniform {B : ℕ} (per : N = 2*B) {c : Site N → ℝ} (s : supported [2,0] c) :
    Q β (expand c (clover N)) ≤ 4096 * norm2 c := by
  have p : 0 ≤ norm2 c := sum_nonneg fun _ _ => sq_nonneg _
  apply (plane β per s).trans
  exact mul_le_mul_of_nonneg_right (by linarith only [moment β N]) p

#print axioms contraction_bound
#print axioms bounded
#print axioms moment
#print axioms uniform
end ObliqueWilson.Time.Shear
