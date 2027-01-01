import RadiusGaugeMean

/-! Wilson expectations on the finite torus. No logarithmic loss for a face, the absolute energy contrast mark or its two-point function. -/
noncomputable section
open MeasureTheory YangMills.Wilson Finset
namespace ObliqueWilson.Time.Staple.Radius
open Fold Wave Information Response Shear
open Strip _root_.ObliqueWilson.Time.Staple.Binary
attribute [local instance] Response.countable Response.prob
variable {N : ℕ} [NeZero N] (β : ℝ) {f : Obs G N}

namespace Line
open Overlap.Two Tube

theorem face_total (p : Face N) :
    Pressure.count N * (∫ U, energy G U p ∂law G N β) ≤ Pressure.mean G N β := by
  let μ := law G N β
  obtain ⟨⟨x,a,b⟩,h⟩ := p
  let P (y : Site N) : Face N := ⟨(y,a,b),h⟩
  have e (y) : (∫ U, energy G U (P y) ∂μ) = ∫ U, energy G U (P x) ∂μ := by
    simpa only [P,YangMills.Wilson.energy,Fold.move,← add_assoc,sub_add_cancel] using
      translate_int (y-x) ct β (fun U => energy G U (P x))
  have i (y) : Integrable (fun U => energy G U (P y)) μ :=
    (face_cont G ct _).integrable_of_hasCompactSupport (HasCompactSupport.of_compactSpace _)
  have j : Integrable (fun U => action G U) μ :=
    (Pressure.act_cont ct).integrable_of_hasCompactSupport (HasCompactSupport.of_compactSpace _)
  have d (U : Field G N) : ∑ y, energy G U (P y) ≤ action G U := by
    simpa only [P,sub_zero] using Pressure.displaced scalar_bound U 0 a b h
  have z := integral_mono (integrable_finsetSum univ fun y _ => i y) j d
  rw [integral_finsetSum univ fun y _ => i y] at z
  simp only [e,sum_const,card_univ,nsmul_eq_mul] at z
  exact z

theorem count_value (N : ℕ) [NeZero N] : Pressure.count N = (N:ℝ)^4 := by
  unfold Pressure.count
  rw [← card_univ,card_sites,Nat.cast_pow]

variable (bp : 0 ≤ β) (side : β/2 ≤ 2^N)
include bp side

theorem local_bound {x c : ℝ} (cp : 0 ≤ c)
    (h : Pressure.count N * x ≤ c * Pressure.mean G N β) :
    β * x ≤ c * 7000 := by
  apply le_of_mul_le_mul_left _ (Pressure.count_pos N)
  have a := action_mean β N bp side
  rw [← count_value] at a
  linarith only [mul_le_mul_of_nonneg_left h bp,mul_le_mul_of_nonneg_left a cp]

theorem local_face (p : Face N) :
    β * (∫ U, energy G U p ∂law G N β) ≤ 7000 := by
  simpa using local_bound β bp side zero_le_one (by rw [one_mul]; exact face_total β p)

theorem local_mark :
    β * (∫ U, |mark G 0 U| ∂law G N β) ≤ 28000 :=
  (local_bound β bp side (by norm_num) (Pressure.activity scalar_bound ct β)).trans_eq
    (by norm_num)

theorem local_pair (y : Site N) : β * |ObliqueWilson.pair G β y| ≤ 112000 :=
  (local_bound β bp side (by norm_num) (Pressure.all_pairs scalar_bound ct β y)).trans_eq
    (by norm_num)

#print axioms face_total
#print axioms local_bound
#print axioms local_face
#print axioms local_mark
#print axioms local_pair
end Line
end ObliqueWilson.Time.Staple.Radius
