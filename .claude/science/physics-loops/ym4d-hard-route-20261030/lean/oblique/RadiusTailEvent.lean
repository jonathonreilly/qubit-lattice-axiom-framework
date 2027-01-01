import RadiusTailCost

/-! Scale the probability estimate by the detected coefficient. A test that ignores one designated site can be subtracted before taking the tail. -/
noncomputable section
open MeasureTheory YangMills.Wilson Finset
namespace ObliqueWilson.Time.Staple.Radius
open Fold Wave Information Response Shear
open Strip _root_.ObliqueWilson.Time.Staple.Binary
attribute [local instance] Response.countable Response.prob
variable {N : ℕ} [NeZero N] (β : ℝ) {f : Obs G N}

namespace Pin
open Overlap.Two Tangent Spatial.Spin Information.Junction Columns

open Tube
variable (hn : 5 ≤ N) (bp : 0 ≤ β)
include hn bp

theorem coefficient_prob {F : Obs G N} {a : ℝ} (h : tracks F a) :
    1/100000000000 ≤ (law G N β).real {U | 1/3840 * |a| ≤ max 1 β * |F U|} := by
  by_cases z : a = 0
  · have e : {U | 1/3840 * |a| ≤ max 1 β * |F U|} = Set.univ := by
      apply Set.eq_univ_of_forall
      intro U
      simp only [Set.mem_ofPred_eq,z,abs_zero,mul_zero]
      positivity
    rw [e,probReal_univ]
    norm_num
  have e : tracks (a⁻¹ • F) 1 := by
    intro U p q
    rw [one_mul]
    have k := h U p q
    simp only [change,Noise.delta,ContinuousMap.smul_apply,smul_eq_mul] at k ⊢
    field_simp
    linarith only [k]
  apply le_trans _ (measureReal_mono (s₁:=visible (max 1 β) (a⁻¹ • F)) ?_)
  · linarith only [probability β hn bp _ e]
  intro U hu
  simp only [visible,Set.mem_ofPred_eq,ContinuousMap.smul_apply,smul_eq_mul,abs_mul,abs_inv] at hu ⊢
  apply (mul_le_mul_of_nonneg_right hu (abs_nonneg a)).trans_eq
  field_simp

omit hn bp in
theorem translate_prob (x : Site N) {A : Set (Field G N)} (m : MeasurableSet A) :
    (law G N β).real A = (law G N β).real (Fold.move x ⁻¹' A) := by
  rw [← integral_indicator_one m,← translate_int x ct β,
    ← integral_indicator_one ((move_cont _).measurable m)]
  simp only [Set.indicator,Set.mem_preimage,Pi.one_apply]
  rfl

variable (c : Site N → ℝ) (x : Site N)

set_option maxHeartbeats 700000 in
theorem local_prob (g : Obs G N) (h : blind (x+axisAt N 1) g) :
    1/100000000000 ≤ (law G N β).real
      {U | 1/3840 * |c x| ≤ max 1 β * |Columns.expand c (clover N) U - g U|} := by
  let F := Columns.expand c (clover N)
  have a : blind (axisAt N 1) (tr (-x) g) := by
    simpa only [neg_add_cancel_left] using translated_blind (-x) _ h
  have k : tracks (tr (-x) (F-g)) (c x) := by
    intro U p q
    have v := blind_change a U p q
    have e := read_coeff c x hn U p q
    rw [map_sub]
    change change U p q (tr (-x) F) = _ at e
    simp only [change,Noise.delta,ContinuousMap.sub_apply] at e v ⊢
    linarith only [e,v]
  let A := {U | 1/3840 * |c x| ≤ max 1 β * |F U - g U|}
  have m : MeasurableSet A := measurableSet_le measurable_const
    (measurable_const.mul (F.continuous.measurable.sub g.continuous.measurable).abs)
  change _ ≤ (law G N β).real A
  apply le_trans _ (translate_prob β (-x) m).ge
  change _ ≤ (law G N β).real {U | 1/3840 * |c x| ≤ max 1 β * |tr (-x) (F-g) U|}
  exact coefficient_prob β hn bp k

#print axioms coefficient_prob
#print axioms translate_prob
#print axioms local_prob
end Pin
end ObliqueWilson.Time.Staple.Radius
