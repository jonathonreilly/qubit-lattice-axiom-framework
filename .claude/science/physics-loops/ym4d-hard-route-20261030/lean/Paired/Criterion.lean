import Least

open Filter MeasureTheory Module
open scoped Topology InnerProductSpace NNReal ComplexConjugate
open YangMills YangMills.Construction
open SeparatedTuples ReflectionPositivity.TupleForm ReflectionPositivity.Reconstruction
open ReflectionPositivity.LatticeScalarProduct
open HilbertSpaceBasics LimitTheorem TheStatementsProvedTogether
open GapChain TorusRedraw.Transfer TorusRedraw.Fixed Excitation SpatialRank

namespace Paired
noncomputable section

variable {A : DecompositionData} {S : CumulantFamily} {m : ℝ}
    {L M : ℕ} {g₀ : ℝ} {K v : ℕ → ℕ+} {ν : CutoffStates L K}
    {X₂ : TestSpaces.SepTupleOfCard 2} {X₄ : TestSpaces.SepTupleOfCard 4}

/-- Each input can select a finite geometry. The direction can be
chosen after the lag and cutoff, on that same geometry. -/
def OneDirection (F : ℕ → PositiveSpan → ℕ → ℝ) (m : ℝ) :=
  ∀ X : PositiveSpan, ∃ D : ℝ, 0 < D ∧ ∃ (I : Type) (_inst : Fintype I) (s : I → Site),
    Function.Injective s ∧ ∃ᶠ k in atTop, Upper F (array s D X) (Real.exp (-m)^2) k

theorem criterion (hw : FixedObservableWitnesses L M g₀ K v ν S X₂ X₄)
    (hs : Rich S) (ha : A.IsCanonical (centredOf S)) (hm : 0 < m) :
    OneDirection (values L M g₀ K v) m ↔ ∀ x, HasMassGap (A.comp x) m := by
  have := ha.compact
  have := ha.isProb
  have hu := Excitation.unique hs A ha
  let r := Real.exp (-m)^2
  have hr : 0 < r := by unfold r; positivity
  constructor
  · intro h x
    apply (Phase.step_iff (hu x) hm).mpr
    intro X
    obtain ⟨D,hD,I,inst,s,hi,hk⟩ := h X
    obtain ⟨z,hz,hz'⟩ := freeze hw hs ha hr hk
    have hn : z ≠ 0 := norm_ne_zero_iff.mp (by rw [hz]; exact one_ne_zero)
    obtain ⟨_,_,hb⟩ := hs.2.2
    obtain ⟨_,_,_,_,_,hc⟩ := hb 1 ⟨zero_lt_one,le_rfl⟩
    exact (stencil_iff (hu x) (hc A ha x).clustering hD hr hi hn X).mp
      (mean_phase ha hu hr hz' x) 0
  · intro h X
    let Y := array (fun _ : Unit => (0 : Site)) 1 X
    let z : Vec Unit := WithLp.toLp 2 fun _ => 1
    have hz : ‖z‖ = 1 := by
      have hsq : ‖z‖^2 = 1 := by simp [EuclideanSpace.norm_sq_eq,z]
      nlinarith only [hsq,norm_nonneg z]
    refine ⟨1,zero_lt_one,Unit,inferInstance,fun _ => 0,fun _ _ _ => Subsingleton.elim _ _,
      (Eventually.of_forall fun k => ?_).frequently⟩
    have he := pow_pos hr k
    let Z := mix Y z
    have hn (x) : Phase.defect (A.comp x) r Z k ≤ 0 := by
      obtain ⟨W,hw'⟩ := Phase.age r k Z
      rw [← hw' (A.comp x) (hu x)]
      exact (Phase.step_iff (hu x) hm).mp (h x) W
    have hi : Integrable (fun x => Phase.defect (A.comp x) r Z k) A.law :=
      (Phase.continuous_defect ha r Z k).integrable_of_hasCompactSupport (HasCompactSupport.of_compactSpace _)
    have hl : Phase.defect (centredOf S) r Z k ≤ 0 := by
      rw [← mean_defect ha]
      simpa using integral_mono hi (integrable_const (μ := A.law) (0:ℝ)) hn
    apply Eventually.frequently
    filter_upwards [all_coefficients hw Y r k he] with j hj
    refine ⟨z,hz,?_⟩
    exact ((sub_lt_iff_lt_add.mp (abs_lt.mp (hj z hz)).2).trans_le
      (add_le_of_nonpos_right hl)).le

def GridResult (L M : ℕ) (g₀ : ℝ) : Prop :=
  ∃ K v ν S X₂ X₄, FixedObservableWitnesses L M g₀ K v ν S X₂ X₄ ∧ Rich S ∧
    (∃ A : DecompositionData, A.IsCanonical (centredOf S)) ∧
    ∀ A : DecompositionData, A.IsCanonical (centredOf S) →
      ∃ q, Phase.Best A q ∧
        ((∃ m : ℝ, 0 < m ∧ ∃ x, HasMassGap (A.comp x) m) ↔ q < 1) ∧
        (∀ r : ℝ, 0 < r → r < q → Grid A (values L M g₀ K v) r) ∧
        (∀ m : ℝ, 0 < m → (OneDirection (values L M g₀ K v) m ↔
          ∀ x, HasMassGap (A.comp x) m))

theorem su2_grid : FixedObservableLimit GridResult := by
  obtain ⟨L₀,h⟩ := SpatialRank.su2
  refine ⟨L₀,fun L hodd hL => ?_⟩
  obtain ⟨M,δ,hside,hδ,hall,hlim⟩ := h L hodd hL
  refine ⟨M,δ,hside,hδ,hall,fun g₀ hg => ?_⟩
  obtain ⟨K,v,ν,S,X₂,X₄,hw,hs,hA,hx⟩ := hlim g₀ hg
  refine ⟨K,v,ν,S,X₂,X₄,hw,hs,hA,fun A ha => ?_⟩
  obtain ⟨q,hq,hgap,_⟩ := hx A ha
  exact ⟨q,hq,hgap,fun _ => grid hw hs ha hq,fun _ => criterion hw hs ha⟩

#print axioms criterion
#print axioms su2_grid
end
end Paired
