import RadiusPinChange

/-! A preimage estimate for a rotated Wilson link in an arbitrary direction, optionally localized to an invariant exterior. -/
noncomputable section
open MeasureTheory YangMills.Wilson Finset
namespace ObliqueWilson.Time.Staple.Radius
open Fold Wave Information Response Shear
open Strip _root_.ObliqueWilson.Time.Staple.Binary
attribute [local instance] Response.countable Response.prob
variable {N : ℕ} [NeZero N] (β : ℝ) {f : Obs G N}

namespace Pin
open Overlap.Two Tangent Spatial.Spin Information.Junction Columns

variable (d : Step) (i : Fin 3) (x : Site N) (dir : Fin 4)
  {S K : Set (Field G N)}

theorem transfer (s : Bool) (ms : MeasurableSet S) :
    (∫ U in turn d i x dir s ⁻¹' S, factor β d i x dir s U ∂law G N β) =
      (law G N β).real S := by
  rw [← integral_indicator ((turn_cont d i x dir s).measurable ms),
    ← integral_indicator_one ms,law_int ct,law_int ct]
  have e (U : Field G N) : weight β U *
      (turn d i x dir s ⁻¹' S).indicator (fun V => factor β d i x dir s V) U =
      weight β (turn d i x dir s U) * S.indicator 1 (turn d i x dir s U) := by
    by_cases h : turn d i x dir s U ∈ S
    · rw [Set.indicator_of_mem (Set.mem_preimage.mpr h),Set.indicator_of_mem h,
        Pi.one_apply,mul_one]
      exact mul_div_cancel₀ _ (Real.exp_pos _).ne'
    rw [Set.indicator_of_notMem (mt Set.mem_preimage.mp h),
        Set.indicator_of_notMem h,mul_zero,mul_zero]
  simp_rw [e]
  exact congrArg (· / Split.Z G N β)
    (change_int (moveLeg d i dir s) x (fun V => weight β V * S.indicator 1 V))

theorem preimage (bp : 0 ≤ β) (dy : 0 < d.y) (fit : 80 * β * d.y^2 ≤ 1)
    (hn : 2 ≤ N) (s : Bool) {t : ℝ} (tp : 0 < t)
    (ms : MeasurableSet S) (mk : MeasurableSet K) (sub : S ⊆ K)
    (inv : ∀ a, turn d i x dir a ⁻¹' K = K) :
    (law G N β).real (turn d i x dir s ⁻¹' S) ≤
      9*t * (law G N β).real S + (1/t) * (law G N β).real K := by
  let μ := law G N β
  let A := turn d i x dir s ⁻¹' S
  have v (a) : Integrable (fun U => factor β d i x dir a U) μ :=
    (factor β d i x dir a).continuous.integrable_of_hasCompactSupport (HasCompactSupport.of_compactSpace _)
  have k : A ⊆ turn d i x dir (!s) ⁻¹' K := by
    rw [inv,← inv s]
    exact Set.preimage_mono sub
  have b := setIntegral_mono_set (v (!s) |>.integrableOn)
    (ae_of_all _ (fun U => (factor_pos β d i x dir (!s) U).le)) (Filter.Eventually.of_forall k)
  have bound := b.trans_eq (transfer β d i x dir (!s) mk)
  have h := integral_mono (μ:=μ.restrict A) (integrable_const 1)
    (((v s).restrict.const_mul (9*t)).add ((v (!s)).restrict.const_mul (1/t)))
    (fun U => factor_pay β d i x dir bp dy fit hn U s tp)
  simp only [Pi.add_apply] at h
  rw [setIntegral_const,smul_eq_mul,mul_one,integral_add
      ((v s).restrict.const_mul _) ((v (!s)).restrict.const_mul _),
      integral_const_mul,integral_const_mul] at h
  unfold A μ at h
  rw [transfer β d i x dir s ms] at h
  exact h.trans (add_le_add le_rfl (mul_le_mul_of_nonneg_left bound (by positivity)))


#print axioms transfer
#print axioms preimage
end Pin
end ObliqueWilson.Time.Staple.Radius
