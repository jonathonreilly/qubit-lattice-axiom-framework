import ChargeOutput

/-! Two applications of the vector estimates. Use the vacuum column
as a rank-one operator to retain the smaller vacuum majorant. -/
noncomputable section
open Filter Topology Matrix MeasureTheory
open scoped InnerProductSpace
open YangMills.Construction MinkowskiSpace WightmanTheory ProjectionMeasures
  PVMCalculus OneLoopNotation
namespace StressCharge.Wightman.Pulse

variable {H : Type} [NormedAddCommGroup H] [InnerProductSpace ℂ H] [CompleteSpace H]
variable {T : HermitianScalarTheory H} {E : FourBorelSet → BddOp H}
  (hE : T.IsEnergyMomentumMeasure E) {F : Corners E} {A : Layer E}
  {u V : ℝ} {x : H} {j D : ℕ}

variable (hu : 0 < u) (hx : InBand E u x) (hp : 0 ≤ V) (h : Grows A D j V)

def SlowAt (T : HermitianScalarTheory H) (w : H) (a : ℝ) :=
  ∀ t : ℝ, ‖tick T t w - w‖ ≤ a * ‖t‖

include hE in
theorem movement {a : ℝ} (ha : 0 ≤ a) {y : H} (hy : E (low a) y = y) (t : ℝ) :
    ‖tick T t y - y‖ ≤ a * ‖y‖ * ‖t‖ := by
  by_cases ht : t = 0
  · simp [ht,tick_zero]
  exact (div_le_iff₀ (norm_pos_iff.mpr ht)).mp (slow hE ha hy ht)

include hE hu hx hp h in
theorem slow_output :
    ∃ w, Output T A D u x w ∧ SlowAt T w (cost D * V * weight D j u * u) := by
  obtain ⟨w,o,l⟩ := exists_output hE hu hx hp h
  refine ⟨w,o,fun t => ?_⟩
  let L : BddOp H := ((tick T t).toContinuousLinearEquiv : H →L[ℂ] H) -
    ContinuousLinearMap.id ℂ H
  have b : ∀ n y, E (low (height u n)) y = y → ‖L y‖ ≤ (u * ‖t‖) * (2 * R n) * ‖y‖ := by
    intro n y hy
    exact (movement hE (hu.trans (height_gt hu n)).le hy t).trans_eq (by unfold height; ring)
  exact (output_map hE hu hx hp h l L (by positivity) b).trans_eq (by ring)

include hE hu hx hp h in
theorem norm_output :
    ∃ w, Output T A D u x w ∧ ‖w‖ ≤ cost D * V * weight D j u := by
  obtain ⟨w,o,l⟩ := exists_output hE hu hx hp h
  refine ⟨w,o,?_⟩
  have b : ∀ n y, E (low (height u n)) y = y →
      ‖ContinuousLinearMap.id ℂ H y‖ ≤ (1:ℝ) * (2 * R n) * ‖y‖ := by
    intro n y _
    exact le_mul_of_one_le_left (norm_nonneg y) (by linarith [R_ge_one n])
  exact (output_map hE hu hx hp h l _ zero_le_one b).trans_eq (by ring)

def columnOp (T : HermitianScalarTheory H) (B : BddOp H) : BddOp H :=
  (innerSL ℂ T.vacuum).smulRight (B T.vacuum)

def vacuumLayer (hE : T.IsEnergyMomentumMeasure E) (A : Layer E) : Layer E where
  op v := columnOp T (A.op v)
  coherent v w hv hw y _ := by
    change ⟪T.vacuum,y⟫_ℂ • A.op v T.vacuum = E (low v) (⟪T.vacuum,y⟫_ℂ • A.op w T.vacuum)
    rw [map_smul,A.coherent v w hv hw _ (vacuum_low hE hv)]

theorem same_vacuum (T : HermitianScalarTheory H) (B : BddOp H) (r : ℝ) (k : ℕ) :
    jet T r (columnOp T B) k 0 T.vacuum = jet T r B k 0 T.vacuum := by
  induction k with
  | zero =>
    change ⟪T.vacuum,T.vacuum⟫_ℂ • B T.vacuum = _
    simp [inner_self_eq_norm_sq_to_K,T.norm_vacuum,jet]
  | succ k ih =>
    simp only [jet,average,_root_.smul_apply,total_apply,orbit_apply,
      show ∀ t, tick T t T.vacuum = T.vacuum from fun _ => T.rep_vacuum _,ih]

include hE hu hp in
theorem vacuum_output (q : ∀ v, 0 < v → ‖A.op v T.vacuum‖ ≤ V * weight D j v) :
    ∃ w, Output T A D u T.vacuum w ∧ ‖w‖ ≤ cost D * V * weight D j u := by
  have m : Grows (vacuumLayer hE A) D j V := by
    intro v hv
    apply ContinuousLinearMap.opNorm_le_bound _ ((norm_nonneg _).trans (q v hv))
    intro y
    change ‖⟪T.vacuum,y⟫_ℂ • A.op v T.vacuum‖ ≤ _
    rw [norm_smul,mul_comm]
    apply mul_le_mul (q v hv) _ (norm_nonneg _) ((norm_nonneg _).trans (q v hv))
    simpa only [T.norm_vacuum,one_mul] using norm_inner_le_norm (𝕜 := ℂ) T.vacuum y
  obtain ⟨w,o,b⟩ := norm_output hE hu ⟨vacuum_low hE hu,T.norm_vacuum.le⟩ hp m
  exact ⟨w,fun v hv => (o v hv).trans (same_vacuum T _ _ _),b⟩

#print axioms movement
#print axioms slow_output
#print axioms norm_output
#print axioms same_vacuum
#print axioms vacuum_output
end StressCharge.Wightman.Pulse
