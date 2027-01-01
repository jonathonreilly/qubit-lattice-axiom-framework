import ArmDegreeFloor

/-! The estimates of ChargeSlice and ChargeOutput use only
the part of the norm bound at or above the input energy.
Retain the same constants and the same averages. -/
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

include hu hx hp h in
theorem start_high (T : HermitianScalarTheory H) :
    ‖atCut T A D u x (height u 0)‖ ≤ 2^D * V * weight D j u := by
  refine (ContinuousLinearMap.le_opNorm _ _).trans ?_
  apply (mul_le_of_le_one_right (norm_nonneg _) hx.2).trans
  apply (norm_smoothed T (span_pos hu D) _ _).trans
  apply (h _ (height_gt hu 0).le).trans
  exact (mul_le_mul_of_nonneg_left (start hu j D) hp).trans_eq (by ring)

include hE hu hx hp h in
theorem change_high (n : ℕ) :
    ‖atCut T A D u x (height u (n+1)) - atCut T A D u x (height u n)‖ ≤
      Pulse.price D * V * weight D j u / (R n)^2 := by
  have g := height_gt hu n
  have d := height_le hu n
  have p := hu.trans g
  have l := span_pos hu D
  let B := A.op (height u (n+1))
  let Q := jet T (spanTime D u) B (count D) 0
  have e : atCut T A D u x (height u (n+1)) - atCut T A D u x (height u n) =
      cross E (height u n) u Q x := by
    rw [← match_cut hE hx A D p g.le d]
    change Q x - E (low (height u n)) (Q x) =
      Q (E (low u) x) - E (low (height u n)) (Q (E (low u) x))
    rw [hx.1]
  rw [e]
  refine (ContinuousLinearMap.le_opNorm _ _).trans
    ((mul_le_of_le_one_right (norm_nonneg _) hx.2).trans ?_)
  apply (smoothed_cross hE B hu.le g l (count D)).trans
  have := sub_pos.mpr g
  apply (mul_le_mul_of_nonneg_left (h _ (g.le.trans d)) (by positivity)).trans
  convert mul_le_mul_of_nonneg_left (Pulse.factor hu n j D) hp using 1 <;> ring

include hE hu hx hp h in
theorem map_high {w : H}
    (l : Tendsto (fun n => atCut T A D u x (height u n)) atTop (𝓝 w))
    (L : BddOp H) {c : ℝ} (hc : 0 ≤ c)
    (b : ∀ n y, E (low (height u n)) y = y → ‖L y‖ ≤ c * (2 * R n) * ‖y‖) :
    ‖L w‖ ≤ cost D * (c * V * weight D j u) := by
  have t := weight_pos hu j D
  have p := price_pos D
  let z := fun n => atCut T A D u x (height u n)
  have m : ∀ n, E (low (height u n)) (z n) = z n := same_cut hE hu hx A D
  apply le_of_tendsto (((L.continuous.tendsto w).comp l).norm)
  apply Eventually.of_forall
  refine series (z := fun n => L (z n)) (by positivity) ?_ ?_
  · apply (b 0 _ (m _)).trans
    rw [R,pow_zero,mul_one]
    exact (mul_le_mul_of_nonneg_left (start_high hu hx hp h T) (by positivity)).trans_eq
      (by ring)
  · intro n
    rw [← map_sub]
    have g : E (low (height u (n+1))) (z n) = z n := by
      rw [← m n,nested hE (height_le hu n)]
    apply (b (n+1) _ (by rw [map_sub,m,g])).trans
    have r := R_pos (n+1)
    refine (mul_le_mul_of_nonneg_left (change_high hE hu hx hp h n) (by positivity)).trans_eq ?_
    rw [R_succ]
    have := R_pos n
    field_simp
    ring

#print axioms start_high
#print axioms change_high
#print axioms map_high
end StressCharge.Preparation.Reserve
