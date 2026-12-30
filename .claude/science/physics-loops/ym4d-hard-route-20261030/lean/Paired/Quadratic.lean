import Heat

open Filter MeasureTheory Module
open scoped Topology InnerProductSpace NNReal ComplexConjugate
open YangMills YangMills.Construction
open SeparatedTuples ReflectionPositivity.TupleForm ReflectionPositivity.Reconstruction
open ReflectionPositivity.LatticeScalarProduct
open HilbertSpaceBasics LimitTheorem TheStatementsProvedTogether
open GapChain TorusRedraw.Transfer TorusRedraw.Fixed Excitation SpatialRank

namespace Paired
noncomputable section

variable {σ : TupleFunctional} {p : IsPosSemidef (reflectionForm σ)}

def secondHeat (σ : TupleFunctional) (p : IsPosSemidef (reflectionForm σ))
    (x : PhysicalSpace σ p) (t b : ℝ≥0) :=
  ‖timeShift σ p b x‖^2 - 2*‖timeShift σ p (t/2+b) x‖^2 + ‖timeShift σ p (t+b) x‖^2

def density (t b : ℝ≥0) (v : Fin 2 → ℝ) :=
  weightAt b v - 2 * weightAt (t/2+b) v + weightAt (t+b) v

theorem density_eq (t b : ℝ≥0) (v : Fin 2 → ℝ) :
    density t b v = (Real.exp (-(b:ℝ) * v 0) * (1 - Real.exp (-((t:ℝ)*v 0))))^2 := by
  have h (c : ℝ≥0) : weightAt (c+b) v = Real.exp (-(b:ℝ) * v 0)^2 *
      Real.exp (-(c:ℝ) * v 0)^2 := by
    rw [weightAt,NNReal.coe_add,sq,sq,← Real.exp_add,← Real.exp_add,← Real.exp_add]
    congr 1
    ring
  have he : weightAt b v = Real.exp (-(b:ℝ) * v 0)^2 := by
    rw [weightAt,sq,← Real.exp_add]
    congr 1
    ring
  have hh : Real.exp (-((t/2:ℝ≥0):ℝ) * v 0)^2 = Real.exp (-((t:ℝ)*v 0)) := by
    rw [sq,← Real.exp_add]
    congr 1
    push_cast
    ring
  rw [density,h,h,he,hh,neg_mul (t:ℝ)]
  ring

variable {μ : Measure (Fin 2 → ℝ)} [IsFiniteMeasure μ]

theorem integrate_density (hc : ∀ᵐ v ∂μ, |v 1| ≤ v 0)
    {x : PhysicalSpace σ p} (ht : ∀ t : ℝ≥0, (∫ v, weightAt t v ∂μ) = ‖timeShift σ p t x‖^2)
    (t b : ℝ≥0) : Integrable (density t b) μ ∧ ∫ v, density t b v ∂μ = secondHeat σ p x t b := by
  have hi (t) : Integrable (weightAt t) μ := by
    refine (integrable_const (1:ℝ)).mono' (by apply Continuous.aestronglyMeasurable; unfold weightAt; fun_prop) ?_
    filter_upwards [hc] with v hv
    have hn := (abs_nonneg _).trans hv
    rw [weightAt,Real.norm_eq_abs,abs_of_pos (Real.exp_pos _),Real.exp_le_one_iff]
    exact mul_nonpos_of_nonpos_of_nonneg (neg_nonpos.mpr (by positivity)) hn
  have hsub : Integrable (fun v => weightAt b v - 2 * weightAt (t/2+b) v) μ :=
    (hi b).sub ((hi (t/2+b)).const_mul 2)
  refine ⟨hsub.add (hi (t+b)),?_⟩
  unfold density secondHeat
  rw [integral_add hsub (hi (t+b)),integral_sub (hi b) ((hi (t/2+b)).const_mul 2),
    integral_const_mul,ht,ht,ht]

theorem spatial_second (hr : HasReconstruction σ p)
    (he : SystemsWithFiveBounds.EnergyDominatesMomentum σ p 0) (x : PhysicalSpace σ p) (t : ℝ≥0) :
    (t:ℝ)^2 * ‖dx σ p 1 x‖^2 ≤ (1+2*(t:ℝ))^2 * secondHeat σ p x t 0 := by
  obtain ⟨ν,hν,hc,hm,ht,hu⟩ := joint_times hr he x
  obtain ⟨hi,hh⟩ := integrate_density hc ht t 0
  have hc' : Integrable (fun v => Real.cos (v 1)) ν :=
    (integrable_const (1:ℝ)).mono' (by apply Continuous.aestronglyMeasurable; fun_prop)
      (Eventually.of_forall fun v => by rw [Real.norm_eq_abs]; exact Real.abs_cos_le_one _)
  have hone := integrable_const (μ := ν) (1:ℝ)
  have hl : (∫ v, (t:ℝ)^2 * (2 * (1 - Real.cos (v 1))) ∂ν) ≤ ∫ v, (1+2*(t:ℝ))^2 * density t 0 v ∂ν := by
    refine integral_mono_ae (((hone.sub hc').const_mul 2).const_mul _) (hi.const_mul _) ?_
    filter_upwards [hc] with v hv
    simpa [density_eq] using cosine_scaled hv t.2
  rw [integral_const_mul,integral_const_mul,integral_sub hone hc',integral_const,smul_eq_mul,mul_one,hm,hu,
    integral_const_mul,hh] at hl
  rw [dx,norm_sub_sq (𝕜 := ℂ),shift_norm hr]
  change (t:ℝ)^2 * (‖x‖^2 - 2 * (⟪x,spaceShift σ p (Momentum.axis 1) x⟫_ℂ).re + ‖x‖^2) ≤
    (1+2*(t:ℝ))^2 * secondHeat σ p x t 0
  linarith only [hl]

theorem late_second (hr : HasReconstruction σ p)
    (he : SystemsWithFiveBounds.EnergyDominatesMomentum σ p 0) (x : PhysicalSpace σ p) (t b : ℝ≥0) :
    (b:ℝ)^2 * secondHeat σ p x t b ≤ ((t:ℝ) * Real.exp (-1))^2 * ‖x‖^2 := by
  obtain ⟨ν,hν,hc,hm,ht,_⟩ := joint_times hr he x
  obtain ⟨hi,hh⟩ := integrate_density hc ht t b
  let C := ((t:ℝ) * Real.exp (-1))^2
  have hl : (∫ v, (b:ℝ)^2 * density t b v ∂ν) ≤ ∫ _ : Fin 2 → ℝ, C ∂ν := by
    apply integral_mono_ae (hi.const_mul _) (integrable_const _)
    filter_upwards [hc] with v hv
    have hn := (abs_nonneg _).trans hv
    rw [density_eq,← mul_pow]
    have hh' : 0 ≤ 1 - Real.exp (-((t:ℝ)*v 0)) :=
      sub_nonneg.mpr (Real.exp_le_one_iff.mpr (neg_nonpos.mpr (mul_nonneg t.2 hn)))
    exact pow_le_pow_left₀ (mul_nonneg b.2 (mul_nonneg (Real.exp_pos _).le hh'))
      (scaled_decay _ _ _ b.2 t.2) 2
  rw [integral_const_mul,hh,integral_const,smul_eq_mul,hm,mul_comm _ C] at hl
  exact hl

theorem scaled_step (hr : HasReconstruction σ p)
    (he : SystemsWithFiveBounds.EnergyDominatesMomentum σ p 0) (b : ℕ) (x : PhysicalSpace σ p)
    (t : ℝ) (ht : 0 < t) :
    (b:ℝ)^2 * ‖step σ p b x‖^2 ≤ (1+2*t)^2 * (Real.exp (-1)^2 * ‖x‖^2) := by
  let d : ℝ≥0 := ⟨t,ht.le⟩
  have hh : secondHeat σ p (timeShift σ p b x) d 0 = secondHeat σ p x d b := by
    simp only [secondHeat,add_zero,(dynamics hr).zero,(dynamics hr).add]
  have hu := spatial_second hr he (timeShift σ p b x) d
  have hv := late_second hr he x d b
  rw [hh] at hu
  rw [NNReal.coe_natCast] at hv
  rw [step,dx_time hr]
  apply le_of_mul_le_mul_left _ (show 0 < t^2 by positivity)
  have hl := mul_le_mul_of_nonneg_left hu (sq_nonneg (b:ℝ))
  have hl' := mul_le_mul_of_nonneg_left hv (sq_nonneg (1+2*t))
  have hd : (d:ℝ) = t := rfl
  rw [hd] at hl hl'
  linarith only [hl,hl']

/-- The optimal leading constant from the cone is uniform in the vector. -/
theorem sharp_step (hr : HasReconstruction σ p)
    (he : SystemsWithFiveBounds.EnergyDominatesMomentum σ p 0) (b : ℕ) (x : PhysicalSpace σ p) :
    (b:ℝ)^2 * ‖step σ p b x‖^2 ≤ Real.exp (-2) * ‖x‖^2 := by
  let a := Real.exp (-1)^2 * ‖x‖^2
  have h : Continuous (fun t : ℝ => (1+2*t)^2 * a) := by fun_prop
  have hv : Tendsto (fun t : ℝ => (1+2*t)^2 * a) (𝓝[>] 0) (𝓝 (Real.exp (-2) * ‖x‖^2)) := by
    have hh : Tendsto (fun t : ℝ => (1+2*t)^2 * a) (𝓝[>] 0) (𝓝 ((1+2*(0:ℝ))^2 * a)) :=
      (h.tendsto 0).mono_left nhdsWithin_le_nhds
    simpa only [a,mul_zero,add_zero,one_pow,one_mul, sq (Real.exp _),← Real.exp_add,
      show (-1:ℝ) + -1 = -2 by norm_num] using hh
  apply ge_of_tendsto hv
  have hpos : ∀ᶠ t : ℝ in 𝓝[>] 0, 0 < t := self_mem_nhdsWithin
  exact hpos.mono fun t ht => scaled_step hr he b x t ht

variable {A : DecompositionData} {S : CumulantFamily}
    {L M : ℕ} {g₀ : ℝ} {K v : ℕ → ℕ+} {ν : CutoffStates L K}
    {X₂ : TestSpaces.SepTupleOfCard 2} {X₄ : TestSpaces.SepTupleOfCard 4}

theorem wilson_quadratic (hw : FixedObservableWitnesses L M g₀ K v ν S X₂ X₄)
    (hs : Rich S) (ha : A.IsCanonical (centredOf S)) (X : PositiveSpan) (b n : ℕ) (hb : 0 < b) :
    Compare (values L M g₀ K v) X b n (Real.exp (-2) / (b:ℝ)^2) := by
  apply (compare_iff hw _ _ _ _).mpr
  apply averaged ha
  obtain ⟨_,_,hc⟩ := hs.2.2
  obtain ⟨_,_,_,_,_,hp⟩ := hc 1 ⟨zero_lt_one,le_rfl⟩
  intro x
  have hh := hp A ha x
  obtain ⟨p,hr,_⟩ := hh.reconstruction.conditions.2.2
  have ha' (i) : along (obs (A.comp x)) X b i =
      ‖Phase.pulse (A.comp x) p (iter 1 X i) (b*i)‖^2 := readout hr _ _
  rw [ha',ha',apply_step hr]
  have hbp : (0:ℝ) < b := by exact_mod_cast hb
  rw [div_mul_eq_mul_div,le_div_iff₀ (by positivity : 0 < (b:ℝ)^2),mul_comm _ ((b:ℝ)^2)]
  exact sharp_step hr (hh.reconstruction.energyBound p 0) _ _

#print axioms density_eq
#print axioms integrate_density
#print axioms spatial_second
#print axioms late_second
#print axioms scaled_step
#print axioms sharp_step
#print axioms wilson_quadratic
end
end Paired
