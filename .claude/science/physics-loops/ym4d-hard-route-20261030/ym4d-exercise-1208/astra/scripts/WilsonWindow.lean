import Formulation.FixedObservableContinuum
import YangMills.Construction.TheStatementsProvedTogether.FromHeatSumOnALatticeProof

/- Row 2355. The imported Wilson cumulant estimates and root selection are
   due to Ethan Sussman and Levent Alpoge, with Claude and Codex as authors
   of their text. This module selects the general-shape estimate and the
   nonescape law on one table. The geometry and passage to the continuum
   at a fixed physical edge are written proofs in EXERCISE.md. -/
set_option autoImplicit false
noncomputable section

namespace Row2355

open YangMills YangMills.Construction YangMills.ContinuumLimit
open FourPointCondition RenormalizationStepParameters
open Filter Set YangMills.Formulation

/-- The intermediate (nonbare) window suffices. One coefficient applies
    to both pairs and the quadruple. -/
def AdditiveAt (T : ParameterAssignment) (y : ℝ) : Prop :=
  let p := T.stepParameters y
  ∀ vt : ℝ, 0 < vt → vt ≤ 1 →
    ∃ C X : ℝ, ∀ (β : ℝ) (k : ℕ),
      (∀ j ≤ k, X ≤ (TorusLumps.couplingFlow p β j).1) →
      ∃ al : ℝ, 3 / 4 ≤ al ∧ al ≤ 5 / 4 ∧
        ∀ (K m : ℕ) (d : ℝ),
          Real.exp (Real.log (TorusLumps.couplingFlow p β k).1 ^ 3) ≤
            PeriodicLattice.torusSide p.side m / levelMesh p.side K k →
          IsLevelWindow p (TorusLumps.couplingFlow p β k).1 k
            (d / levelMesh p.side K k) 0 →
          CumulantLawsOnTorus p vt C (TorusLumps.couplingFlow p β k).1 al 0 β K m d

theorem common_calibrated_table :
    TotalDensities.HoldsAtAdmissibleParameters
      fun T y => AdditiveAt T y ∧ BranchHot.NoEscapingAtTables T y := by
  have lifted := BranchHot.onScoredTowers (Formulation.responseTable_of_family
    TheStatementsProvedTogether.fourPoint_cumulant_laws_bare)
  have hAdd : TotalDensities.HoldsAtAdmissibleParameters AdditiveAt := by
    refine lifted.mono ?_
    intro T y _ h
    rcases h with ⟨_, _, _, _, _, hLaw⟩
    intro vt hPos hOne
    obtain ⟨C, X, hCX⟩ := hLaw vt hPos hOne
    refine ⟨C, X, ?_⟩
    intro β k hk
    obtain ⟨α, _, hlo, hhi, hTorus⟩ := hCX β k hk
    exact ⟨α k, hlo, hhi, fun K m d hVol hWin => hTorus K m d 0 hVol hWin⟩
  exact hAdd.and (BranchHot.noEscapingTables_of_stageDecay Formulation.stopped_covariance_vanishes)
#print axioms common_calibrated_table

/-- The least roots lie on runs of the same table as the additive estimate. -/
theorem calibrated_roots :
    ∃ L₀ : ℕ, ∀ L : ℕ, Odd L → L₀ ≤ L →
      ∃ (T : ParameterAssignment) (y : ℝ)
        (Kr : WeightedResponses.ResponseParameters) (lam cr : ℝ),
        (T.stepParameters y).side = L ∧ RunTable T y Kr lam cr ∧
        AdditiveAt T y ∧ BranchHot.NoEscapingAtTables T y ∧
        ∀ H : ℝ, ∃ (M : ℕ+) (δ : ℝ), 8 ≤ PeriodicLattice.torusSide L M ∧ 0 < δ ∧
          ∀ᶠ K : ℕ in atTop, ∀ g₀ ∈ Ioo (0 : ℝ) δ,
            let g := renormalizedBareCoupling L M K g₀
            let β := (g ^ 2)⁻¹
            let P := TotalDensityFlow.coupling (T.stepParameters y) β K
            IsLeast {t : ℝ | 0 < t ∧ referenceResponse L M K (t ^ 2)⁻¹ = fixedPhysicalLevel g₀} g ∧
              β ∈ runDomain T y K ∧ IsTunedAt T y P K β ∧ H ≤ P := by
  obtain ⟨L₀, h⟩ := BranchHot.bare_root_with_window_data common_calibrated_table
  refine ⟨L₀, fun L hOdd hLarge => ?_⟩
  obtain ⟨T, y, Kr, lam, cr, _, _, _, _, _, _, _, hSide, _, hRun, hBoth, _, _, _, hRoots⟩ :=
    h L hOdd hLarge
  exact ⟨T, y, Kr, lam, cr, hSide, hRun, hBoth.1, hBoth.2, hRoots⟩
#print axioms calibrated_roots

/-- Periodization uses exactly the same torus cumulant as the additive law. -/
theorem periodic_cumulant {n L m K : ℕ} (β : ℝ) (f : Fin n → (Fin 4 → ℝ) → ℝ) :
    SchwingerFunctions.connectedSchwingerR4 L m K β f =
      PeriodicLattice.torusUrsellFunction L m K β (SchwingerFunctions.periodizeAll L m f) := rfl
#print axioms periodic_cumulant

/-- The inputs are the scaled positive free pair values and three bounds on
    their Wilson counterparts. The strict margin survives taking limits. -/
theorem ratio_guard {a b u v w : ℝ} (ha : 0 < a) (hb : 0 < b)
    (hu : 7 / 8 * a ≤ u) (hv : 7 / 8 * b ≤ v)
    (hw : |w| ≤ 5 / 32 * (a * b)) :
    0 < u ∧ 0 < v ∧ |w| ≤ 10 / 49 * (u * v) := by
  have hau : 0 < 7 / 8 * a := by positivity
  have hbv : 0 < 7 / 8 * b := by positivity
  have hprod := mul_le_mul hu hv hbv.le (hau.le.trans hu)
  refine ⟨hau.trans_le hu, hbv.trans_le hv, ?_⟩
  calc
    |w| ≤ 5 / 32 * (a * b) := hw
    _ = 10 / 49 * ((7 / 8 * a) * (7 / 8 * b)) := by ring
    _ ≤ 10 / 49 * (u * v) := by exact mul_le_mul_of_nonneg_left hprod (by norm_num)
#print axioms ratio_guard

end Row2355
end
