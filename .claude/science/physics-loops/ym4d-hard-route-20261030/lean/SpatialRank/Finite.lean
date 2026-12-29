import Window

/-! For each fixed choice of order and lags the threshold on cutoffs
is valid for the entire unit sphere of the chosen subspace. -/

open Filter MeasureTheory Module
open scoped Topology InnerProductSpace NNReal ComplexConjugate
open YangMills YangMills.Construction
open SeparatedTuples ReflectionPositivity.TupleForm ReflectionPositivity.Reconstruction
open ReflectionPositivity.LatticeScalarProduct
open HilbertSpaceBasics LimitTheorem TheStatementsProvedTogether
open GapChain TorusRedraw.Transfer TorusRedraw.Fixed Excitation

namespace SpatialRank
noncomputable section

variable {S : CumulantFamily} {ι : Type} [Fintype ι]
    {s : ι → Site} {D d ε : ℝ} {N : ℕ} {Z : PositiveSpan}

def FiniteWindow (F : ℕ → PositiveSpan → ℕ → ℝ) (s : ι → Site) (D : ℝ)
    (N : ℕ) (Z : PositiveSpan) (ε d : ℝ) :=
  ∃ V : Submodule ℂ (Vec ι), Large ε V ∧
    ∀ n k : ℕ, k ≤ n → ∀ b : ℕ, ∀ᶠ j in atTop, ∀ z ∈ V, ‖z‖ = 1 →
      let f := diff (F j (test s D N Z z n))
      d/4 < f 1 ∧ (b:ℝ)^k * f (b*k+1) < 2 * expense N ^ k * f 1

variable {L M : ℕ} {g₀ : ℝ} {K v : ℕ → ℕ+} {ν : CutoffStates L K}
    {X₂ : TestSpaces.SepTupleOfCard 2} {X₄ : TestSpaces.SepTupleOfCard 4}

theorem uniform_lag (hw : FixedObservableWitnesses L M g₀ K v ν S X₂ X₄)
    (X : ι → PositiveSpan) (k : ℕ) (hd : 0 < d) :
    ∀ᶠ j in atTop, ∀ z : Vec ι, ‖z‖ = 1 →
      |diff (values L M g₀ K v j (mix X z)) (k+1) -
        obs (centredOf S) (mix X z) (k+1)| < d := by
  simpa only [reading,Phase.defect,zero_mul,sub_zero] using all_coefficients hw X 0 k hd

theorem finite_window (hw : FixedObservableWitnesses L M g₀ K v ν S X₂ X₄)
    (hd : 0 < d) (h : Regular (centredOf S) s D N Z ε d) :
    FiniteWindow (values L M g₀ K v) s D N Z ε d := by
  obtain ⟨V,hV,h⟩ := h
  refine ⟨V,hV,fun n k hk b => ?_⟩
  let X := array s D (iter N Z n)
  let a := (b:ℝ)^k
  let c := expense N ^ k
  have ha : 0 ≤ a := by unfold a; positivity
  have hc : 0 < c := pow_pos (constants N).1 k
  let δ := c * d / 8 / (a+1)
  have hδ : 0 < δ := by unfold δ; positivity
  have hsmall : a * δ ≤ c * d / 8 := by
    have ha' : 0 < a+1 := by positivity
    rw [show a * δ = a * (c*d/8) / (a+1) by unfold δ; ring,div_le_iff₀ ha']
    nlinarith only [mul_pos hc hd]
  filter_upwards [uniform_lag hw X 0 (show 0 < d/8 by positivity),
    uniform_lag hw X (b*k) hδ] with j hj hj'
  intro z hz hu f
  let e := energy s D N Z z (centredOf S) n
  obtain ⟨hl,hk'⟩ := h z hz hu n
  have h0 : |f 1 - e 0| < d/8 := hj z hu
  have h₁ : |f (b*k+1) - e (b*k)| < δ := hj' z hu
  have hi : d/2 ≤ e 0 := hl
  have hb : a * e (b*k) ≤ c * e 0 := (hk' k hk).2 b
  have hu' := mul_le_mul_of_nonneg_left (abs_lt.mp h₁).2.le ha
  have hl' := (abs_lt.mp h0).1
  constructor
  · linarith only [hd,hi,hl']
  · change a * f (b*k+1) < 2*c*f 1
    linarith only [hsmall,hu',hb,mul_lt_mul_of_pos_left hl' hc,
      mul_le_mul_of_nonneg_left hi hc.le,mul_pos hc hd]

#print axioms uniform_lag
#print axioms finite_window
end
end SpatialRank
