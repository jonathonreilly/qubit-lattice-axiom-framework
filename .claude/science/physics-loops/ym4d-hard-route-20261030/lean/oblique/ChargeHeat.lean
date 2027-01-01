import ChargeVacuum

/-! Vacuum heat at finite output cutoffs, on the same space as the
operator corners. The absolute value in the kernel is immaterial on
the forward cone and gives a global bound of one. -/
noncomputable section
open Filter Topology Matrix MeasureTheory
open scoped InnerProductSpace
open YangMills.Construction MinkowskiSpace WightmanTheory ProjectionMeasures
  PVMCalculus OneLoopNotation
namespace StressCharge.Wightman

variable {H : Type} [NormedAddCommGroup H] [InnerProductSpace ℂ H] [CompleteSpace H]

variable {T : HermitianScalarTheory H} {E : FourBorelSet → BddOp H}
  (hE : T.IsEnergyMomentumMeasure E)

def kernel (t : ℝ) (p : RealVec4) := Real.exp (-t * |p 0|)

def heat (x : H) (t : ℝ) := ∫ p, kernel t p ∂diagPos hE.isPVM x

theorem heat_integrable (x : H) {t : ℝ} (h : 0 < t) :
    Integrable (kernel t) (diagPos hE.isPVM x) := by
  have := isFiniteMeasure_diagPos hE.isPVM facts x
  refine Integrable.of_bound (show Continuous (kernel t) by unfold kernel; fun_prop
    ).aestronglyMeasurable 1 (Eventually.of_forall fun p => ?_)
  rw [kernel,Real.norm_of_nonneg (Real.exp_pos _).le,Real.exp_le_one_iff]
  exact mul_nonpos_of_nonpos_of_nonneg (neg_nonpos.mpr h.le) (abs_nonneg _)

theorem cooler (x : H) {t u : ℝ} (ht : 0 < t) (h : t ≤ u) :
    heat hE x u ≤ heat hE x t := by
  apply integral_mono (heat_integrable hE x (ht.trans_le h)) (heat_integrable hE x ht)
  exact fun p => Real.exp_le_exp.mpr (mul_le_mul_of_nonneg_right (neg_le_neg h) (abs_nonneg _))

theorem cut_heat (x : H) {u : ℝ} (hu : 0 < u) :
    ‖E (low u) x‖ ^ 2 ≤ Real.exp 1 * heat hE x (1/u) := by
  have := isFiniteMeasure_diagPos hE.isPVM facts x
  have v := norm_pvmIntegral_apply_sq hE.isPVM facts calcFacts weakFacts (mark_bound (low u)) x
  unfold mark at v
  rw [pvmIntegral_indicator_one hE.isPVM facts weakFacts] at v
  rw [v,heat,← integral_const_mul]
  have hi : Integrable (fun p => ‖mark (low u) p‖^2) (diagPos hE.isPVM x) := by
    refine Integrable.of_bound ((mark_bound (low u)).1.norm.pow_const 2).aestronglyMeasurable 1
      (Eventually.of_forall fun p => ?_)
    by_cases h : p ∈ (low u).1 <;> simp [mark,h]
  refine integral_mono hi ((heat_integrable hE x (by positivity : 0 < 1/u)).const_mul _) ?_
  intro p
  change ‖mark (low u) p‖^2 ≤ Real.exp 1 * kernel (1/u) p
  by_cases h : p ∈ (low u).1
  · simp only [mark,Set.indicator_of_mem h,norm_one,one_pow,kernel,← Real.exp_add,
      Real.one_le_exp_iff]
    have hp : |p 0| ≤ u := h
    field_simp
    linarith
  · simp only [mark,Set.indicator_of_notMem h,norm_zero,zero_pow (by decide : 2 ≠ 0),kernel]
    positivity

variable {F : Corners E}

/-- The normalization uses one common heat for all three components.
Existence, isotropy and identification with a Euclidean signal are
separate physical obligations. -/
structure Thermal (hE : T.IsEnergyMomentumMeasure E) (F : Corners E) where
  Q : ℝ → ℝ
  limit : ∀ i t, 0 < t → Tendsto (fun v => heat hE (F.field v i T.vacuum) t)
    atTop (𝓝 (Q t))

variable {hE} (q : Thermal hE F)

theorem Thermal.pos (t : ℝ) (ht : 0 < t) : 0 ≤ q.Q t :=
  ge_of_tendsto (q.limit 0 t ht) (Eventually.of_forall fun _ =>
    integral_nonneg (fun _ => (Real.exp_pos _).le))

theorem Thermal.decay (t u : ℝ) (ht : 0 < t) (h : t ≤ u) : q.Q u ≤ q.Q t :=
  le_of_tendsto_of_tendsto (q.limit 0 u (ht.trans_le h)) (q.limit 0 t ht)
    (Eventually.of_forall fun _ => cooler hE _ ht h)

theorem Thermal.vacuum (i : Fin 3) {u : ℝ} (hu : 0 < u) :
    ‖F.field u i T.vacuum‖^2 ≤ Real.exp 1 * q.Q (1/u) := by
  apply ge_of_tendsto ((q.limit i _ (by positivity : 0 < 1/u)).const_mul _)
  filter_upwards [eventually_ge_atTop u] with v hv
  rw [F.compress u v hu hv, vacuum_low hE hu]
  exact cut_heat hE _ hu

#print axioms cooler
#print axioms cut_heat
#print axioms Thermal.pos
#print axioms Thermal.decay
#print axioms Thermal.vacuum
end StressCharge.Wightman
