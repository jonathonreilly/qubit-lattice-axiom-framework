import WilsonSliceBlocks

/-!
Only a truncated intermediate prediction needs the information
estimate. Its truncation error is measured in the true Wilson law.
-/
noncomputable section
open MeasureTheory YangMills.Wilson
namespace ObliqueWilson.Time
open Fold Wave Information

variable {N : ℕ} [NeZero N] {G : GaugeModel} [SecondCountableTopology G.Carrier]
  (ct : Continuous G.normalizedRealTrace) (β : ℝ)

section
variable [IsProbabilityMeasure (law G N β)]
theorem two_cost (h f v : Obs G N)
    (e : energyOf β h = test (law G N β) h f + test (law G N β) h v) :
    energyOf β h ≤ 2 * energyOf β f + 2 * energyOf β v := by
  let μ := law G N β
  have a (g : Obs G N) : 0 ≤ test μ (h-(2:ℝ) • g) (h-(2:ℝ) • g) :=
    (square μ).pos _
  have b (g : Obs G N) : 4 * test μ h g ≤ energyOf β h + 4 * energyOf β g := by
    have r := a g
    change _ ≤ test μ h h + 4 * test μ g g
    simp only [two_smul,map_sub,map_add] at r
    rw [symmetry μ (h-_) h,symmetry μ (h-_) g,map_sub,map_add,map_sub,map_add,
      symmetry μ g h] at r
    linarith only [r]
  linarith only [e,b f,b v]
end

namespace Shift.Buffer
variable {w : Shift N} (r : w.Buffer)
  [IsProbabilityMeasure (law G N β)]

theorem smooth (t : ℝ) (g : Obs G N) (hg : r.diagram.A.reads g)
    {M : ℝ} (bd : ∀ U, |g U| ≤ M) :
    t^2 * w.far ct β ≤
      2 * energyOf β (t • pred ct β r.bridge - g) + 8*M^2 * r.diagram.info ct β := by
  let μ := law G N β
  let f := w.after ct β
  let u := w.common ct β
  let h := f-u
  let y := r.diagram.D.given ct β g
  let z := r.diagram.E.given ct β g
  have k : w.last.closed.reads h := Diagram.sub_reads (predict_keep _ _ _) (pred_kept ct β w.right)
  have same (l : Obs G N) (hl : w.inner.closed.reads l) : test μ l h = 0 := by
    change test μ l (pred ct β w.last - pred ct β w.inner) = 0
    rw [map_sub,pred_test ct β w.last l (w.inner.closed.reads_mono w.last.closed
      (w.inner.closed_sub w.right) hl),pred_test ct β w.inner l hl,sub_self]
  have hy : test μ h y = test μ h g := project_test _ _ _ _ g h k
  have hz : test μ h z = 0 := (symmetry μ h z).trans (same z (project_kept _ _ _ _ g))
  have he : test μ h h = test μ h (pred ct β r.bridge) := by
    have a : test μ h u = 0 := (symmetry μ h u).trans (same u (predict_keep _ _ _))
    change test μ h (pred ct β w.last - u) = _
    rw [map_sub,a,sub_zero,pred_test ct β w.last h k,
      pred_test ct β r.bridge h (w.last.closed.reads_mono r.bridge.closed
        (w.last.closed_sub r.within) k)]
  have e : energyOf β (t • h) =
      test μ (t • h) (t • pred ct β r.bridge - g) + test μ (t • h) (y-z) := by
    change test μ (t • h) (t • h) = _
    rw [map_smul,map_sub _ (t • pred ct β r.bridge) g,map_smul,map_sub _ y z,
      symmetry μ (t • h) h,
      symmetry μ (t • h) (pred ct β r.bridge),symmetry μ (t • h) g,
      symmetry μ (t • h) y,symmetry μ (t • h) z]
    simp only [map_smul,smul_eq_mul]
    rw [symmetry μ (pred ct β r.bridge) h,symmetry μ g h,symmetry μ y h,symmetry μ z h,he,hy,hz]
    ring
  have a := two_cost β _ _ _ e
  have b : energyOf β (y-z) ≤ 4*M^2 * r.diagram.info ct β :=
    r.diagram.loss_bound ct β g hg bd
  have scale : energyOf β (t • h) = t^2 * w.far ct β := (square μ).scale t h
  rw [scale] at a
  linarith only [a,b]

#print axioms two_cost
#print axioms smooth
end Shift.Buffer
end ObliqueWilson.Time
