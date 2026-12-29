import AllCoefficients
import Omission
import QuarticTest

open Filter MeasureTheory
open scoped Topology InnerProductSpace NNReal
open YangMills YangMills.Construction
open SeparatedTuples ReflectionPositivity.TupleForm ReflectionPositivity.Reconstruction
open ReflectionPositivity.LatticeScalarProduct
open HilbertSpaceBasics LimitTheorem TheStatementsProvedTogether
open GapChain TorusRedraw.Transfer TorusRedraw.Fixed Excitation

namespace Phase
noncomputable section

def ProductTests (L M : ℕ) (g₀ : ℝ) : Prop :=
  ∃ K v ν S X₂ X₄, FixedObservableWitnesses L M g₀ K v ν S X₂ X₄ ∧ Rich S ∧
    ∀ A : DecompositionData, A.IsCanonical (centredOf S) →
    ∃ (X : PositiveSpan) (a : ℕ → ℕ) (r B δ : ℝ),
      StrictMono a ∧ (∀ n, FitsAt (tower X a n) X (a n)) ∧ 0 < r ∧ r < 1 ∧ 0 < B ∧ 0 < δ ∧
      ∀ n, (∀ x, BlockBound (A.comp x) (tower X a n) (blank n) r ∧
        ComparableAt (A.comp x) X 0 (degree n) (tower X a n) ∧
        ComparableAt (A.comp x) X 1 (degree n) (tower X a n) ∧
        0 < energy (A.comp x) X 0 ∧
        (∀ p, HasReconstruction (A.comp x) p → ∀ z : Slot n → ℂ,
          energy (A.comp x) X 0 ≤ 2 *
            ‖posClass (A.comp x) p (times (space (a 0)) emptyTest X) -
              posClass (A.comp x) p (mixTest (tower X (omitFirst a) n) z)‖^2) ∧
        ∀ (z : Slot n → ℂ) (k : ℕ), (∀ i, z i ≠ 0 → k ≤ degree n i) →
          blockEnergy (A.comp x) (tower X a n) 1 z ≤
            4*r^k * blockEnergy (A.comp x) (tower X a n) 0 z) ∧
      ∀ z : Slot n → ℂ,
        1-r^2 ≤ loss (centredOf S) (mixTest (tower X a n) z) ∧
        ∀ P : Placement, quarticAt L M g₀ K v P B δ (mixTest (tower X a n) z)

/-- A strict margin independent of the number of factors.
Tests here are limited to one sequence of separated positions. -/
theorem su2_products : FixedObservableLimit ProductTests := by
  obtain ⟨L₀,h⟩ := Excitation.su2
  refine ⟨L₀,fun L hodd hL => ?_⟩
  obtain ⟨M,δ,hside,hδ,hall,hlim⟩ := h L hodd hL
  refine ⟨M,δ,hside,hδ,hall,fun g₀ hg => ?_⟩
  obtain ⟨K,v,ν,S,X₂,X₄,hw,hs,_⟩ := hlim g₀ hg
  refine ⟨K,v,ν,S,X₂,X₄,hw,hs,fun A ha => ?_⟩
  obtain ⟨X,r,hr,hu,a,hmono,hfit,hb⟩ := common_products hs ha
  let b := 1-r^2
  have hp : 0 < b := sub_pos.mpr (pow_lt_one₀ hr.le hu (by decide : 2 ≠ 0))
  have hl : 2/(4/b+2) ≤ b/2 :=
    (div_le_iff₀ (by positivity)).mpr (by linarith only [div_mul_cancel₀ (4:ℝ) hp.ne',hp])
  refine ⟨X,a,r,4/b,b/2,hmono,hfit,hr,hu,by positivity,half_pos hp,fun n => ⟨?_,?_⟩⟩
  · intro x
    obtain ⟨_,hw',_⟩ := Excitation.unique hs A ha x
    obtain ⟨hg,h₀,h₁,hpos,he⟩ := hb n x
    exact ⟨hg,h₀,h₁,hpos,fun _ hrec =>
      omitted_distance hrec (fun j => (hb j x).2.1) n,fun z _ => degree_bound hw' h₀ h₁ hr.le hu.le he.le z⟩
  have hf := loss_all hs ha hu.le (fun x => (hb n x).1) (blank_test X a n)
  intro z
  refine ⟨hf z,fun P => (quartic_at hw hs ha P (by positivity) _).mpr ?_⟩
  apply form_at hs ha (by positivity)
  intro t _
  have he : (t:ℂ) • mixTest (tower X a n) z = mixTest (tower X a n) ((t:ℂ) • z) := by
    simp only [mixTest,Pi.smul_apply,smul_eq_mul,mul_smul,Finset.smul_sum]
  rw [he]
  exact le_trans (show 2/(4/b+2)+b/2 ≤ b by linarith only [hl]) (hf _)

#print axioms su2_products
end
end Phase
