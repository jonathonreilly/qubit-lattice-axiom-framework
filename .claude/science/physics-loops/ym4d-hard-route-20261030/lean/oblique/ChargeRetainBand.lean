import ChargeResponse

/-! The time width costs only one eighth of the operator norm on
the input band. No continuity in operator norm at infinite energy
is used. -/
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

theorem near_average (T : HermitianScalarTheory H) (B : BddOp H)
    {r c : ℝ} (hr : 0 < r) (k : ℕ) (x : H)
    (h : ∀ t : ℝ, 0 ≤ t → t ≤ k*r → ‖orbit T B t x - B x‖ ≤ c) :
    ‖jet T r B k 0 x - B x‖ ≤ c := by
  have all : ∀ j : ℕ, ∀ t : ℝ, 0 ≤ t → t+j*r ≤ k*r →
      ‖orbit T (jet T r B j 0) t x - B x‖ ≤ c := by
    intro j
    induction j with
    | zero =>
      intro t ht b
      exact h t ht (by simpa using b)
    | succ j ih =>
      intro t ht b
      let U := ContinuousLinearMap.id ℝ H
      let Z := jet T r B j 0
      have e : orbit T (jet T r B (j+1) 0) t x - B x =
          r⁻¹ • ∫ u in t..t+r, (orbit T Z u x - B x) := by
        change U (orbit T (average T r Z) t x) - B x = _
        rw [column,intervalIntegral.integral_sub ((orbit_cont T Z x).intervalIntegrable _ _)
          intervalIntegrable_const,smul_sub,intervalIntegral.integral_const,
          add_sub_cancel_left,inv_smul_smul₀ hr.ne']
        rfl
      rw [e,norm_smul,norm_inv,Real.norm_of_nonneg hr.le,inv_mul_le_iff₀ hr,mul_comm]
      have a : ∀ s ∈ Set.uIoc t (t+r), ‖orbit T Z s x - B x‖ ≤ c := by
        intro s hs
        rw [Set.uIoc_of_le (by linarith)] at hs
        push_cast at b
        exact ih s (ht.trans hs.1.le) (by linarith [hs.2])
      simpa only [add_sub_cancel_left,abs_of_pos hr] using
        intervalIntegral.norm_integral_le_of_norm_le_const
          (f := fun s => orbit T Z s x - B x) a
  simpa only [orbit_apply,neg_zero,tick_zero] using all k 0 le_rfl (by simp)

include hE in
theorem near_orbit (hu : 0 < u) (hx : InBand E u x) {B : BddOp H}
    (out : E (low u) (B x) = B x) (t : ℝ) :
    ‖orbit T B t x - B x‖ ≤ 2*u*‖B‖*‖t‖ := by
  have p := (B.le_opNorm x).trans (mul_le_of_le_one_right (norm_nonneg _) hx.2)
  rw [orbit_apply]
  apply (norm_sub_le_norm_sub_add_norm_sub _ (tick T t (B x)) _).trans
  rw [← map_sub,LinearIsometryEquiv.norm_map,← map_sub]
  have r := (movement hE hu.le hx.1 (-t)).trans
    (mul_le_mul_of_nonneg_right (mul_le_of_le_one_right hu.le hx.2) (norm_nonneg _))
  rw [norm_neg] at r
  have s := (movement hE hu.le out t).trans
    (mul_le_mul_of_nonneg_right (mul_le_mul_of_nonneg_left p hu.le) (norm_nonneg _))
  linarith only [s,(B.le_opNorm _).trans (mul_le_mul_of_nonneg_left r (norm_nonneg _))]

include hE in
theorem near_field (hu : 0 < u) (hx : InBand E u x)
    (F : Corners E) (i : Fin 3) (D : ℕ) :
    ‖atCut T (component F i) D u x u - F.field u i x‖ ≤ F.N u / 8 := by
  have out : E (low u) (F.field u i x) = F.field u i x := by
    simpa only [hx.1] using (F.compress u u hu le_rfl i x).symm
  apply near_average T _ (span_pos hu D) (count D) x
  intro t ht b
  apply (near_orbit hE hu hx out t).trans
  rw [Real.norm_of_nonneg ht]
  have q : ‖F.field u i‖ ≤ F.N u := norm_le_pi_norm _ _
  have hn := (norm_nonneg _).trans q
  apply (mul_le_mul (mul_le_mul_of_nonneg_left q (by positivity)) b ht (by positivity)).trans_eq
  have := count_pos D
  unfold spanTime
  field_simp
  ring

#print axioms near_average
#print axioms near_orbit
#print axioms near_field
end StressCharge.Wightman.Pulse
