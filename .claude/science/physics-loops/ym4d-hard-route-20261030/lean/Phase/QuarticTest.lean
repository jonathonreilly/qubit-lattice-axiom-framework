import Homogeneous
import FiniteBand

open Filter MeasureTheory
open scoped Topology InnerProductSpace NNReal
open YangMills YangMills.Construction
open SeparatedTuples ReflectionPositivity.TupleForm ReflectionPositivity.Reconstruction
open ReflectionPositivity.LatticeScalarProduct
open HilbertSpaceBasics LimitTheorem TheStatementsProvedTogether
open GapChain TorusRedraw.Transfer TorusRedraw.Fixed Excitation

namespace Phase
noncomputable section

variable {L M : ℕ} {g₀ : ℝ} {K v : ℕ → ℕ+} {ν : CutoffStates L K}
    {S : CumulantFamily} {X₂ : TestSpaces.SepTupleOfCard 2} {X₄ : TestSpaces.SepTupleOfCard 4}
    {A : DecompositionData} {B δ : ℝ}

/-- All three readings are taken at the same finite Wilson cutoff.
No division by a potentially zero or negative reading. -/
def quarticAt (L M : ℕ) (g₀ : ℝ) (K v : ℕ → ℕ+) (P : Placement) (B δ : ℝ) (Z : PositiveSpan) :=
  ∀ k, ∀ ε : ℝ, 0 < ε → ∃ᶠ j in atTop,
    let σ := torus L M g₀ K v j; -ε ≤ quarticForm B δ (σ (pair Z 0 - pair Z 1)).re (σ (stencil Z 1)).re
      (σ (pair (place P (stencil Z 0)) k)).re

def QuarticTest (L M : ℕ) (g₀ : ℝ) (K v : ℕ → ℕ+) (P : Placement) (B δ : ℝ) :=
  ∀ Z, quarticAt L M g₀ K v P B δ Z

theorem quartic_at (hw : FixedObservableWitnesses L M g₀ K v ν S X₂ X₄)
    (h : Rich S) (ha : A.IsCanonical (centredOf S)) (P : Placement) (hb : 0 < B)
    (Z : PositiveSpan) :
    quarticAt L M g₀ K v P B δ Z ↔
      0 ≤ quarticForm B δ (firstCost (centredOf S) Z) (obs (centredOf S) Z 1)
        (moments (centredOf S) (stencil Z 0) 0 2 []) := by
  unfold quarticAt
  let σ := centredOf S
  let Q := firstCost σ Z
  let u := obs σ Z 1
  let d := 2*B*Q*u - (1-(2/(B+2)+δ))*Q^2
  have he (w : ℝ) : 0 ≤ quarticForm B δ Q u w ↔ d/B^2 ≤ w := by
    rw [div_le_iff₀' (by positivity)]
    unfold quarticForm d
    constructor <;> intro h₁ <;> linarith only [h₁]
  rw [he,moment_two ha]
  unfold obs
  rw [← reflected_bounds h ha P]
  refine forall_congr' fun k => ?_
  rw [← he]
  have ht (W : FormalSpan) :
      Tendsto (fun j => (torus L M g₀ K v j W).re) atTop
        (𝓝 ((centredOf S).spanExtension W).re) :=
    (Complex.continuous_re.tendsto _).comp (torus_limit hw _)
  have hq := ht (pair Z 0 - pair Z 1)
  have hr := (((hq.pow 2).const_mul (1-(2/(B+2)+δ))).sub
    ((hq.const_mul (2*B)).mul (ht (stencil Z 1)))).add
      ((ht (pair (place P (stencil Z 0)) k)).const_mul (B^2))
  simpa only [zero_sub,quarticForm,Q,u,σ,firstCost,obs] using (limit_lower (b := 0) hr)

theorem quartic_fixed (hw : FixedObservableWitnesses L M g₀ K v ν S X₂ X₄)
    (h : Rich S) (ha : A.IsCanonical (centredOf S)) (P : Placement) (hb : 0 < B) :
    QuarticTest L M g₀ K v P B δ ↔ AtCost (centredOf S) B δ := by
  rw [← form_iff h ha hb]
  unfold QuarticTest
  exact forall_congr' fun Z => quartic_at hw h ha P hb Z

theorem quartic_iff (hw : FixedObservableWitnesses L M g₀ K v ν S X₂ X₄)
    (h : Rich S) (ha : A.IsCanonical (centredOf S)) (P : Placement) :
    (∃ B > 0, ∃ δ > 0, QuarticTest L M g₀ K v P B δ) ↔
      ∃ m > 0, 0 < A.law.real (gapEvent A m) := by
  rw [← fixed_iff h ha]
  exact exists_congr fun _ => and_congr_right fun hb =>
    exists_congr fun _ => and_congr_right fun _ => quartic_fixed hw h ha P hb

#print axioms quartic_at
#print axioms quartic_fixed
#print axioms quartic_iff
end
end Phase
