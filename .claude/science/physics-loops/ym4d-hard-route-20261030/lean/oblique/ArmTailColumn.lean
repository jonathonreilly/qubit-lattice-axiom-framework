import ArmTailMap

/-! Use the global polynomial bound to obtain the output.
Control its size and time variation by high energies alone. -/
noncomputable section
open Filter Topology MeasureTheory
open scoped InnerProductSpace
open YangMills.Construction MinkowskiSpace WightmanTheory ProjectionMeasures
  PVMCalculus OneLoopNotation
namespace StressCharge.Preparation.Reserve
open StressCharge.Wightman
local notation "cut" => StressCharge.band

variable {H : Type} [NormedAddCommGroup H] [InnerProductSpace ℂ H] [CompleteSpace H]
variable {T : HermitianScalarTheory H} {E : FourBorelSet → BddOp H}
  (hE : T.IsEnergyMomentumMeasure E) {F : Corners E} {D P j : ℕ} {C V : ℝ}

open StressCharge.Wightman.Pulse
variable {a b c : ℝ}

variable {u : ℝ} {x : H} {A : Layer E} (hu : 0 < u) (hx : InBand E u x)
  (hp : 0 ≤ V) (h : ∀ v, u ≤ v → ‖A.op v‖ ≤ V * weight D j v)
  {W : ℝ} (full : 0 ≤ W ∧ Grows A D 0 W)

include hE hu hx hp h full in
theorem slow_high :
    ∃ w, Output T A D u x w ∧ SlowAt T w (cost D * V * weight D j u * u) := by
  obtain ⟨w,o,l⟩ := exists_output hE hu hx full.1 full.2
  refine ⟨w,o,fun t => ?_⟩
  let L : BddOp H := ((tick T t).toContinuousLinearEquiv : H →L[ℂ] H) -
    ContinuousLinearMap.id ℂ H
  have b : ∀ n y, E (low (height u n)) y = y → ‖L y‖ ≤ (u * ‖t‖) * (2 * R n) * ‖y‖ := by
    intro n y hy
    exact (movement hE (hu.trans (height_gt hu n)).le hy t).trans_eq (by unfold height; ring)
  exact (map_high hE hu hx hp h l L (by positivity) b).trans_eq (by ring)

include hE hu hx hp h full in
theorem norm_high :
    ∃ w, Output T A D u x w ∧ ‖w‖ ≤ cost D * V * weight D j u := by
  obtain ⟨w,o,l⟩ := exists_output hE hu hx full.1 full.2
  refine ⟨w,o,?_⟩
  have b : ∀ n y, E (low (height u n)) y = y →
      ‖ContinuousLinearMap.id ℂ H y‖ ≤ (1:ℝ) * (2 * R n) * ‖y‖ := by
    intro n y _
    exact le_mul_of_one_le_left (norm_nonneg y) (by linarith [R_ge_one n])
  exact (map_high hE hu hx hp h l _ zero_le_one b).trans_eq (by ring)


include hE hu hp full in
theorem vacuum_high (q : ∀ v, u ≤ v → ‖A.op v T.vacuum‖ ≤ V * weight D j v) :
    ∃ w, Output T A D u T.vacuum w ∧ ‖w‖ ≤ cost D * V * weight D j u := by
  have m (v : ℝ) : ‖(vacuumLayer hE A).op v‖ ≤ ‖A.op v T.vacuum‖ := by
    apply ContinuousLinearMap.opNorm_le_bound _ (norm_nonneg _)
    intro y
    change ‖⟪T.vacuum,y⟫_ℂ • A.op v T.vacuum‖ ≤ _
    rw [norm_smul,mul_comm]
    apply mul_le_mul_of_nonneg_left _ (norm_nonneg _)
    simpa only [T.norm_vacuum,one_mul] using norm_inner_le_norm (𝕜 := ℂ) T.vacuum y
  have a : Grows (vacuumLayer hE A) D 0 W := by
    intro v hv
    apply (m v).trans
    apply ((A.op v).le_opNorm _).trans
    rw [T.norm_vacuum,mul_one]
    exact full.2 v hv
  obtain ⟨w,o,b⟩ := norm_high hE hu ⟨vacuum_low hE hu,T.norm_vacuum.le⟩ hp
    (fun v hv => (m v).trans (q v hv)) (W:=W) ⟨full.1,a⟩
  exact ⟨w,fun v hv => (o v hv).trans (same_vacuum T _ _ _),b⟩

#print axioms slow_high
#print axioms norm_high
#print axioms vacuum_high
end StressCharge.Preparation.Reserve
