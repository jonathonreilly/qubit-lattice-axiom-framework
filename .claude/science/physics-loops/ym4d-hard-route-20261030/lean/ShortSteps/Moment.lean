import Stripes

namespace GapChain.ShortSteps
open Wilson MeasureTheory
noncomputable section

variable {n : Sides}

theorem twelve : Fintype.card Colour = 12 := by decide +kernel

theorem total_score (β : ℝ) (U : Config n) :
    (∑ c : Colour, (1/12:ℝ) • score (12*β) tr (stripe n c) U) =
      -β*action U - (-6*β+36*β^2)*(Fintype.card (Site n) : ℝ) := by
  have h : action U = ∑ p : Plaquette n, (1 - tr p U) := by
    rw [action_eq_geometric, Fintype.sum_prod_type]
    rfl
  simp only [smul_eq_mul, ← Finset.mul_sum]
  unfold score stripe
  rw [Finset.sum_fiberwise, h, Finset.sum_sub_distrib, Finset.sum_sub_distrib,
    ← Finset.mul_sum, Finset.sum_const, Finset.sum_const, Finset.card_univ, nsmul_eq_mul,
    nsmul_eq_mul, show Fintype.card (Plaquette n) = Fintype.card (Site n) * 6 from
      (Fintype.card_prod _ _).trans (by rw [show Fintype.card Plane = 6 by decide +kernel])]
  push_cast
  ring

/-- Each stripe has an exponential moment bounded by one after the
quadratic subtraction. Combine the twelve by convexity. -/
theorem density_bound (β : ℝ) (U : Config n) :
    density β U / Real.exp ((-6*β+36*β^2)*(Fintype.card (Site n) : ℝ)) ≤
      ∑ c : Colour, (1/12:ℝ) * Real.exp (score (12*β) tr (stripe n c) U) := by
  unfold density
  rw [← Real.exp_sub, ← total_score β U]
  exact convexOn_exp.map_sum_le (w := fun _ => (1/12:ℝ))
    (p := fun c => score (12*β) tr (stripe n c) U)
    (by intros; norm_num) (by rw [Finset.sum_const, Finset.card_univ, twelve, nsmul_eq_mul]; norm_num) (fun _ _ => Set.mem_univ _)

/-- A uniform bound for the genuine Wilson integral. No assumption on
the time period or on the sign or size of the coupling is needed. -/
theorem partition_upper (β : ℝ) (hn : ∀ j : Dir, 0 < j → 2 ∣ n j ∧ 2 ≤ n j) :
    partition β n ≤ Real.exp ((-6*β+36*β^2)*(Fintype.card (Site n) : ℝ)) := by
  let f := fun (c : Colour) (U : Config n) =>
    (1/12:ℝ) * Real.exp (score (12*β) tr (stripe n c) U)
  have hi (c : Colour) : Integrable (f c) (haar n) :=
    ((continuous_score _ continuous_tr (stripe n c)).rexp.integrable_of_hasCompactSupport
      (HasCompactSupport.of_compactSpace _)).const_mul _
  let d := Real.exp ((-6*β+36*β^2)*(Fintype.card (Site n) : ℝ))
  apply (div_le_one (show 0 < d from Real.exp_pos _)).mp
  unfold partition
  rw [← integral_div]
  refine (integral_mono ((integrable_density β n).div_const d)
    (integrable_finsetSum _ (fun c _ => hi c)) (density_bound β)).trans ?_
  rw [integral_finsetSum _ (fun c _ => hi c)]
  calc
    _ ≤ ∑ _ : Colour, (1/12:ℝ) := by
      apply Finset.sum_le_sum
      intro c _
      unfold f
      rw [integral_const_mul]
      exact mul_le_of_le_one_right (by norm_num) (stripe_bound hn _ _)
    _ = 1 := by rw [Finset.sum_const, Finset.card_univ, twelve, nsmul_eq_mul]; norm_num

#print axioms twelve
#print axioms total_score
#print axioms density_bound
#print axioms partition_upper
end
end GapChain.ShortSteps
