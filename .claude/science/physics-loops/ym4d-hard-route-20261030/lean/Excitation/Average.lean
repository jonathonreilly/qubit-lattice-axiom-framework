import Rich

/-! An affine observable of a phase. The lag-independent centering terms
will cancel before integration, even when the phase means differ. -/

open Filter MeasureTheory
open YangMills YangMills.Construction
open SeparatedTuples ReflectionPositivity.TupleForm ReflectionPositivity.Reconstruction
open ReflectionPositivity.LatticeScalarProduct
open scoped Topology

namespace Excitation
noncomputable section

def pair (Z : PositiveSpan) (k : ℕ) : FormalSpan :=
  reflMulShift Z Z.val (((k:ℝ)+k) • timeBasisVec)

def stencil (Z : PositiveSpan) (k : ℕ) : FormalSpan :=
  pair Z k - (pair Z (k+1) + pair Z (k+1)) + pair Z (k+2)

def obs (σ : TupleFunctional) (Z : PositiveSpan) (k : ℕ) :=
  (σ.spanExtension (stencil Z k)).re

variable {σ : TupleFunctional} {A : DecompositionData}

theorem barycenter (h : A.IsCanonical σ) (W : FormalSpan) :
    Continuous (fun ξ => (A.comp ξ).spanExtension W) ∧
    ∫ ξ, (A.comp ξ).spanExtension W ∂A.law = σ.spanExtension W := by
  have := h.compact
  have := h.isProb
  have hg (X : SepTuple) : (∫ ξ, A.comp ξ X ∂A.law) = σ X := by
    simpa [iteratedLimitAtInfinity, iterLimitValue, shiftedJuxt] using h.integral_comp_prod X []
  have hc (X : SepTuple) : Continuous (fun ξ => W X * (A.comp ξ X : ℂ)) :=
    continuous_const.mul (Complex.continuous_ofReal.comp (h.continuous_comp X))
  simp only [TupleFunctional.spanExtension, linearExtend, Finsupp.linearCombination_apply,
    Finsupp.sum, smul_eq_mul]
  refine ⟨continuous_finsetSum _ (fun X _ => hc X), ?_⟩
  rw [integral_finsetSum _ (fun X _ =>
    (hc X).integrable_of_hasCompactSupport (HasCompactSupport.of_compactSpace _))]
  exact Finset.sum_congr rfl fun X _ => by rw [integral_const_mul, integral_complex_ofReal, hg]

theorem average (h : A.IsCanonical σ) (Z : PositiveSpan) (k : ℕ) :
    Continuous (fun ξ => obs (A.comp ξ) Z k) ∧
    ∫ ξ, obs (A.comp ξ) Z k ∂A.law = obs σ Z k := by
  have := h.compact
  have := h.isProb
  obtain ⟨hc,hi⟩ := barycenter h (stencil Z k)
  refine ⟨Complex.continuous_re.comp hc, ?_⟩
  unfold obs
  rw [← hi]
  exact integral_re (hc.integrable_of_hasCompactSupport (HasCompactSupport.of_compactSpace _))

#print axioms barycenter
#print axioms average
end
end Excitation
