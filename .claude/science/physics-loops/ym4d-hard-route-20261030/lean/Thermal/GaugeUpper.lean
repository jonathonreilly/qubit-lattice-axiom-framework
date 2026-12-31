import Thermal.GaugeMatch

/-! An upper bound for the actual gauge integral on any even box,
uniform over the two input spatial configurations. -/

namespace GapChain.Thermal
open Wilson MeasureTheory
noncomputable section

variable {R : Box}

theorem gauge_total (β : ℝ) (u v : Slice R) (g : Gauges R) :
    (∑ c : Shade, (1/6:ℝ) • gaugeScore (6*β) (mark u v) (matching R c) g) =
      -β * temporalAction (u,gaugeAction R (v,g)) -
        (-β+3*β^2) * Fintype.card (Edge R) := by
  simp only [smul_eq_mul,← Finset.mul_sum]
  unfold gaugeScore matching
  have h : temporalAction (u,gaugeAction R (v,g)) = ∑ e, (1 - mark u v e g) := rfl
  rw [Finset.sum_fiberwise,h,Finset.sum_sub_distrib,Finset.sum_sub_distrib,
    ← Finset.mul_sum,Finset.sum_const,Finset.sum_const,Finset.card_univ,nsmul_eq_mul,nsmul_eq_mul]
  ring

theorem gauge_point (β : ℝ) (u v : Slice R) (g : Gauges R) :
    temporal β R (u,gaugeAction R (v,g)) / Real.exp ((-β+3*β^2)*Fintype.card (Edge R)) ≤
      ∑ c : Shade, (1/6:ℝ) * Real.exp (gaugeScore (6*β) (mark u v) (matching R c) g) := by
  change Real.exp (-β * temporalAction (u,gaugeAction R (v,g))) / _ ≤ _
  rw [← Real.exp_sub,← gauge_total]
  exact convexOn_exp.map_sum_le (w := fun _ => (1/6:ℝ))
    (p := fun c => gaugeScore (6*β) (mark u v) (matching R c) g)
    (by intros; norm_num) (by simp [Shade]) (fun _ _ => Set.mem_univ _)

theorem gauge_upper (β : ℝ) (hR : ∀ i, 2 ∣ spatialSides R i ∧ 2 ≤ spatialSides R i)
    (u v : Slice R) :
    (∫ g, temporal β R (u,gaugeAction R (v,g)) ∂gaugeHaar R) ≤
      Real.exp ((-β+3*β^2)*Fintype.card (Edge R)) := by
  let f := fun (c : Shade) (g : Gauges R) =>
    (1/6:ℝ) * Real.exp (gaugeScore (6*β) (mark u v) (matching R c) g)
  have hi (c : Shade) : Integrable (f c) (gaugeHaar R) :=
    ((continuous_gaugeScore _ (mark_cont u v) (matching R c)).rexp.integrable_of_hasCompactSupport
      (HasCompactSupport.of_compactSpace _)).const_mul _
  let d := Real.exp ((-β+3*β^2)*Fintype.card (Edge R))
  have ht : Integrable (fun g => temporal β R (u,gaugeAction R (v,g))) (gaugeHaar R) :=
    Continuous.integrable_of_hasCompactSupport (by fun_prop) (HasCompactSupport.of_compactSpace _)
  apply (div_le_one (show 0 < d from Real.exp_pos _)).mp
  rw [← integral_div]
  refine (integral_mono (ht.div_const d) (integrable_finsetSum _ (fun c _ => hi c))
    (gauge_point β u v)).trans ?_
  rw [integral_finsetSum _ (fun c _ => hi c)]
  calc
    _ ≤ ∑ _ : Shade, (1/6:ℝ) := by
      apply Finset.sum_le_sum
      intro c _
      unfold f
      rw [integral_const_mul]
      exact mul_le_of_le_one_right (by norm_num) (matching_bound hR u v _ c)
    _ = 1 := by simp [Shade]

theorem thermal_upper (β : ℝ) (hR : ∀ i, 2 ∣ spatialSides R i ∧ 2 ≤ spatialSides R i)
    (u v : Slice R) :
    transferKernel β R (u,v) ≤ Real.exp (3*β^2*Fintype.card (Edge R)) *
      (minor β R * (halfWeight β R u * halfWeight β R v)) := by
  have hp : 0 ≤ halfWeight β R u * halfWeight β R v :=
    mul_nonneg (Real.exp_pos _).le (Real.exp_pos _).le
  refine (mul_le_mul_of_nonneg_left (gauge_upper β hR u v) hp).trans_eq ?_
  unfold minor
  rw [← mul_assoc,← Real.exp_add,mul_comm (_ * _)]
  congr 2
  ring

#print axioms gauge_total
#print axioms gauge_point
#print axioms gauge_upper
#print axioms thermal_upper
end
end GapChain.Thermal
