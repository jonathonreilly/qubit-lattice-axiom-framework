import Mixture

open Filter MeasureTheory Module
open scoped Topology InnerProductSpace NNReal ComplexConjugate
open YangMills YangMills.Construction
open SeparatedTuples ReflectionPositivity.TupleForm ReflectionPositivity.Reconstruction
open ReflectionPositivity.LatticeScalarProduct
open HilbertSpaceBasics LimitTheorem TheStatementsProvedTogether
open GapChain TorusRedraw.Transfer TorusRedraw.Fixed Excitation

namespace SpatialRank
noncomputable section

def Typical {ι : Type} [Fintype ι] (ε δ d : ℝ) (f : Vec ι → ℝ) :=
  ∃ V : Submodule ℂ (Vec ι), Large ε V ∧ ∀ z ∈ V, ‖z‖ = 1 → |f z - d| < δ

variable {S : CumulantFamily} {A : DecompositionData} {σ : TupleFunctional}
    {L M : ℕ} {g₀ : ℝ} {K v : ℕ → ℕ+} {ν : CutoffStates L K}
    {X₂ : TestSpaces.SepTupleOfCard 2} {X₄ : TestSpaces.SepTupleOfCard 4}

/-- The spacing is uniform in the component, grid, size and age. The subspace
can depend on them. The cutoff threshold can depend on the finite array. -/
theorem arrays (hw : FixedObservableWitnesses L M g₀ K v ν S X₂ X₄)
    (hs : Rich S) (ha : A.IsCanonical (centredOf S)) (Z : PositiveSpan)
    (r : ℝ) {ε δ : ℝ} (he : 0 < ε) (hd : 0 < δ) :
    ∀ᶠ D : ℝ in atTop, ∀ (ι : Type) [Fintype ι] (s : ι → Site), Function.Injective s →
      ∀ k : ℕ, let X := array s D Z;
        (∀ x, Typical ε δ (Phase.defect (A.comp x) r Z k)
          (fun z => Phase.defect (A.comp x) r (mix X z) k)) ∧
        (∃ V : Submodule ℂ (Vec ι), Large ε V ∧
          (∀ z ∈ V, ‖z‖ = 1 → |Phase.defect (centredOf S) r (mix X z) k -
            Phase.defect (centredOf S) r Z k| < δ) ∧
          ∀ᶠ j in atTop, ∀ z ∈ V, ‖z‖ = 1 →
            |reading (values L M g₀ K v j) r (mix X z) k -
              Phase.defect (centredOf S) r Z k| < δ) := by
  obtain ⟨C,_,hc⟩ := hs.2.2
  obtain ⟨_,_,_,_,_,hp⟩ := hc 1 ⟨zero_lt_one,le_rfl⟩
  have hξ := Excitation.unique hs A ha
  have hcl (x) := (hp A ha x).clustering
  obtain ⟨R,B,hb⟩ := size_exists C r Z
  have hd' := half_pos hd
  filter_upwards [eventually_gt_atTop (0:ℝ),eventually_ge_atTop R,mesh he hd' B]
    with D hD hR hcost
  intro ι inst s hi k X
  constructor
  · intro x
    obtain ⟨_,hr,_⟩ := hξ x
    obtain ⟨V,hV,h⟩ := near_of_total hd' (phase_bound hi hb hD hR hcost hr (hcl x) k)
    refine ⟨V,hV,fun z hz hu => ?_⟩
    change |Phase.defect (A.comp x) r (mix X z) k - Phase.defect (A.comp x) r Z k| < δ
    rw [continuum]
    exact (h z hz hu).trans (half_lt_self hd)
  · obtain ⟨V,hV,h⟩ := near_of_total hd' (mixture_bound hi hb hD hR hcost ha hξ hcl k)
    have h' (z : Vec ι) (hz : z ∈ V) (hu : ‖z‖ = 1) :
        |Phase.defect (centredOf S) r (mix X z) k - Phase.defect (centredOf S) r Z k| < δ/2 := by
      rw [continuum]
      exact h z hz hu
    refine ⟨V,hV,fun z hz hu => (h' z hz hu).trans (half_lt_self hd),?_⟩
    filter_upwards [all_coefficients hw X r k hd'] with j hj
    intro z hz hu
    exact (abs_sub_le _ _ _).trans_lt ((add_lt_add (hj z hu) (h' z hz hu)).trans_eq
      (add_halves δ))

#print axioms arrays
end
end SpatialRank
