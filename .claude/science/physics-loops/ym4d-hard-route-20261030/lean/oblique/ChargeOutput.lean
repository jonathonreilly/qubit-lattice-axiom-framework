import ChargeSlice

/-! The time-averaged operator on bounded energy inputs has an actual
output in H. Both its norm and time variation admit uniform bounds. -/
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

def Output (T : HermitianScalarTheory H) (A : Layer E) (D : ℕ) (u : ℝ) (x w : H) :=
  ∀ v, u ≤ v → E (low v) w = atCut T A D u x v

variable (hu : 0 < u) (hx : InBand E u x)
  (hp : 0 ≤ V) (h : Grows A D j V)

include hE hu hx hp h in
theorem exists_output :
    ∃ w, Output T A D u x w ∧
      Tendsto (fun n => atCut T A D u x (height u n)) atTop (𝓝 w) := by
  have p := price_pos D
  have t := weight_pos hu j D
  have c : CauchySeq (fun n => atCut T A D u x (height u n)) := by
    apply cauchySeq_of_le_geometric_two (C := 2 * (price D * V * weight D j u))
    intro n
    rw [dist_comm,dist_eq_norm,mul_div_cancel_left₀ _ (by norm_num : (2:ℝ) ≠ 0)]
    apply (change_cut hE hu hx hp h n).trans
    apply div_le_div_of_nonneg_left (by positivity) (R_pos n)
    exact le_self_pow₀ (R_ge_one n) (by decide)
  obtain ⟨w,l⟩ := cauchySeq_tendsto_of_complete c
  refine ⟨w,fun v hv => ?_,l⟩
  have q := ((E (low v)).continuous.tendsto w).comp l
  apply tendsto_nhds_unique q
  apply tendsto_const_nhds.congr'
  filter_upwards [(height_limit hu).eventually (eventually_ge_atTop v)] with n hn
  exact (match_cut hE hx A D (hu.trans_le hv) hv hn).symm

omit [InnerProductSpace ℂ H] [CompleteSpace H] in
theorem series {z : ℕ → H} {B : ℝ} (p : 0 ≤ B)
    (a : ‖z 0‖ ≤ 2 * 2^D * B)
    (d : ∀ n, ‖z (n+1) - z n‖ ≤ 4 * price D * B / R n)
    (n : ℕ) : ‖z n‖ ≤ cost D * B := by
  have := price_pos D
  suffices ∀ m, ‖z m‖ + 8 * price D * B / R m ≤ cost D * B from
    (le_add_of_nonneg_right (div_nonneg (by positivity) (R_pos n).le)).trans (this n)
  intro m
  induction m with
  | zero => rw [R,pow_zero,div_one,cost]; linarith
  | succ m ih =>
    rw [R_succ,show 8 * price D * B / (2*R m) = 4 * price D * B / R m by ring]
    have r := norm_le_norm_sub_add (z (m+1)) (z m)
    rw [show 8 * price D * B / R m = 2 * (4 * price D * B / R m) by ring] at ih
    linarith [d m]

include hE hu hx hp h in
theorem output_map {w : H}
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
    exact (mul_le_mul_of_nonneg_left (first_cut hu hx hp h T) (by positivity)).trans_eq
      (by ring)
  · intro n
    rw [← map_sub]
    have g : E (low (height u (n+1))) (z n) = z n := by
      rw [← m n,nested hE (height_le hu n)]
    apply (b (n+1) _ (by rw [map_sub,m,g])).trans
    have r := R_pos (n+1)
    refine (mul_le_mul_of_nonneg_left (change_cut hE hu hx hp h n) (by positivity)).trans_eq ?_
    rw [R_succ]
    have := R_pos n
    field_simp
    ring

#print axioms exists_output
#print axioms series
#print axioms output_map
end StressCharge.Wightman.Pulse
