import Mass

open Filter MeasureTheory
open scoped Topology InnerProductSpace NNReal
open YangMills YangMills.Construction
open SeparatedTuples ReflectionPositivity.TupleForm ReflectionPositivity.Reconstruction
open ReflectionPositivity.LatticeScalarProduct
open HilbertSpaceBasics LimitTheorem TheStatementsProvedTogether
open GapChain TorusRedraw.Transfer TorusRedraw.Fixed Excitation

namespace Phase
noncomputable section

theorem times_exists (a : Fin 3 → ℝ) (X Y : PositiveSpan) :
    ∃ W : PositiveSpan, W.val = formalMul X.val (pushSpan (translate (embedSpatial a)) Y.val) := by
  induction X using span_rule with
  | hx P =>
    induction Y using span_rule with
    | hx Q =>
      let V := shifted Q a
      have hv : P.val.juxt V.val ∈ supportedIn TimeAxis.upperHalfSpace := by
        by_cases h : P.val.Composable V.val
        · exact (attachTuple P V h).property
        simp [SepTuple.juxt,h,supportedIn,SepTuple.nil]
      refine ⟨posTupleVec ⟨_,hv⟩,?_⟩
      simp only [posTupleVec,pushSpan_basisVec,formalMul_basisVec]
      rfl
    | hz => exact ⟨0,by simp⟩
    | ha Y Z hy hz =>
      obtain ⟨U,hu⟩ := hy
      obtain ⟨V,hv⟩ := hz
      exact ⟨U+V,by simp only [Submodule.coe_add,hu,hv,map_add]⟩
    | hs c Y hy =>
      obtain ⟨U,hu⟩ := hy
      exact ⟨c • U,by simp only [Submodule.coe_smul_of_tower,hu,map_smul]⟩
  | hz => exact ⟨0,by simp⟩
  | ha X Z hx hz =>
    obtain ⟨U,hu⟩ := hx
    obtain ⟨V,hv⟩ := hz
    exact ⟨U+V,by simp only [Submodule.coe_add,hu,hv,map_add,LinearMap.add_apply]⟩
  | hs c X hx =>
    obtain ⟨U,hu⟩ := hx
    exact ⟨c • U,by simp only [Submodule.coe_smul_of_tower,hu,map_smul,LinearMap.smul_apply]⟩

def times (a : Fin 3 → ℝ) : PositiveSpan →ₗ[ℂ] PositiveSpan →ₗ[ℂ] PositiveSpan :=
  LinearMap.mk₂ ℂ (fun X Y => (times_exists a X Y).choose)
    (by intros; apply Subtype.ext
        refine (times_exists a _ _).choose_spec.trans ?_
        simp only [Submodule.coe_add,(times_exists _ _ _).choose_spec,map_add,LinearMap.add_apply])
    (by intros; apply Subtype.ext
        refine (times_exists a _ _).choose_spec.trans ?_
        simp only [Submodule.coe_smul_of_tower,(times_exists _ _ _).choose_spec,map_smul,
          LinearMap.smul_apply])
    (by intros; apply Subtype.ext
        refine (times_exists a _ _).choose_spec.trans ?_
        simp only [Submodule.coe_add,(times_exists _ _ _).choose_spec,map_add])
    (by intros; apply Subtype.ext
        refine (times_exists a _ _).choose_spec.trans ?_
        simp only [Submodule.coe_smul_of_tower,(times_exists _ _ _).choose_spec,map_smul])

theorem times_tuple (a : Fin 3 → ℝ) (X Y : Upper)
    (h : X.val.Composable (shifted Y a).val) :
    times a (posTupleVec X) (posTupleVec Y) = posTupleVec (attachTuple X (shifted Y a) h) := by
  apply Subtype.ext
  refine (times_exists a _ _).choose_spec.trans ?_
  simp only [posTupleVec,pushSpan_basisVec,formalMul_basisVec]
  rfl

#print axioms times_exists
#print axioms times_tuple
end
end Phase
