import Thermal.LiftTail

namespace GapChain.Thermal
open Wilson MeasureTheory
noncomputable section

variable {N : Sides} {β : ℝ} {k : ℕ}

theorem value_cont (p : Site N × Plane) : Continuous (fun U => plaquetteValue U p) :=
  continuous_faceTrace (p.1,⟨p.2.val,p.2.property.ne⟩)

theorem value_bound (U : Config N) (p : Site N × Plane) : |plaquetteValue U p| ≤ 1 := by
  unfold plaquetteValue
  refine abs_le.mpr ⟨?_,halfTrace_le_one _⟩
  have h := halfTrace_le_one (centerMinus * transport U p.1 p.2.val.1 p.2.val.2)
  rw [halfTrace_centerMinus] at h
  linarith only [h]

theorem lift_diff_bound (p : Site N × Plane) (c : BitLink N) (U : Config N) :
    |liftDiff p c U| ≤ 2 :=
  (abs_sub _ _).trans (by linarith only [value_bound U p,value_bound (liftBy c U) p])

theorem lift_pair_integrable (β : ℝ) (c : BitLink N) : Integrable (liftPair β c) (haar N) :=
  (lift_pair_cont β c).integrable_of_hasCompactSupport (HasCompactSupport.of_compactSpace _)

theorem flip_loss_integral {X : Type} [MeasurableSpace X] {μ : Measure X} {G : Set X}
    {w : X → ℝ} (hg : MeasurableSet G) (hi : Integrable w μ) (hw : ∀ x, 0 ≤ w x)
    {f : X → X} (hf : Measurable f) (he : ∀ g : X → ℝ, (∫ x, g (f x) ∂μ) = ∫ x, g x ∂μ)
    (hs : ∀ x, w (f x) = w x) (h : ∀ x ∈ G, f x ∉ G) :
    (∫ x, w x ∂μ) ≤ 2 * ∫ x in Gᶜ, w x ∂μ := by
  have ha : (∫ x in G, w x ∂μ) = ∫ x in f ⁻¹' G, w x ∂μ := by
    rw [← integral_indicator hg,← integral_indicator (hg.preimage hf),← he (G.indicator w)]
    refine integral_congr_ae (ae_of_all _ fun x => ?_)
    by_cases hx : f x ∈ G
    · exact (Set.indicator_of_mem hx _).trans
        ((hs x).trans (Set.indicator_of_mem (show x ∈ f ⁻¹' G from hx) w).symm)
    exact (Set.indicator_of_notMem hx _).trans
      (Set.indicator_of_notMem (show x ∉ f ⁻¹' G from hx) w).symm
  have hb : (∫ x in f ⁻¹' G, w x ∂μ) ≤ ∫ x in Gᶜ, w x ∂μ :=
    setIntegral_mono_set hi.integrableOn (ae_of_all _ hw)
      (ae_of_all _ (fun x hx hG => h x hG hx))
  linarith only [ha,hb,integral_add_compl hg hi]

theorem lift_long_bound {p : Site N × Plane} (hb : 64 ≤ β) {c : BitLink N} (hc : longFlux k p c) :
    (∫ U, liftPair β c U ∂haar N) ≤
      2 * ∫ U in (liftRegion β k p)ᶜ, liftPair β c U ∂haar N :=
  flip_loss_integral (patchRegion_measurable _ _ _ _) (lift_pair_integrable β c)
    (fun U => (lift_pair_pos β c U).le) (lift_cont c).measurable (lift_integral c)
    (lift_pair_swap β c) (fun _ => lift_disjoint hb hc)

theorem lift_cost_bound (hb : 64 ≤ β) {p q : Site N × Plane}
    (hn : ∀ i, k ≤ N i) (h : separatedFaces k p q) (c : BitLink N) :
    |liftCost β p q c| ≤ 8 * ∫ U in (liftRegion β k p)ᶜ, liftPair β c U ∂haar N := by
  by_cases hc : longFlux k p c
  · have hd (r : Site N × Plane) : Continuous (liftDiff r c) :=
      (value_cont r).sub ((value_cont r).comp (lift_cont c))
    have hi := ((lift_pair_cont β c).mul ((hd p).mul (hd q))).integrable_of_hasCompactSupport
      (μ := haar N) (HasCompactSupport.of_compactSpace _)
    have he : |liftCost β p q c| ≤ 4 * ∫ U, liftPair β c U ∂haar N := by
      rw [← integral_const_mul]
      refine (abs_integral_le_integral_abs).trans
        (integral_mono hi.abs ((lift_pair_integrable β c).const_mul 4) ?_)
      intro U
      dsimp only
      rw [abs_mul,abs_of_pos (lift_pair_pos _ _ _),abs_mul,mul_comm 4]
      exact mul_le_mul_of_nonneg_left ((mul_le_mul (lift_diff_bound p c U)
        (lift_diff_bound q c U) (abs_nonneg _) (by norm_num)).trans_eq (by norm_num))
        (lift_pair_pos _ _ _).le
    linarith only [he,lift_long_bound hb hc]
  rw [lift_short_zero hn h hc,abs_zero]
  exact mul_nonneg (by norm_num) (integral_nonneg fun _ => (lift_pair_pos _ _ _).le)

theorem lift_sum_bound (hb : 64 ≤ β) {p q : Site N × Plane}
    (hn : ∀ i, k ≤ N i) (h : separatedFaces k p q)
    (hN : ∀ i j : Dir, i ≠ j → canReflect N i ∨ canReflect N j) :
    |∑ c, liftCost β p q c| ≤ 16 *
      Real.exp (-(β*k/4)) * partition β N := by
  refine (Finset.abs_sum_le_sum_abs _ _).trans
    ((Finset.sum_le_sum (fun c _ => lift_cost_bound hb hn h c)).trans ?_)
  rw [← Finset.mul_sum,← integral_finsetSum _ (fun c _ =>
    (lift_pair_integrable β c).integrableOn)]
  simp only [lift_pair_sum]
  linarith only [lift_loss_mass hb k p hN]

#print axioms value_cont
#print axioms value_bound
#print axioms lift_diff_bound
#print axioms lift_pair_integrable
#print axioms flip_loss_integral
#print axioms lift_long_bound
#print axioms lift_cost_bound
#print axioms lift_sum_bound
end
end GapChain.Thermal
