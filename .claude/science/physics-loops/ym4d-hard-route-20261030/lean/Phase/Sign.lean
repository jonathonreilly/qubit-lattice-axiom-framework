import Mathlib

open Filter MeasureTheory
open scoped Topology

namespace Phase
noncomputable section

/-- A polynomial minorant of the strict sign test. -/
def liftSign (x : ℝ) := x + x^2 * (1-x^2) / 2

def approxSign (x : ℝ) : ℕ → ℝ
  | 0 => x
  | n+1 => liftSign (approxSign x n)

theorem lift_le (x : ℝ) : liftSign x ≤ 1 := by
  have h : 0 ≤ (1-x)^2 * ((x+1)^2 + 1) := by positivity
  unfold liftSign
  linarith only [h]

theorem lift_nonpos {x : ℝ} (h : x ≤ 0) : liftSign x ≤ 0 := by
  have ht : 0 ≤ 2 + x - x^3 := by
    rcases le_total (-1) x with he | he
    · linarith only [he, mul_nonpos_of_nonneg_of_nonpos (sq_nonneg x) h]
    · have hu : x^3 ≤ x := by
        nlinarith only [mul_nonpos_of_nonpos_of_nonneg h (show 0 ≤ x^2 - 1 by nlinarith)]
      linarith
  unfold liftSign
  linarith only [mul_nonpos_of_nonpos_of_nonneg h ht]

theorem approx_nonpos {x : ℝ} (h : x ≤ 0) (n : ℕ) : approxSign x n ≤ 0 := by
  induction n with
  | zero => exact h
  | succ n ih => exact lift_nonpos ih

theorem approx_bounds {x : ℝ} (hx : |x| ≤ 1/2) (n : ℕ) :
    x ≤ approxSign x n ∧ approxSign x n ≤ 1 := by
  have h := abs_le.mp hx
  induction n with
  | zero => exact ⟨le_rfl, by change x ≤ 1; linarith⟩
  | succ n ih =>
    refine ⟨ih.1.trans ?_, lift_le _⟩
    rw [approxSign,liftSign]
    exact le_add_of_nonneg_right (div_nonneg (mul_nonneg (sq_nonneg _)
      (show 0 ≤ 1 - approxSign x n ^ 2 by nlinarith [ih.1,ih.2])) (by norm_num))

theorem approx_limit {x : ℝ} (hx : |x| ≤ 1/2) :
    Tendsto (approxSign x) atTop (𝓝 (if 0 < x then 1 else 0)) := by
  have hb := approx_bounds hx
  have h := abs_le.mp hx
  have hm : Monotone (approxSign x) := by
    apply monotone_nat_of_le_succ
    intro n
    rw [approxSign,liftSign]
    exact le_add_of_nonneg_right (div_nonneg (mul_nonneg (sq_nonneg _)
      (show 0 ≤ 1 - approxSign x n ^ 2 by nlinarith [(hb n).1,(hb n).2])) (by norm_num))
  let u := ⨆ n, approxSign x n
  have ht : Tendsto (approxSign x) atTop (𝓝 u) :=
    tendsto_atTop_ciSup hm ⟨1,by rintro _ ⟨n,rfl⟩; exact (hb n).2⟩
  have he : liftSign u = u := by
    have hc : Continuous liftSign := by unfold liftSign; fun_prop
    exact tendsto_nhds_unique ((hc.tendsto u).comp ht)
      (ht.comp (tendsto_add_atTop_nat 1))
  have hu : x ≤ u := le_of_tendsto_of_tendsto tendsto_const_nhds ht
    (Eventually.of_forall fun n => (hb n).1)
  have eq : u^2 * (1-u^2) = 0 := by unfold liftSign at he; linarith only [he]
  have h01 : u = 0 ∨ u = 1 := by
    rcases mul_eq_zero.mp eq with h0|h1
    · exact Or.inl (sq_eq_zero_iff.mp h0)
    · right
      nlinarith [h.1]
  suffices u = (if 0 < x then 1 else 0) by rwa [← this]
  split_ifs with hx'
  · exact h01.resolve_left (ne_of_gt (hx'.trans_le hu))
  · have hn : u ≤ 0 := le_of_tendsto ht (Eventually.of_forall (approx_nonpos (le_of_not_gt hx')))
    exact h01.resolve_right (by linarith)

variable {X : Type*} [TopologicalSpace X] [CompactSpace X]
    [MeasurableSpace X] [BorelSpace X] {μ : Measure X} [IsProbabilityMeasure μ]

omit [CompactSpace X] [MeasurableSpace X] [BorelSpace X] in
theorem approx_cont {f : X → ℝ} (hf : Continuous f) (n : ℕ) :
    Continuous (fun x => approxSign (f x) n) := by
  induction n with
  | zero => exact hf
  | succ n ih =>
    have hc : Continuous liftSign := by unfold liftSign; fun_prop
    exact hc.comp ih

omit [CompactSpace X] in
theorem integral_sign {f : X → ℝ} (hf : Continuous f) (hb : ∀ x, |f x| ≤ 1/2) :
    Tendsto (fun n => ∫ x, approxSign (f x) n ∂μ) atTop (𝓝 (μ.real {x | 0 < f x})) := by
  rw [← integral_indicator_one (isOpen_lt continuous_const hf).measurableSet]
  apply tendsto_integral_of_dominated_convergence (fun _ => 1)
    (fun n => (approx_cont hf n).aestronglyMeasurable) (integrable_const _)
  · intro n
    refine Eventually.of_forall fun x => ?_
    have h := approx_bounds (hb x) n
    rw [Real.norm_eq_abs]
    exact abs_le.mpr ⟨by linarith [(abs_le.mp (hb x)).1,h.1],h.2⟩
  · refine Eventually.of_forall fun x => ?_
    simpa [Set.indicator] using approx_limit (hb x)

#print axioms lift_le
#print axioms lift_nonpos
#print axioms approx_nonpos
#print axioms approx_bounds
#print axioms approx_limit
#print axioms approx_cont
#print axioms integral_sign
end
end Phase
