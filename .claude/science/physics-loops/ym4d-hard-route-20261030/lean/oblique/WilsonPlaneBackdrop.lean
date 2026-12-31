import WilsonPlanePlaced

/-! Compare a translated seam projection with the projection on
any larger patch of the original wall. -/
noncomputable section
open MeasureTheory YangMills.Wilson Finset
namespace ObliqueWilson.Time.Information.Patch
open Fold Wave Split Strip Junction

variable {N : ℕ} [NeZero N] {G : GaugeModel} [SecondCountableTopology G.Carrier]
  (ct : Continuous G.normalizedRealTrace) (β : ℝ)
variable [IsProbabilityMeasure (law G N β)]

omit [NeZero N] [SecondCountableTopology G.Carrier] in
theorem pull_reads {z : Site N} {R A : Region N} {f : Obs G N}
    (r : R.reads f) (k : ∀ y, R.has y → A.has (z+y)) :
    A.reads (pull z f) := by
  intro U V
  apply Band.same_kept _ r
  exact fun y hy => if_pos (k y hy)

include ct

theorem shift_ip (z : Site N) (f g : Obs G N) :
    test (law G N β) (pull z f) g = test (law G N β) f (pull (-z) g) := by
  change (∫ U, g U * f (Fold.move z U) ∂law G N β) = _
  rw [← translate_int (-z) ct β]
  simp only [undo]
  rfl

theorem shrink {R A : Region N} {z : Site N} (k : ∀ y, A.has y → R.has (-z+y))
    (f u v : Obs G N)
    (a : ∀ g, R.reads g → test (law G N β) g u = test (law G N β) g f)
    (b : ∀ g, R.reads g → test (law G N β) g v = test (law G N β) g f) :
    test (law G N β) (pull z u) (A.given ct β (pull z v)) ≤
      energyOf β (R.given ct β f) := by
  let μ := law G N β
  let w := A.given ct β (pull z v)
  let g := pull (-z) w
  have hw : A.reads w := project_kept _ _ _ _ _
  have r : R.reads g := pull_reads hw k
  have e : test μ g f = energyOf β g := by
    rw [← b g r,symmetry]
    change test μ v (pull (-z) w) = _
    rw [← shift_ip ct β z v w,symmetry,← project_test A.d A.k ct β (pull z v) w hw]
    change (∫ U, w U*w U ∂law G N β) = _
    exact (translate_int (-z) ct β (fun U => w U*w U)).symm
  have h : energyOf β g ≤ energyOf β (R.given ct β f) :=
    min_square μ _ g ((project_test R.d R.k ct β f g r).trans e)
  rw [shift_ip ct β z u w,symmetry]
  exact le_trans (le_of_eq ((a g r).trans e)) h

#print axioms shift_ip
#print axioms shrink
end ObliqueWilson.Time.Information.Patch
