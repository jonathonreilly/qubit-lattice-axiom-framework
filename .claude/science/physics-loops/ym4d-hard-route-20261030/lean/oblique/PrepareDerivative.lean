import PrepareOrbit

/-! The derivative of the commutator with a line average is an endpoint
difference. Pull the moving input back before differentiating. -/
noncomputable section
open Filter Topology Matrix MeasureTheory
open scoped InnerProductSpace
open YangMills.Construction MinkowskiSpace WightmanTheory ProjectionMeasures
  PVMCalculus OneLoopNotation
namespace StressCharge.Preparation
open StressCharge.Wightman

variable {H : Type} [NormedAddCommGroup H] [InnerProductSpace ℂ H] [CompleteSpace H]
open intervalIntegral
variable (T : HermitianScalarTheory H) (d : RealVec4) (B : Op H)

theorem line_herm (h : Herm B) : Herm (line T d B) := by
  intro x y
  have u (w : H) := (along_cont T d B w).integrableOn_Icc (a := 0) (b := 1)
    (μ := volume) |>.mono_set Set.Ioc_subset_Icc_self
  rw [line_apply,line_apply,integral_of_le zero_le_one,integral_of_le zero_le_one,
    ← inner_conj_symm _ y, ← integral_inner (u x),← integral_inner (u y),
    ← integral_conj]
  exact MeasureTheory.integral_congr_ae (Eventually.of_forall fun t =>
    (inner_conj_symm _ _).trans (move_herm T B h (t • d) _ _))

theorem line_comm (C : Op H)
    (h : ∀ s ∈ Set.Icc (0:ℝ) 1, ∀ x,
      C (move T (s • d) B x) = move T (s • d) B (C x)) (x : H) :
    C (line T d B x) = line T d B (C x) := by
  rw [line_apply,line_apply,← C.intervalIntegral_comp_comm
    ((along_cont T d B x).intervalIntegrable _ _)]
  apply intervalIntegral.integral_congr
  rw [Set.uIcc_of_le zero_le_one]
  exact fun s hs => h s hs x

theorem line_slide (t : ℝ) (x : H) :
    move T (t • d) (line T d B) x = ∫ s in t..t+1, move T (s • d) B x := by
  rw [move_apply,line_apply,← (act T (t • d)).intervalIntegral_comp_comm
    ((along_cont T d B (act T (-(t • d)) x)).intervalIntegrable _ _)]
  have h (s : ℝ) : act T (t • d) (move T (s • d) B (act T (-(t • d)) x)) =
      move T ((t+s) • d) B x := by
    rw [add_smul,← move_add]
    rfl
  simp_rw [h]
  simpa only [add_zero] using integral_comp_add_left (fun s => move T (s • d) B x)
    (a := 0) (b := 1) t

theorem line_diff (x : H) :
    Tendsto (fun t : ℝ => t⁻¹ • (move T (t • d) (line T d B) x - line T d B x))
      (𝓝[≠] 0) (𝓝 ((move T d B - B) x)) := by
  have c := along_cont T d B x
  have h := c.intervalIntegrable (μ := volume)
  have e (t : ℝ) : move T (t • d) (line T d B) x - line T d B x =
      (∫ s in 1..t+1, move T (s • d) B x) - ∫ s in (0:ℝ)..t, move T (s • d) B x := by
    rw [line_slide,line_apply,← integral_interval_sub_left (h 0 (t+1)) (h 0 t),
      ← integral_interval_sub_left (h 0 (t+1)) (h 0 1)]
    abel
  have f (a : ℝ) : HasDerivAt (fun t => ∫ s in a..t, move T (s • d) B x)
      (move T (a • d) B x) a :=
    integral_hasDerivAt_right (h _ _) c.stronglyMeasurable.stronglyMeasurableAtFilter
      c.continuousAt
  have k := (hasDerivAt_iff_tendsto_slope_zero.mp (f 1)).sub
    (hasDerivAt_iff_tendsto_slope_zero.mp (f 0))
  simpa only [e,smul_sub,integral_same,sub_zero,zero_add,add_comm (1:ℝ),
    zero_smul,one_smul,move_zero,_root_.sub_apply] using k

theorem line_change (h : Herm B) (b : ‖B‖ ≤ 1) :
    Change (ray T d) (line T d B) (move T d B - B) := by
  refine ⟨line_herm T d B h,(line_norm T d B).trans b,?_,?_⟩
  · linarith [norm_sub_le (move T d B) B,move_norm T B d]
  intro x
  let A := line T d B
  let y := (move T d B - B) x
  let g := fun t : ℝ => (-t)⁻¹ • (move T ((-t) • d) A x - A x)
  have hg : Tendsto g (𝓝[>] 0) (𝓝 y) := by
    apply (line_diff T d B x).comp
    refine tendsto_nhdsWithin_iff.mpr ⟨?_,?_⟩
    · simpa using (tendsto_nhdsWithin_of_tendsto_nhds
        (s := Set.Ioi (0:ℝ)) (continuous_neg.tendsto 0))
    · filter_upwards [self_mem_nhdsWithin] with t ht
      exact neg_ne_zero.mpr (ne_of_gt ht)
  have hc : Tendsto (fun t => ray T d t y) (𝓝[>] 0) (𝓝 y) := by
    simpa only [ray,zero_smul,act_zero] using
      tendsto_nhdsWithin_of_tendsto_nhds (s := Set.Ioi (0:ℝ)) ((ray_cont T d y).tendsto 0)
  have e (t : ℝ) : ray T d t (g t) = t⁻¹ • (ray T d t (A x) - A (ray T d t x)) := by
    unfold g ray
    rw [← Complex.coe_smul,map_smul,map_sub,move_apply,neg_smul,neg_neg,← act_add,
      add_neg_cancel,act_zero,Complex.coe_smul,inv_neg,neg_smul,← smul_neg,neg_sub]
  have u : Tendsto (fun t => ray T d t (g t) - ray T d t y) (𝓝[>] 0) (𝓝 0) := by
    rw [tendsto_zero_iff_norm_tendsto_zero]
    simp_rw [← map_sub,ray,act_iso]
    simpa only [sub_self,norm_zero] using (hg.sub_const y).norm
  have w := u.add hc
  simpa only [sub_add_cancel,zero_add,e] using w

#print axioms line_herm
#print axioms line_comm
#print axioms line_diff
#print axioms line_change
end StressCharge.Preparation
