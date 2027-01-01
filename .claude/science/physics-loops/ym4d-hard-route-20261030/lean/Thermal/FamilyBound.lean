import Thermal.KernelBudget

namespace GapChain.Thermal
open MeasureTheory Wilson
noncomputable section
variable {R : Box} {I : Type*}

theorem family_upper {β a c : ℝ} (hb : 0 ≤ β) (ha : 0 ≤ a)
    (hc : 0 ≤ c) (ht : Real.exp (-c) ≤ ‖transfer β R‖)
    (u : C(Slice R, ℝ)) (hp : ∀ x, 0 ≤ u x) (s : Finset I) (F : I → C(Slice R, ℝ))
    (h : ∀ x y : Slice R, ∀ g, ∑ i ∈ s, (F i x - F i y)^2 ≤
        a * temporalAction (x,gaugeAction R (y,g))) :
    β * (∑ i ∈ s, jump β u (F i)) ≤ a * (c+1) * ‖transfer β R‖ * ‖trial u‖^2 := by
  let μ := (sliceHaar R).prod (sliceHaar R)
  let k := transferKernel β R
  let U (z : Slice R × Slice R) := u z.1 * u z.2
  let A (i : I) (z : Slice R × Slice R) := k z * U z * (F i z.1 - F i z.2)^2
  have hi (i) (_ : i ∈ s) : Integrable (A i) μ :=
    Continuous.integrable_of_hasCompactSupport (by unfold A U; fun_prop) (HasCompactSupport.of_compactSpace _)
  have hm : Integrable U μ :=
    Continuous.integrable_of_hasCompactSupport (by unfold U; fun_prop) (HasCompactSupport.of_compactSpace _)
  have hx : Integrable (fun z => k z * U z) μ :=
    Continuous.integrable_of_hasCompactSupport (by unfold U; fun_prop) (HasCompactSupport.of_compactSpace _)
  have he : β * (∑ i ∈ s, jump β u (F i)) ≤
      a * (c * form β u u + Real.exp (-c) * ∫ z, U z ∂μ) := by
    change β * (∑ i ∈ s, ∫ z, A i z ∂μ) ≤
      a * (c * (∫ z, k z * U z ∂μ) + Real.exp (-c) * ∫ z, U z ∂μ)
    rw [← integral_finsetSum _ hi,← integral_const_mul,← integral_const_mul c,
      ← integral_const_mul (Real.exp (-c)),← integral_add (hx.const_mul _) (hm.const_mul _),
      ← integral_const_mul]
    refine integral_mono ((integrable_finsetSum _ hi).const_mul _)
      (((hx.const_mul _).add (hm.const_mul _)).const_mul _) ?_
    rintro ⟨x,y⟩
    simp only [A,← Finset.mul_sum]
    have hl : 0 ≤ U (x,y) := mul_nonneg (hp _) (hp _)
    have hy := mul_le_mul_of_nonneg_right (kernel_budget hb ha c x y (h x y)) hl
    unfold k
    linarith only [hy]
  have hw : (∫ z, U z ∂μ) ≤ ‖trial u‖^2 := product_bound u
  refine he.trans ?_
  linarith only [mul_le_mul_of_nonneg_left (form_le β u) (mul_nonneg ha hc),
    mul_le_mul_of_nonneg_left hw (mul_nonneg ha (Real.exp_pos (-c)).le),
    mul_le_mul_of_nonneg_left ht (mul_nonneg ha (sq_nonneg ‖trial u‖))]

theorem family_lower {β q d : ℝ} (hb : 0 ≤ β) (hu : q < 1) {u : C(Slice R, ℝ)}
    (h : OddBound β q u) (s : Finset I) (F : I → C(Slice R, ℝ))
    (hs : ∀ i, ∃ b, ∀ x, F i (seam R b * x) = -F i x)
    (hd : ∀ x, d ≤ ∑ i ∈ s, F i x ^ 2) :
    2 * (1-q) * ‖transfer β R‖ * (d * ‖trial u‖^2) ≤ ∑ i ∈ s, jump β u (F i) := by
  have he : d * ‖trial u‖^2 ≤ ∑ i ∈ s, ‖trial (F i*u)‖^2 := by
    simp_rw [trial_norm]
    have hi (i : I) (_ : i ∈ s) : Integrable (fun x => (F i*u) x ^ 2) (sliceHaar R) :=
      Continuous.integrable_of_hasCompactSupport (by fun_prop) (HasCompactSupport.of_compactSpace _)
    rw [← integral_const_mul,← integral_finsetSum _ hi]
    refine integral_mono (Continuous.integrable_of_hasCompactSupport
      (by fun_prop) (HasCompactSupport.of_compactSpace _)) (integrable_finsetSum _ hi) ?_
    intro x
    simpa only [ContinuousMap.mul_apply,mul_pow,Finset.sum_mul] using
      mul_le_mul_of_nonneg_right (hd x) (sq_nonneg (u x))
  refine (mul_le_mul_of_nonneg_left he (by have := sub_pos.mpr hu; positivity)).trans ?_
  rw [Finset.mul_sum]
  refine Finset.sum_le_sum fun i _ => ?_
  obtain ⟨_,hi⟩ := hs i
  exact jump_lower hb h _ hi

#print axioms family_lower
#print axioms family_upper
end
end GapChain.Thermal
