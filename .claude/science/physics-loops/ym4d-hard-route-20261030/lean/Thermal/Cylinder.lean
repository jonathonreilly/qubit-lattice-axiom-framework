import Thermal.Travel

/-! A cylinder with t+1 steps, retaining the two spatial boundary
slices. The index starts at zero for the one-step kernel. -/

namespace GapChain.Thermal
open Wilson MeasureTheory Set
noncomputable section

theorem mean_le_value {X : Type*} [TopologicalSpace X] [CompactSpace X] [Nonempty X]
    [MeasurableSpace X] [OpensMeasurableSpace X] (μ : Measure X) [IsProbabilityMeasure μ]
    {f : X → ℝ} (hc : Continuous f) : ∃ x, (∫ y, f y ∂μ) ≤ f x := by
  obtain ⟨x,_,hx⟩ := isCompact_univ.exists_isMaxOn univ_nonempty hc.continuousOn
  refine ⟨x,le_trans (integral_mono (hc.integrable_of_hasCompactSupport
    (HasCompactSupport.of_compactSpace _)) (integrable_const (f x)) (fun y => hx (mem_univ y))) ?_⟩
  simp

variable {R : Box}

def convolve (a b : C(Slice R × Slice R, ℝ)) : C(Slice R × Slice R, ℝ) :=
  Kernel.average (sliceHaar R)
    (ContinuousMap.id ((Slice R × Slice R) × Slice R))
    ⟨fun z => a (z.1.1,z.2) * b (z.2,z.1.2),by fun_prop⟩

def cylinder (β : ℝ) (R : Box) : ℕ → C(Slice R × Slice R, ℝ)
  | 0 => transferKernel β R
  | t+1 => convolve (cylinder β R t) (transferKernel β R)

theorem cylinder_succ (β : ℝ) (t : ℕ) (u v : Slice R) :
    cylinder β R (t+1) (u,v) =
      ∫ w, cylinder β R t (u,w) * transferKernel β R (w,v) ∂sliceHaar R := by
  rw [cylinder]
  rfl

theorem cylinder_pos (β : ℝ) (t : ℕ) (u v : Slice R) : 0 ≤ cylinder β R t (u,v) := by
  induction t generalizing u v with
  | zero => exact (transferKernel_pos β R _).le
  | succ t ih =>
    rw [cylinder_succ]
    exact integral_nonneg fun w => mul_nonneg (ih u w) (transferKernel_pos β R _).le

theorem cylinder_seam (β : ℝ) (t : ℕ) (b : Bits) (u v : Slice R) :
    cylinder β R t (seam R b * u,seam R b * v) = cylinder β R t (u,v) := by
  induction t generalizing u v with
  | zero => exact seam_kernel β b u v
  | succ t ih =>
    rw [cylinder_succ,cylinder_succ,← integral_mul_left_eq_self
      (fun w => cylinder β R t (seam R b * u,w) * transferKernel β R (w,seam R b * v)) (seam R b)]
    simp_rw [ih,seam_kernel]

theorem one_choice {β : ℝ} (hβ : 0 ≤ β) (u v : Slice R) :
    ∃ g : Gauges R, transferKernel β R (u,v) ≤
      Real.exp (-β * temporalAction (u,gaugeAction R (v,g))) := by
  obtain ⟨g,hg⟩ := mean_le_value (gaugeHaar R)
    (f := fun g => temporal β R (u,gaugeAction R (v,g))) (by fun_prop)
  have hh (x : Slice R) : halfWeight β R x ≤ 1 :=
    Real.exp_le_one_iff.mpr (div_nonpos_of_nonpos_of_nonneg
      (mul_nonpos_of_nonpos_of_nonneg (neg_nonpos.mpr hβ) (spatialAction_nonneg x)) (by norm_num))
  refine ⟨g,le_trans ?_ hg⟩
  exact mul_le_of_le_one_left (integral_nonneg fun _ => (Real.exp_pos _).le)
    (mul_le_one₀ (hh u) (Real.exp_pos _).le (hh v))

theorem cylinder_choice {β : ℝ} (hβ : 0 ≤ β) (t : ℕ) (u v : Slice R) :
    ∃ g : Gauges R, cylinder β R t (u,v) ≤
      Real.exp (-β * temporalAction (u,gaugeAction R (v,g)) / (t+1)) := by
  induction t generalizing u v with
  | zero => simpa only [cylinder,Nat.cast_zero,zero_add,div_one] using one_choice hβ u v
  | succ t ih =>
    obtain ⟨w,hw⟩ := mean_le_value (sliceHaar R)
      (f := fun w => cylinder β R t (u,w) * transferKernel β R (w,v)) (by fun_prop)
    obtain ⟨g,hg⟩ := ih u w
    obtain ⟨h,hh⟩ := one_choice hβ w v
    refine ⟨g*h,?_⟩
    rw [cylinder_succ,Nat.cast_succ]
    exact hw.trans ((mul_le_mul hg hh (transferKernel_pos β R _).le (Real.exp_pos _).le).trans
      (join_path (t := (t:ℝ)+1) (by positivity) hβ u w v g h))

#print axioms mean_le_value
#print axioms cylinder_succ
#print axioms cylinder_pos
#print axioms cylinder_seam
#print axioms one_choice
#print axioms cylinder_choice
end
end GapChain.Thermal
