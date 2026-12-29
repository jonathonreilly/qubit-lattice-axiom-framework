import Two

open Filter MeasureTheory
open scoped Topology InnerProductSpace NNReal
open YangMills YangMills.Construction
open SeparatedTuples ReflectionPositivity.TupleForm ReflectionPositivity.Reconstruction
open ReflectionPositivity.LatticeScalarProduct
open HilbertSpaceBasics LimitTheorem TheStatementsProvedTogether
open GapChain TorusRedraw.Transfer TorusRedraw.Fixed Excitation

namespace Phase
noncomputable section

/-- Place each separated tuple wholly above the reflection plane
by translation. The offset is fixed before taking lattice limits. -/
structure Placement where
  above : SepTuple → Upper
  shift : ∀ X, ∃ v, (above X).val = push (SeparatedTuples.translate v) X

theorem placements : Nonempty Placement := by
  choose v hv using translate_above
  exact ⟨⟨fun X => ⟨_,hv X⟩, fun X => ⟨v X,rfl⟩⟩⟩

def place (P : Placement) (F : FormalSpan) : PositiveSpan :=
  ∑ X ∈ F.support, ((F X).re : ℂ) • posTupleVec (P.above X)

theorem placed_mean {σ : TupleFunctional} (ht : ∀ v, σ.IsInvariant (SeparatedTuples.translate v))
    (P : Placement) (F : FormalSpan) :
    σ.spanExtension (place P F).val = ((σ.spanExtension F).re : ℂ) := by
  classical
  have he (X : SepTuple) : σ (P.above X).val = σ X := by
    obtain ⟨v,hv⟩ := P.shift X
    rw [hv,ht v]
  rw [evaluate]
  unfold place
  simp only [Submodule.coe_sum,Submodule.coe_smul_of_tower, map_sum,map_smul,
    posTupleVec,TupleFunctional.spanExtension,linearExtend_basisVec,he,smul_eq_mul,
    Complex.ofReal_sum,Complex.ofReal_mul]

#print axioms placements
#print axioms placed_mean
end
end Phase
