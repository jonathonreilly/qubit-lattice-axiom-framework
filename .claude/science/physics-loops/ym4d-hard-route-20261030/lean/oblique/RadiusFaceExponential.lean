import RadiusStripFour

/-! A single plaquette has a uniform exponential moment on the even SU(2) torus in the pressure window. -/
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

variable (bp : 0 ≤ β) (side : β/2 ≤ 2^N)
include bp side

theorem action_lm : lm β (fun U : Field G N => β/2 * action G U) ≤ 3500 * (N:ℝ)^4 := by
  have e (U : Field G N) :
      weight β U * Real.exp (β/2 * action G U) = weight (β/2) U := by
    rw [weight,weight,← Real.exp_add]
    congr 1
    ring
  unfold lm
  rw [law_int ct]
  simp_rw [e]
  change Real.log (Pressure.partition G N (β/2) / Pressure.partition G N β) ≤ _
  apply Real.exp_le_exp.mp
  rw [Real.exp_log (div_pos (Line.pos_partition _ _) (Line.pos_partition _ _))]
  exact (div_le_iff₀ (Line.pos_partition β N)).mpr (Line.ratio β N bp side)

variable (per : N = 2*B)
include per

theorem at_origin {a b : Fin 4} (h : a < b) :
    lm β (fun U : Field G N => β/32 * energy G U (plaque h 0)) ≤ 3500 := by
  have e := full_box β h per (β/32) (by positivity)
  have t (U : Field G N) :
      16 * (β/32) * (∑ x, energy G U (plaque h x)) ≤ β/2 * action G U := by
    rw [show 16 * (β/32) = β/2 by ring]
    apply mul_le_mul_of_nonneg_left _ (by positivity)
    simpa only [plaque,sub_zero] using Pressure.displaced Line.scalar_bound U 0 a b h
  have l := lm_le β (continuous_const.mul
    (continuous_finsetSum univ fun x _ => face_cont G ct (plaque h x)))
    (continuous_const.mul (Pressure.act_cont ct)) t
  have n := NeZero.pos N
  apply le_of_mul_le_mul_left _ (by positivity : (0:ℝ) < (N:ℝ)^4)
  exact e.trans (l.trans ((action_lm β bp side).trans_eq (mul_comm _ _)))

theorem face_exp (p : Face N) :
    (∫ U, Real.exp (β/32 * energy G U p) ∂law G N β) ≤ Real.exp 3500 := by
  obtain ⟨⟨x,a,b⟩,h⟩ := p
  have t := at_origin β bp side per h
  unfold lm at t
  rw [← translate_int x ct β (fun U => Real.exp (β/32 * energy G U (plaque h 0)))] at t
  have s (U : Field G N) :
      energy G (Fold.move x U) (plaque h 0) = energy G U (plaque h x) := by
    simp [YangMills.Wilson.energy,Fold.move,plaque]
  simp_rw [s] at t
  let r := ∫ U, Real.exp (β/32 * energy G U (plaque h x)) ∂law G N β
  change r ≤ Real.exp 3500
  rcases le_or_gt r 0 with w|w
  · exact w.trans (Real.exp_pos _).le
  exact (Real.log_le_iff_le_exp w).mp t

#print axioms action_lm
#print axioms at_origin
#print axioms face_exp
end Board
end ObliqueWilson.Time.Staple.Radius
