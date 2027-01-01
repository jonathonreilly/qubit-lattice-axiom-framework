import Thermal.TurnWindow

namespace GapChain.Thermal
open Wilson Wilson.Assembly Filter ShortSteps
noncomputable section

open YangMills YangMills.Construction SeparatedTuples LimitTheorem

variable {L M : ℕ} {g₀ : ℝ} {K v : ℕ → ℕ+} {ν : CutoffStates L K} {S : CumulantFamily}

/-- The local sum must stay positive after normalization even
though its winding remainder can be bounded by any ε > 0. -/
theorem local_floor (hL : Conventions.IsAdmissibleBlockingFactor L)
    {X₂ X₄} (hw : FixedObservableWitnesses L M g₀ K v ν S X₂ X₄)
    (hr : Excitation.Rich S) :
    ∃ D : ℝ, 0 < D ∧ ∀ δ T : ℝ, 0 < δ → ∀ᶠ j in atTop, ∀ t : ℕ, 800 ≤ period t →
      δ ≤ mesh L K j * period t → mesh L K j * ((period t:ℝ)+4) ≤ T →
      ∀ hv : (testCube t).Valid,
        Real.exp (-D*T) * Z (betaAt L M (K j) g₀) (period t) (testCube t) <
          1400 * squareSum (localOrder hv) (localOrder hv) _
            (cylinder_strict (betaAt L M (K j) g₀) (testCube t) t) := by
  obtain ⟨D,hd,hh⟩ := calibrated_squares hL hw.inputs hr
  refine ⟨D,hd,?_⟩
  intro δ T hδ
  have he : 0 < Real.exp (-D*T)/1400 := by positivity
  filter_upwards [hh,winding_negligible hL hw hδ he] with j hj hk
  intro t hn hl ht hv
  have ha : Real.exp (-D*T) ≤ slack (D*mesh L K j) (period t) :=
    Real.exp_le_exp.mpr (by linarith only [mul_le_mul_of_nonneg_left ht hd.le])
  have hz : 0 < Z (betaAt L M (K j) g₀) (period t) (testCube t) := partition_pos _ _
  linarith only [hj t hn _ _ (face_down hv) (face_down hv),(hk t hl hv).2,
    mul_le_mul_of_nonneg_right ha hz.le]

#print axioms local_floor
end
end GapChain.Thermal
