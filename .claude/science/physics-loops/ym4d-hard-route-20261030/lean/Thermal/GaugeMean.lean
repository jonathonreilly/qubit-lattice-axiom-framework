import Thermal.Minorant

/-! Average only the temporal links, leaving both spatial slices fixed.
Removing the spatial factors on both sides avoids a loss in the exponent. -/

namespace GapChain.Thermal
open MeasureTheory Wilson
noncomputable section

theorem gauge_mean {R : Box} (hR : R.Valid) (u v : Slice R) (e : Edge R) :
    (∫ g : Gauges R, halfTrace (gaugeAction R (v,g) e * (u e)⁻¹) ∂gaugeHaar R) = 0 := by
  classical
  obtain ⟨x,i⟩ := e
  have hn : 2 ≤ spatialSides R i := by
    obtain ⟨hx,hy,hz⟩ := hR
    fin_cases i <;> simp [spatialSides] <;> omega
  have moved : spatialStep x i ≠ x := by
    intro h
    have hr : finRotate (spatialSides R i) (x i) = x i := by
      simpa [spatialStep] using congrFun h i
    let : NeZero (spatialSides R i) := ⟨by omega⟩
    rw [finRotate_apply] at hr
    have hv := congrArg Fin.val (show (1 : Fin (spatialSides R i)) = 0 from add_eq_left.mp hr)
    change 1 % spatialSides R i = 0 at hv
    rw [Nat.mod_eq_of_lt hn] at hv
    contradiction
  let flip : Gauges R := fun y => if y = x then centerMinus else 1
  apply integral_eq_zero_of_mul_left_eq_neg (g := flip)
  intro g
  simp [gaugeAction,flip,Pi.mul_apply,moved,mul_assoc,halfTrace_centerMinus]

def minor (β : ℝ) (R : Box) := Real.exp (-β * Fintype.card (Edge R))

attribute [local fun_prop] continuous_halfTrace

theorem gauge_jensen (β : ℝ) {R : Box} (hR : R.Valid) (u v : Slice R) :
    minor β R ≤ ∫ g, temporal β R (u,gaugeAction R (v,g)) ∂gaugeHaar R := by
  let A (g : Gauges R) := temporalAction (u,gaugeAction R (v,g))
  have hi (e : Edge R) :
      Integrable (fun g : Gauges R => halfTrace (gaugeAction R (v,g) e * (u e)⁻¹)) (gaugeHaar R) :=
    Continuous.integrable_of_hasCompactSupport
      (by fun_prop) (HasCompactSupport.of_compactSpace _)
  have hm (e : Edge R) : (∫ g : Gauges R,
      1 - halfTrace (gaugeAction R (v,g) e * (u e)⁻¹) ∂gaugeHaar R) = 1 := by
    rw [integral_sub (integrable_const _) (hi e),gauge_mean hR]
    simp
  have he : (∫ g, A g ∂gaugeHaar R) = (Fintype.card (Edge R):ℝ) := by
    unfold A temporalAction
    rw [integral_finsetSum Finset.univ
      (f := fun (e : Edge R) (g : Gauges R) => 1 - halfTrace (gaugeAction R (v,g) e * (u e)⁻¹))
      (fun e _ => (integrable_const _).sub (hi e))]
    simp only [hm, Finset.sum_const, Finset.card_univ, nsmul_eq_mul, mul_one]
  have hc : Continuous (fun g => -β * A g) := by
    unfold A temporalAction
    fun_prop
  have ht := convexOn_exp.map_integral_le (μ := gaugeHaar R) (f := fun g => -β * A g)
    Real.continuous_exp.continuousOn isClosed_univ (Filter.Eventually.of_forall (fun _ => trivial))
    (hc.integrable_of_hasCompactSupport (HasCompactSupport.of_compactSpace _))
    (hc.rexp.integrable_of_hasCompactSupport (HasCompactSupport.of_compactSpace _))
  rw [integral_const_mul,he] at ht
  exact ht

theorem gauge_bounds {β : ℝ} (hβ : 0 < β) {R : Box} (hR : R.Valid) (u v : Slice R) :
    minor β R * (halfWeight β R u * halfWeight β R v) ≤ transferKernel β R (u,v) ∧
    transferKernel β R (u,v) ≤ halfWeight β R u * halfWeight β R v := by
  have hp : 0 ≤ halfWeight β R u * halfWeight β R v :=
    mul_nonneg (Real.exp_pos _).le (Real.exp_pos _).le
  have hi : (∫ g, temporal β R (u,gaugeAction R (v,g)) ∂gaugeHaar R) ≤ 1 := by
    calc
      _ ≤ ∫ _ : Gauges R, (1 : ℝ) ∂gaugeHaar R := by
        apply integral_mono
          (Continuous.integrable_of_hasCompactSupport (by fun_prop) (HasCompactSupport.of_compactSpace _))
          (integrable_const _)
        intro g
        exact Real.exp_le_one_iff.mpr (mul_nonpos_of_nonpos_of_nonneg (neg_nonpos.mpr hβ.le)
          (Finset.sum_nonneg fun _ _ => sub_nonneg.mpr (halfTrace_le_one _)))
      _ = _ := by simp
  rw [mul_comm (minor β R)]
  exact ⟨mul_le_mul_of_nonneg_left (gauge_jensen β hR u v) hp,mul_le_of_le_one_right hp hi⟩

#print axioms gauge_mean
#print axioms gauge_jensen
#print axioms gauge_bounds
end
end GapChain.Thermal
