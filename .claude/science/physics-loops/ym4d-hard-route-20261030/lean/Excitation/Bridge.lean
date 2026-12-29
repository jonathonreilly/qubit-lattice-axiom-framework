import Average
import Orbit
import TorusRedraw.Fixed

open Filter MeasureTheory
open scoped Topology InnerProductSpace NNReal
open YangMills YangMills.Construction
open SeparatedTuples ReflectionPositivity.TupleForm ReflectionPositivity.Reconstruction
open HilbertSpaceBasics LimitTheorem TheStatementsProvedTogether
open GapChain TorusRedraw.Transfer TorusRedraw.Fixed

namespace Excitation
noncomputable section

variable {σ : TupleFunctional} {hp : IsPosSemidef (reflectionForm σ)}

theorem pairing (hr : HasReconstruction σ hp) (Z : PositiveSpan) (k : ℕ) :
    (σ.spanExtension (pair Z k)).re = orbit (timeShift σ hp) (posClass σ hp Z) k := by
  have hm := hr.2.2.2 Z Z ((k:ℝ≥0)+k) 0
  have hz : embedSpatial 0 = 0 := by ext i; fin_cases i <;> rfl
  rw [hr.2.2.1.2.2.2.1.map_zero, one_apply_eq_self, hz, add_zero,
    NNReal.coe_add, NNReal.coe_natCast, (dynamics hr).add, ← (dynamics hr).symm] at hm
  exact (congrArg Complex.re hm.symm).trans (inner_self_eq_norm_sq (𝕜 := ℂ) _)

theorem readout (hr : HasReconstruction σ hp) (Z : PositiveSpan) (k : ℕ) :
    obs σ Z k = orbit (timeShift σ hp) (move (timeShift σ hp) (posClass σ hp Z)) k := by
  rw [← orbit_diff (dynamics hr)]
  simp only [obs, stencil, map_add, map_sub, Complex.add_re, Complex.sub_re, pairing hr, diff, two_mul]

variable {L M : ℕ} {g₀ : ℝ} {K v : ℕ → ℕ+} {ν : CutoffStates L K}
    {S : CumulantFamily} {X₂ : TestSpaces.SepTupleOfCard 2} {X₄ : TestSpaces.SepTupleOfCard 4}

theorem readout_limit (hw : FixedObservableWitnesses L M g₀ K v ν S X₂ X₄)
    (Z : PositiveSpan) (k : ℕ) :
    Tendsto (fun j => diff (values L M g₀ K v j Z) k) atTop (𝓝 (obs (centredOf S) Z k)) := by
  refine ((Complex.continuous_re.tendsto _).comp (torus_limit hw (stencil Z k))).congr ?_
  intro j
  simp only [Function.comp_apply, stencil, pair, map_add, map_sub, Complex.add_re,
    Complex.sub_re, diff, values, Stage2.connectedValue]
  ring

/-- Only finite torus values occur. First hold the physical lag fixed
while increasing the cutoff, then use an unbounded set of lags per test. -/
def Test (C : ℕ → PositiveSpan → ℕ → ℝ) (m : ℝ) : Prop :=
  ∀ Z, ∃ B : ℝ, ∃ᶠ k in atTop, ∀ ε : ℝ, 0 < ε →
    ∃ᶠ j in atTop, diff (C j Z) k ≤ (Real.exp (-m)^2)^k * B + ε

theorem test_iff (hw : FixedObservableWitnesses L M g₀ K v ν S X₂ X₄) (m : ℝ) :
    Test (values L M g₀ K v) m ↔ ∀ Z, RareBound (obs (centredOf S) Z) (Real.exp (-m)^2) := by
  constructor
  · intro h Z
    obtain ⟨B,hB⟩ := h Z
    refine ⟨B,hB.mono fun k hk => ?_⟩
    by_contra! bad
    obtain ⟨ε,hε,hlt⟩ := exists_between (sub_pos.mpr bad)
    have hp := le_of_tendsto_of_tendsto_of_frequently (readout_limit hw Z k)
      tendsto_const_nhds (hk ε hε)
    linarith
  · intro h Z
    obtain ⟨B,hB⟩ := h Z
    refine ⟨B,hB.mono fun k hk ε hε => ?_⟩
    exact ((readout_limit hw Z k).eventually_lt_const
      (hk.trans_lt (lt_add_of_pos_right _ hε))).frequently.mono fun _ hj => hj.le

#print axioms pairing
#print axioms readout
#print axioms readout_limit
#print axioms test_iff
end
end Excitation
