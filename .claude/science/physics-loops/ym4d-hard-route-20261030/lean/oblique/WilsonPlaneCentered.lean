import WilsonPlaneSliceSum

/-! Center each smear with its own exact Wilson expectation.
The mean may depend on volume, but stays in a fixed compact set. -/
noncomputable section
open MeasureTheory YangMills.Wilson Finset Filter
namespace ObliqueWilson.Time.Smeared
open Fold Wave
open Information Cylinder Response
attribute [local instance] Response.countable Response.prob
attribute [local instance] Cylinder.suCompact

abbrev spread (A : Reader ℝ) := Set.Icc (-‖A.expr‖) ‖A.expr‖

def subtractMean (A : Reader ℝ) : C(ℝ × ↥(spread A),ℝ) :=
  ⟨fun z => z.1 - z.2.val,by fun_prop⟩

def centered (A : Reader ℝ) := (A.pair (parameter ↥(spread A))).post (subtractMean A)

theorem center_read {N : ℕ} [NeZero N] (A : Reader ℝ) (β : ℝ) {S : Finset (Link N)}
    {f : Field G N → ℝ} (h : A.uses S f) :
    (centered A).uses S (fun U => f U - ∫ V, f V ∂law G N β) := by
  let μ := law G N β
  have a := integral_mono (integrable μ h.cont).abs (integrable_const ‖A.expr‖)
    (A.bound h)
  rw [integral_const,probReal_univ,one_smul] at a
  have d : (∫ V, f V ∂μ) ∈ spread A :=
    abs_le.mp (abs_integral_le_integral_abs.trans a)
  exact Reader.uses.post (subtractMean A) (h.pair (preset S (⟨_,d⟩ : ↥(spread A))))

variable (L K : ℕ) [NeZero L] (j : ℕ) (β : ℝ) (f : Point → ℝ)

def field (U : Field G (siteCount L j K)) :=
  shiftedSmear L K j f U -
    ∫ V, YangMills.Wilson.smear G L j K f V ∂law G (siteCount L j K) β

theorem field_read {n : ℕ} {up : Bool} (h : covers L K f (cells n up)) :
    (centered (scan L K f n up)).uses (links (siteCount L j K) n up) (field L K j β f) := by
  have v := center_read _ β (reads_sum L K j f h)
  unfold shiftedSmear at v
  rw [translate_int (Time.point 5) ct β (YangMills.Wilson.smear G L j K f)] at v
  exact v

#print axioms center_read
#print axioms field_read
end ObliqueWilson.Time.Smeared
