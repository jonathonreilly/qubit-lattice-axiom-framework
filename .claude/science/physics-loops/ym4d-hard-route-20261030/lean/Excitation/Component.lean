import First

/-! Extract *one* component with the exported scalar Euclidean properties,
a unique time-fixed vacuum and a nonzero orthogonal vector. -/

open Filter MeasureTheory
open scoped Topology InnerProductSpace NNReal
open YangMills YangMills.Construction
open SeparatedTuples ReflectionPositivity.TupleForm ReflectionPositivity.Reconstruction
open HilbertSpaceBasics LimitTheorem
open GapChain TorusRedraw.Transfer TorusRedraw.Fixed

namespace Excitation
noncomputable section

def Moving (σ : TupleFunctional) : Prop :=
  ∃ hp : IsPosSemidef (reflectionForm σ), HasReconstruction σ hp ∧
    Simple (timeShift σ hp) (vacuum σ hp) ∧
    ∃ w : PhysicalSpace σ hp, ⟪vacuum σ hp,w⟫_ℂ = 0 ∧ w ≠ 0 ∧
      ∀ u : ℝ≥0, 0 < ‖timeShift σ hp u w‖ ∧
        ‖timeShift σ hp 1 (timeShift σ hp u w)‖ < ‖timeShift σ hp u w‖

theorem moving {σ : TupleFunctional} {Z : PositiveSpan}
    (hs : HasUniqueVacuum σ) (he : Excites σ Z) : Moving σ := by
  obtain ⟨hp,hr,s⟩ := hs
  let T := timeShift σ hp
  let Ω := vacuum σ hp
  let x := posClass σ hp Z
  let w := TorusRedraw.Transfer.center Ω x
  have d : Dynamics T Ω := dynamics hr
  have hc : ∀ x, Continuous fun t => T t x := hr.2.1.2.2.1
  have ho : ⟪Ω,w⟫_ℂ = 0 := by
    dsimp only [w,TorusRedraw.Transfer.center]
    rw [inner_sub_right,inner_smul_right,inner_self_eq_norm_sq_to_K,d.unit]
    simp
  have hn : w ≠ 0 := fun hz => he hp hr ⟨⟪Ω,x⟫_ℂ,sub_eq_zero.mp hz⟩
  have hm : ∃ t, T t w ≠ w := by
    by_contra! hf
    obtain ⟨c,hh⟩ := s w hf
    change w = c • Ω at hh
    rw [hh,inner_smul_right,inner_self_eq_norm_sq_to_K,d.unit] at ho
    simp at ho
    exact hn (by rw [hh,ho,zero_smul])
  exact ⟨hp,hr,s,w,ho,hn,fun u => ⟨norm_pos_iff.mpr (survives d hc hn u),drop d hc hm u⟩⟩

def OnePhase (L M : ℕ) (g₀ : ℝ) : Prop :=
  ∃ K v ν S X₂ X₄, FixedObservableWitnesses L M g₀ K v ν S X₂ X₄ ∧
    ∃ (Z : PositiveSpan) (A : DecompositionData) (ξ : A.space)
      (D : SystemsWithFiveBounds.LimitConstants) (T : ConfigSpace.FlatSequence),
      PositiveDrop (values L M g₀ K v) Z ∧ Excites (A.comp ξ) Z ∧
      A.IsCanonical (centredOf S) ∧ D.Valid ∧
      SystemsWithFiveBounds.HasSchwingerSequence (A.comp ξ) T ∧
      SystemsWithFiveBounds.OSAxioms D T ∧
      ModelSeams.IsNonGaussianOnSmoothQuadruple (A.comp ξ) ∧ Moving (A.comp ξ) ∧
      ∀ m : ℝ, 0 < m → FourTimes (values L M g₀ K v) m → HasMassGap (A.comp ξ) m

theorem component : FixedObservableLimit OnePhase := by
  obtain ⟨L₀,h⟩ := Excitation.su2
  refine ⟨L₀,fun L hodd hL => ?_⟩
  obtain ⟨M,δ,hside,hδ,hall,hlim⟩ := h L hodd hL
  refine ⟨M,δ,hside,hδ,hall,fun g₀ hg => ?_⟩
  obtain ⟨K,v,ν,S,X₂,X₄,hw,hs,_,_,Z,_,hpos,_,hallA⟩ := hlim g₀ hg
  refine ⟨K,v,ν,S,X₂,X₄,hw,?_⟩
  have hdrop := first_drop hw hs (Z := Z) (fun k => (hpos k).1)
  obtain ⟨_,_,_,_,_,_,_,_,_,_,_,_,_,A,D,hD,hA,hseq,hng⟩ := hw
  have := hA.isProb
  obtain ⟨ξ,hξ⟩ := hng.exists
  obtain ⟨T,hT,hos⟩ := hseq ξ
  obtain ⟨all,_,criterion⟩ := hallA A hA
  exact ⟨Z,A,ξ,D,T,hdrop,(all ξ).2.1,hA,hD,hT,hos,hξ,moving (all ξ).1 (all ξ).2.1,
    fun m hm htest => (criterion m hm).2.mp htest ξ⟩

#print axioms moving
#print axioms component
end
end Excitation
