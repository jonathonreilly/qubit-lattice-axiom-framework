import Split
import Sphere

open Filter MeasureTheory
open scoped Topology InnerProductSpace NNReal
open YangMills YangMills.Construction
open SeparatedTuples ReflectionPositivity.TupleForm ReflectionPositivity.Reconstruction
open ReflectionPositivity.LatticeScalarProduct
open HilbertSpaceBasics LimitTheorem TheStatementsProvedTogether
open GapChain TorusRedraw.Transfer TorusRedraw.Fixed Excitation

namespace Phase
noncomputable section

variable {I : Type*} [Fintype I] {F : I → PositiveSpan} {o : I} {r : ℝ} {X : PositiveSpan}

/-- The same rate is maintained when doubling the test family.
One finite placement works simultaneously for all phases and coefficients. -/
theorem branch {S : CumulantFamily} {A : DecompositionData} {C : SystemsWithFiveBounds.LimitConstants}
    {b : ∀ x, IsPosSemidef (reflectionForm (A.comp x))}
    (ha : A.IsCanonical (centredOf S)) (hr : ∀ x, HasReconstruction (A.comp x) (b x))
    (hc : ∀ x, SystemsWithFiveBounds.InverseSquareClustering C (A.comp x))
    (hX : ∀ x, ⟪vacuum (A.comp x) (b x),posClass (A.comp x) (b x) X⟫_ℂ = 0)
    (hp : ∀ x, 0 < energy (A.comp x) X 0)
    (he : ∀ x, energy (A.comp x) X 1 < r * energy (A.comp x) X 0)
    (hb : ∀ x, BlockBound (A.comp x) F o r) :
    ∀ᶠ n in atTop, ∀ x, BlockBound (A.comp x) (extendFamily F X n) (false,o) r := by
  have := ha.compact
  have := ha.metrizable
  have h₁ := stable_positive Set.univ isClosed_univ (fun _ _ _ => Set.mem_univ _)
    (fun n x => blockEnergy (A.comp x) (extendFamily F X n) 0)
    (fun n x => block_scale (hr x) _ _) (fun x z _ hz m hm y hy v hv =>
      ⟨_,split_positive (hr x) (hb x) (hp x) hz,split_limit ha hr hc hX F 0 hm hy hv⟩)
  let W := {z : Bool × I → ℂ | z (false,o) = 0}
  have hw : IsClosed W := isClosed_eq (continuous_apply _) continuous_const
  have hs' : ∀ c : ℂ, ∀ a ∈ W, c • a ∈ W := by
    intro c a ho
    change a (false,o) = 0 at ho
    change c * a (false,o) = 0
    rw [ho,mul_zero]
  let G (n) (x) (a : Bool × I → ℂ) :=
    r * blockEnergy (A.comp x) (extendFamily F X n) 0 a - blockEnergy (A.comp x) (extendFamily F X n) 1 a
  have hg (n) (x) (c : ℂ) (a) : G n x (c • a) = ‖c‖^2 * G n x a := by
    unfold G
    rw [block_scale (hr x),block_scale (hr x)]
    ring
  have h₂ := stable_positive W hw hs' G hg fun x z ho hz m hm y hy v hv =>
    ⟨_,split_drop (hr x) (hb x) (he x) ho hz,((split_limit ha hr hc hX F 0 hm hy hv).const_mul r).sub
      (split_limit ha hr hc hX F 1 hm hy hv)⟩
  filter_upwards [h₁,h₂] with n hn₁ hn₂ x
  exact ⟨fun a => hn₁ x a (Set.mem_univ _),fun a ho hz => sub_pos.mp (hn₂ x a ho hz)⟩

#print axioms branch
end
end Phase
