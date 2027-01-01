import WilsonSliceConditional
import WilsonMomentRate

/-! Freeze the links outside a region. Only the oscillations at
discarded sites enter the error, even when the region is large. -/
noncomputable section
open MeasureTheory YangMills.Wilson Finset
namespace ObliqueWilson.Time.Staple
open Fold Wave Information Local
variable {N : ℕ} [NeZero N] {G : GaugeModel} [SecondCountableTopology G.Carrier]
  (ct : Continuous G.normalizedRealTrace) (β : ℝ) [IsProbabilityMeasure (law G N β)]

variable (A : Region N)
open scoped Classical

def outside (c : Site N → ℝ) (i : Site N) := if A.has i then 0 else c i
def inside (c : Site N → ℝ) (i : Site N) := if A.has i then c i else 0

omit [NeZero N] [SecondCountableTopology G.Carrier] in
def freeze (h : Obs G N) : Obs G N :=
  ⟨fun U => h (A.join U 1), h.continuous.comp
    ((sew_cont A.d A.k).comp (continuous_id.prodMk continuous_const))⟩

omit [NeZero N] [SecondCountableTopology G.Carrier] in
theorem freeze_reads (h : Obs G N) : A.reads (freeze A h) := by
  intro U V
  apply congrArg h
  funext i
  by_cases a : A.k (A.d.r i) <;> simp [Region.join,sew,a]

omit [NeZero N] [SecondCountableTopology G.Carrier] in
theorem freeze_osc {h : Obs G N} {c : Site N → ℝ} (o : Osc h c) :
    Osc (freeze A h) (inside A c) := by
  refine ⟨fun i => by unfold inside; split; exact o.pos i; exact le_rfl,?_⟩
  intro i U V e
  have same (j) (hj : j ≠ i) : (A.join U (1 : Field G N)) j = (A.join V 1) j := by
    simp only [Region.join,sew,e j hj]
  unfold inside
  split
  · exact o.change i _ _ same
  next a =>
    have z : A.join U (1 : Field G N) = A.join V 1 := by
      funext j
      by_cases b : j = i
      · subst j
        unfold Region.has at a
        simp [Region.join,sew,a]
      exact same _ b
    change |h _ - h _| ≤ 0
    rw [z,sub_self,abs_zero]

omit [SecondCountableTopology G.Carrier] in
theorem freeze_error {h : Obs G N} {c : Site N → ℝ} (o : Osc h c) (U : Field G N) :
    |h U - freeze A h U| ≤ ∑ i, outside A c i := by
  let g (V) := h (A.join U V)
  have m : Osc g (outside A c) := by
    refine ⟨fun i => by unfold outside; split; exact le_rfl; exact o.pos i,?_⟩
    intro i V W e
    have same (j) (hj : j ≠ i) : (A.join U V) j = (A.join U W) j := by
      simp only [Region.join,sew,e j hj]
    unfold outside
    split
    next a =>
      have z : A.join U V = A.join U W := by
        funext j
        by_cases b : j = i
        · subst j
          unfold Region.has at a
          simp [Region.join,sew,a]
        exact same _ b
      simp [g,z]
    exact o.change i _ _ same
  have z : A.join U U = U := by ext; simp [Region.join,sew]
  have e := m.total U 1
  dsimp only [g] at e
  rw [z] at e
  exact e

theorem pairing_error (f : Obs G N) {h : Obs G N} {c : Site N → ℝ} (o : Osc h c) :
    test (law G N β) f h ≤ test (law G N β) f (freeze A h) +
      (∑ i, outside A c i) * Band.mass β f := by
  let μ := law G N β
  have i := f.continuous.abs.integrable_of_hasCompactSupport (μ:=μ)
    (HasCompactSupport.of_compactSpace _)
  rw [add_comm,← sub_le_iff_le_add,← map_sub,Band.mass,← integral_const_mul]
  refine integral_mono (mul_int μ (h - freeze A h) f) (i.const_mul _) fun U => ?_
  refine (le_abs_self _).trans ?_
  rw [abs_mul]
  exact mul_le_mul_of_nonneg_right (freeze_error A o U) (abs_nonneg _)

#print axioms freeze_osc
#print axioms pairing_error
end ObliqueWilson.Time.Staple
