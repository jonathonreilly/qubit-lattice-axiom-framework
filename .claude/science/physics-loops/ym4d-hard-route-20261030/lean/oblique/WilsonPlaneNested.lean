import WilsonPlaneMixedBound

/-! Pointwise conditioning on a patch after conditioning on both
planes agrees with conditioning on the patch directly. -/
noncomputable section
open MeasureTheory YangMills.Wilson Finset
namespace ObliqueWilson.Time.Information.Region
open Fold Wave

variable {N : ℕ} [NeZero N] {G : GaugeModel} [SecondCountableTopology G.Carrier]
  (A B : Region N) (ct : Continuous G.normalizedRealTrace) (β : ℝ)

theorem given_tower (h : A.sub B) (f : Obs G N) :
    A.given ct β (B.given ct β f) = A.given ct β f := by
  let w : Obs G N := ⟨weight β,weight_cont ct β⟩
  have r : B.reads (B.given ct β f) := project_kept _ _ _ _ _
  have b : B.avg (w * B.given ct β f) = B.avg (w*f) := by
    rw [B.extract _ _ r]
    ext U
    change B.density ct β U * (B.avg (w*f) U / B.density ct β U) = _
    exact mul_div_cancel₀ _ (B.pos ct β U).ne'
  ext U
  change A.avg (w * B.given ct β f) U / A.density ct β U =
    A.avg (w*f) U / A.density ct β U
  rw [← A.tower B h (w * B.given ct β f),b,A.tower B h]

theorem preserves_gauge (cy : Cyclic G) {f : Obs G N} (hf : Band.invariant f) :
    Band.invariant (A.given ct β f) :=
  fun h => Band.project_gauge A.d ct cy β A.k h (hf h)

#print axioms given_tower
#print axioms preserves_gauge
end ObliqueWilson.Time.Information.Region
end

noncomputable section
open MeasureTheory YangMills.Wilson Finset
namespace ObliqueWilson.Time.Tangent
open Fold Wave Information Information.Junction Information.Patch Overlap.Two
open Response
attribute [local instance] Response.countable Response.prob

variable {N : ℕ} [NeZero N]

variable (β w : ℝ) (L : Slab N) (l : L.a = 5) (s : ℕ)

include l in
theorem projected (u : Obs G N) :
    residue β L s u = (both L).given ct β u - (patch N s).given ct β u := by
  rw [residue_apply,(patch N s).given_tower _ ct β (contained s L l)]

theorem local_current :
    (patch N s).reads ((patch N s).given ct β (w • current N)) ∧
      Band.invariant ((patch N s).given ct β (w • current N)) := by
  refine ⟨project_kept _ _ _ _ _,(patch N s).preserves_gauge ct β (su_cyclic 2 (by decide)) ?_⟩
  intro h U
  rw [ContinuousMap.smul_apply,ContinuousMap.smul_apply,invariant_current h U]

#print axioms projected
#print axioms local_current
end ObliqueWilson.Time.Tangent
