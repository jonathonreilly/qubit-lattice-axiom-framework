import Staple

/-! True exponential tilts on a finite product of unit spheres, including
the dependence on the spatial staples. No thermal independence of the
neighbouring time slices is needed. -/
open MeasureTheory Real Finset
open scoped RealInnerProductSpace
namespace Separation
noncomputable section

variable {ι : Type*} [Fintype ι]
abbrev Links (ι : Type*) := ι → Four
def costs (h : Links ι) (r : ℝ) :=
  ∑ i, (price ‖h i‖ + 6*r)
def score (a s : Links ι) := ∑ i, ⟪a i, s i⟫
def best (a : Links ι) := ∑ i, ‖a i‖

def UnitLinks (x : Links ι) : Prop := ∀ i, ‖x i‖ = 1

theorem score_le (a : Links ι) {s : Links ι} (hs : UnitLinks s) :
    |score a s| ≤ best a := by
  refine (abs_sum_le_sum_abs _ _).trans (sum_le_sum fun i _ => ?_)
  simpa only [hs i, mul_one] using abs_real_inner_le_norm (a i) (s i)

theorem cap_loss (h w x s : Links ι) (r : ℝ)
    (hh : ∀ i, ‖h i‖ ≤ 4) (hw : ∀ i, ‖w i‖ ≤ 2)
    (hx : ∀ i, ‖h i+w i‖ - ⟪h i+w i,x i⟫ ≤ price ‖h i‖)
    (hs : s ∈ Metric.closedBall x r) :
    best (h+w) - score (h+w) s ≤ costs h r := by
  rw [best, score, ← sum_sub_distrib]
  refine sum_le_sum fun i _ => ?_
  have norm : ‖h i + w i‖ ≤ 6 := (norm_add_le _ _).trans (by linarith [hh i, hw i])
  have dx : ‖x i - s i‖ ≤ r := by
    have d := Metric.mem_closedBall.mp hs
    rw [dist_comm, dist_eq_norm] at d
    exact (norm_le_pi_norm (x-s) i).trans d
  have err := (le_abs_self _).trans ((abs_real_inner_le_norm (h i+w i) (x i-s i)).trans
    (mul_le_mul norm dx (norm_nonneg _) (by norm_num)))
  rw [inner_sub_right] at err
  simp only [Pi.add_apply]
  linarith [hx i]

variable (σ : Measure (Links ι)) [IsProbabilityMeasure σ]
def density (β : ℝ) (a s : Links ι) :=
  exp (β * score a s) / ∫ y, exp (β * score a y) ∂σ

theorem exp_cont (β : ℝ) (a : Links ι) : Continuous (fun y => exp (β * score a y)) := by
  unfold score
  exact (continuous_const.mul (continuous_finsetSum _ fun i _ =>
    continuous_const.inner (continuous_apply i))).rexp

omit [IsProbabilityMeasure σ] in
theorem min_int {β : ℝ} (a b : Links ι)
    (ia : Integrable (density σ β a) σ)
    (pa : ∀ s, 0 ≤ density σ β a s) (pb : ∀ s, 0 ≤ density σ β b s) :
    Integrable (fun s => min (density σ β a s) (density σ β b s)) σ := by
  refine ia.mono' (((exp_cont β a).div_const _).min
    ((exp_cont β b).div_const _)).aestronglyMeasurable ?_
  filter_upwards with s
  rw [Real.norm_eq_abs, abs_of_nonneg (le_min (pa s) (pb s))]
  exact min_le_left _ _

theorem density_bound {β : ℝ} (hb : 0 ≤ β)
    (hs : ∀ᵐ s ∂σ, UnitLinks s) (a : Links ι) :
    Integrable (density σ β a) σ ∧
    ∀ s, exp (-(β * (best a - score a s))) ≤ density σ β a s := by
  have hi : Integrable (fun y => exp (β * score a y)) σ := by
    refine (integrable_const (exp (β * best a))).mono' (exp_cont β a).aestronglyMeasurable ?_
    filter_upwards [hs] with s h
    rw [Real.norm_eq_abs, abs_of_pos (exp_pos _)]
    exact exp_le_exp.mpr (mul_le_mul_of_nonneg_left (le_of_abs_le (score_le a h)) hb)
  have top : (∫ y, exp (β * score a y) ∂σ) ≤ exp (β * best a) := by
    have upper := integral_mono_ae hi (integrable_const (exp (β * best a))) (by
      filter_upwards [hs] with s h
      exact exp_le_exp.mpr (mul_le_mul_of_nonneg_left (le_of_abs_le (score_le a h)) hb))
    simpa using upper
  have pos : 0 < ∫ y, exp (β * score a y) ∂σ := by
    have lower := integral_mono_ae (integrable_const (exp (β * (-best a)))) hi (by
      filter_upwards [hs] with s h
      exact exp_le_exp.mpr (mul_le_mul_of_nonneg_left (abs_le.mp (score_le a h)).1 hb))
    exact (exp_pos _).trans_le (by simpa using lower)
  refine ⟨hi.div_const _, fun s => ?_⟩
  rw [density, show -(β * (best a - score a s)) = β * score a s - β * best a by ring, exp_sub]
  exact div_le_div_of_nonneg_left (exp_pos _).le pos top

theorem overlap {β r b : ℝ} (hb : 0 ≤ β)
    (hs : ∀ᵐ s ∂σ, UnitLinks s)
    (cap : ∀ x, UnitLinks x → b ≤ σ.real (Metric.closedBall x r))
    (h u v : Links ι) (hh : ∀ i, ‖h i‖ ≤ 4) (hu : ∀ i, ‖u i‖ ≤ 2) (hv : ∀ i, ‖v i‖ ≤ 2) :
    b * exp (-(β * costs h r)) ≤ ∫ s, min (density σ β (h+u) s) (density σ β (h+v) s) ∂σ := by
  choose x hx hxu hxv using fun i => common (h i) (u i) (v i) (hu i) (hv i)
  obtain ⟨iu,pu⟩ := density_bound σ hb hs (h+u)
  obtain ⟨_,pv⟩ := density_bound σ hb hs (h+v)
  let m := fun s => min (density σ β (h+u) s) (density σ β (h+v) s)
  have im : Integrable m σ := min_int σ _ _ iu
    (fun s => (exp_pos _).le.trans (pu s)) (fun s => (exp_pos _).le.trans (pv s))
  have pm : 0 ≤ᵐ[σ] m := Filter.Eventually.of_forall fun s =>
    le_min ((exp_pos _).le.trans (pu s)) ((exp_pos _).le.trans (pv s))
  let B := Metric.closedBall x r
  calc
    _ ≤ σ.real B * exp (-(β * costs h r)) :=
      mul_le_mul_of_nonneg_right (cap x hx) (exp_pos _).le
    _ = ∫ _ in B, exp (-(β * costs h r)) ∂σ := by rw [setIntegral_const, smul_eq_mul]
    _ ≤ ∫ s in B, m s ∂σ := by
      apply integral_mono_ae (integrable_const _) im.integrableOn
      filter_upwards [ae_restrict_mem (μ := σ) (show MeasurableSet B from
        Metric.isClosed_closedBall.measurableSet)] with s hB
      apply le_min
      · exact (exp_le_exp.mpr (neg_le_neg (mul_le_mul_of_nonneg_left
          (cap_loss h u x s r hh hu hxu hB) hb))).trans (pu s)
      · exact (exp_le_exp.mpr (neg_le_neg (mul_le_mul_of_nonneg_left
          (cap_loss h v x s r hh hv hxv hB) hb))).trans (pv s)
    _ ≤ _ := setIntegral_le_integral im pm

#print axioms density_bound
#print axioms overlap
end
end Separation
