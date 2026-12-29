import Separate

open Filter MeasureTheory
open scoped Topology InnerProductSpace NNReal
open YangMills YangMills.Construction
open SeparatedTuples ReflectionPositivity.TupleForm ReflectionPositivity.Reconstruction
open ReflectionPositivity.LatticeScalarProduct
open HilbertSpaceBasics LimitTheorem TheStatementsProvedTogether
open GapChain TorusRedraw.Transfer TorusRedraw.Fixed Excitation

namespace Phase
noncomputable section

/-- The actual lists used by formal multiplication can be
concatenated at this spatial displacement. -/
def FitsAt {I : Type*} (F : I → PositiveSpan) (X : PositiveSpan) (n : ℕ) : Prop :=
  ∀ i, ∀ Y : (F i).val.support, ∀ Z : X.val.support,
    Y.val.Composable (push (translate (embedSpatial (space n))) Z.val)

theorem fits_eventually {I : Type*} [Fintype I] {σ : TupleFunctional}
    {C : SystemsWithFiveBounds.LimitConstants}
    (hc : SystemsWithFiveBounds.InverseSquareClustering C σ)
    (F : I → PositiveSpan) (X : PositiveSpan) : ∀ᶠ n in atTop, FitsAt F X n := by
  unfold FitsAt
  refine eventually_all.mpr fun i => eventually_all.mpr fun Y => eventually_all.mpr fun Z => ?_
  exact (far_cluster C Y.val Z.val one_pos).mono fun _ h => (h σ hc).1

#print axioms fits_eventually
end
end Phase
