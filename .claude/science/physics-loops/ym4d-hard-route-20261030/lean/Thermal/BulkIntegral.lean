import Thermal.BulkWeight

namespace GapChain.Thermal
open Wilson MeasureTheory
noncomputable section
variable {N : Sides} {o : Fin (N 0)} {E : Finset (Site N)} {r d : ℕ} {β w m : ℝ}
variable {f g : Config N → ℝ}

theorem bulk_log_le {x y b : ℝ} (hx : 0 < x) (hy : 0 < y) :
    Real.log x - Real.log y ≤ b ↔ x ≤ Real.exp b * y := by
  rw [sub_le_iff_le_add,← Real.exp_le_exp,Real.exp_add,Real.exp_log hx,Real.exp_log hy]

theorem bulk_log_integral {X : Type} [TopologicalSpace X] [CompactSpace X]
    [MeasurableSpace X] [BorelSpace X] [Nonempty X]
    (μ : Measure X) [IsFiniteMeasure μ] [μ.IsOpenPosMeasure] {a c : X → ℝ} {b : ℝ}
    (ha : Continuous a) (hc : Continuous c) (pa : ∀ x, 0 < a x) (pc : ∀ x, 0 < c x)
    (h : ∀ x, |Real.log (a x) - Real.log (c x)| ≤ b) :
    |Real.log (∫ x, a x ∂μ) - Real.log (∫ x, c x ∂μ)| ≤ b := by
  obtain ⟨y⟩ := ‹Nonempty X›
  have hpos {t : X → ℝ} (ct : Continuous t) (pt : ∀ x, 0 < t x) : 0 < ∫ x, t x ∂μ :=
    integral_pos_of_integrable_nonneg_nonzero (x := y) ct (ribbon_int ct)
      (fun x => (pt x).le) (pt _).ne'
  rw [abs_sub_le_iff,bulk_log_le (hpos ha pa) (hpos hc pc),
      bulk_log_le (hpos hc pc) (hpos ha pa),← integral_const_mul,← integral_const_mul]
  constructor
  · exact integral_mono (ribbon_int ha) (ribbon_int (hc.const_mul _)) fun x =>
      (bulk_log_le (pa x) (pc x)).mp (abs_sub_le_iff.mp (h x)).1
  exact integral_mono (ribbon_int hc) (ribbon_int (ha.const_mul _)) fun x =>
    (bulk_log_le (pc x) (pa x)).mp (abs_sub_le_iff.mp (h x)).2

/-- Integrate all four directions outside the closed collar and all
direction 1 links selected by E inside it. -/
def bulkZ (β : ℝ) (E : Finset (Site N)) (o : Fin (N 0)) (r d : ℕ)
    (f : Config N → ℝ) (U : Config N) :=
  ∫ z, ribbonIntegral β E f (bulkFill o r d U z) ∂twinHaar N

def bulkMean (β : ℝ) (E : Finset (Site N)) (o : Fin (N 0)) (r d : ℕ)
    (f : Config N → ℝ) (U : Config N) :=
  bulkZ β E o r d f U / bulkZ β E o r d 1 U

theorem bulk_fill_fixed (o : Fin (N 0)) (r d : ℕ) (U : Config N) :
    Continuous (bulkFill o r d U) :=
  (bulk_fill_cont o r d).comp (continuous_const.prodMk continuous_id)

theorem bulk_z_cont (β : ℝ) (E : Finset (Site N)) (o : Fin (N 0)) (r d : ℕ)
    (cf : Continuous f) : Continuous (bulkZ β E o r d f) := by
  have hc := (ribbon_integral_cont β E cf).comp (bulk_fill_cont o r d)
  unfold bulkZ
  simpa only [Measure.restrict_univ] using
    continuous_parametric_integral_of_continuous (μ := twinHaar N)
      (f := fun U z => ribbonIntegral β E f (bulkFill o r d U z))
      hc (isCompact_univ : IsCompact (Set.univ : Set (Config N × Config N)))

theorem bulk_z_pos (β : ℝ) (E : Finset (Site N)) (o : Fin (N 0)) (r d : ℕ)
    (cf : Continuous f) (pf : ∀ X, 0 < f X) (U : Config N) :
    0 < bulkZ β E o r d f U := by
  have hc := (ribbon_integral_cont β E cf).comp (bulk_fill_fixed o r d U)
  exact integral_pos_of_integrable_nonneg_nonzero (x := (U,U)) hc (ribbon_int hc)
    (fun _ => (collar_integral_pos β E _ cf pf).le) (collar_integral_pos β E _ cf pf).ne'

theorem bulk_pos (β : ℝ) (E : Finset (Site N)) (o : Fin (N 0)) (r d : ℕ)
    (U : Config N) : 0 < bulkZ β E o r d 1 U :=
  bulk_z_pos β E o r d continuous_const (fun _ => one_pos) U

#print axioms bulk_log_le
#print axioms bulk_log_integral
#print axioms bulk_fill_fixed
#print axioms bulk_z_cont
#print axioms bulk_z_pos
#print axioms bulk_pos
end
end GapChain.Thermal
