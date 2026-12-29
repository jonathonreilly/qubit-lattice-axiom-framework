import Mathlib

/-! Transfer of an exponential bound at unbounded lags through a positive
mixture. The powers used for the upper bound may depend on the test. -/

open Filter MeasureTheory
open scoped Topology
namespace Excitation

def RareBound (a : ℕ → ℝ) (r : ℝ) : Prop :=
  ∃ B : ℝ, ∃ᶠ k in atTop, a k ≤ r^k * B

/-- The normalized second difference is nonnegative for a positive
mixture of exponentials, including a squared orbit of a symmetric step. -/
def Curvature (a : ℕ → ℝ) (r : ℝ) : Prop :=
  ∀ k, 2 * r * a (k+1) ≤ a (k+2) + r^2 * a k

theorem tangent {a : ℕ → ℝ} {r : ℝ} (hr : 0 < r) (ha : ∀ k, 0 ≤ a k)
    (h : Curvature a r) (k : ℕ) :
    k * max (a 1 - r * a 0) 0 ≤ r * (a k / r^k) := by
  let b : ℕ → ℝ := fun i => a i / r^i
  have step (i : ℕ) : 2 * b (i+1) ≤ b (i+2) + b i := by
    dsimp [b]
    rw [pow_succ, pow_succ, pow_succ]
    field_simp
    nlinarith only [h i]
  have slope (i : ℕ) : b 1 - b 0 ≤ b (i+1) - b i := by
    induction i with
    | zero => exact le_rfl
    | succ i ih => linarith only [ih, step i]
  have lb (i : ℕ) : i * (b 1 - b 0) ≤ b i := by
    induction i with
    | zero => simp [b, ha]
    | succ i ih =>
      rw [Nat.cast_succ]
      linarith only [slope i, ih]
  rcases le_total 0 (a 1 - r * a 0) with h₀ | h₀
  · rw [max_eq_left h₀, show a 1 - r * a 0 = r * (b 1 - b 0) by
        simp only [b, pow_one, pow_zero, div_one]; field_simp]
    rw [mul_left_comm]
    exact mul_le_mul_of_nonneg_left (lb k) hr.le
  · rw [max_eq_right h₀, mul_zero]
    exact mul_nonneg hr.le (div_nonneg (ha k) (pow_nonneg hr.le _))

variable {X : Type*} [TopologicalSpace X] [CompactSpace X]
    [MeasurableSpace X] [BorelSpace X] {μ : Measure X} [IsFiniteMeasure μ]

/-- If a component has positive excess at the first step, that excess
is visible to the average. Full support promotes this to every point. -/
theorem separate {r : ℝ} (hr : 0 < r)
    (support : ∀ x : X, ∀ s ∈ 𝓝 x, μ s ≠ 0)
    {a : ℕ → X → ℝ} (hc : ∀ k, Continuous (a k)) (ha : ∀ k x, 0 ≤ a k x)
    (h : ∀ x, Curvature (fun k => a k x) r)
    (hb : RareBound (fun k => ∫ x, a k x ∂μ) r) (x : X) :
    a 1 x ≤ r * a 0 x := by
  let f := fun y => max (a 1 y - r * a 0 y) 0
  have hf : Continuous f := ((hc 1).sub (continuous_const.mul (hc 0))).max continuous_const
  have hi : Integrable f μ := hf.integrable_of_hasCompactSupport (HasCompactSupport.of_compactSpace _)
  have hn : 0 ≤ f := fun _ => le_max_right _ _
  have hz : ∫ y, f y ∂μ = 0 := by
    have hp := integral_nonneg (μ := μ) hn
    by_contra ne
    have hp' := lt_of_le_of_ne hp (Ne.symm ne)
    obtain ⟨B,hB⟩ := hb
    obtain ⟨n,hn'⟩ := exists_nat_gt (r * B / (∫ y, f y ∂μ))
    obtain ⟨k,hk,hkn⟩ := (hB.and_eventually (eventually_ge_atTop n)).exists
    have hlarge : r * B < k * (∫ y, f y ∂μ) :=
      (div_lt_iff₀ hp').mp (hn'.trans_le (by exact_mod_cast hkn))
    have hk' := (hc k).integrable_of_hasCompactSupport
      (μ := μ) (HasCompactSupport.of_compactSpace _)
    have hle : (∫ y, k * f y ∂μ) ≤ ∫ y, r * (a k y / r^k) ∂μ :=
      integral_mono (hi.const_mul (k:ℝ)) ((hk'.div_const _).const_mul _)
        (fun y => tangent hr (fun i => ha i y) (h y) k)
    rw [integral_const_mul, integral_const_mul, integral_div] at hle
    exact hlarge.not_ge (hle.trans (mul_le_mul_of_nonneg_left
      ((div_le_iff₀ (pow_pos hr _)).mpr (by rw [mul_comm]; exact hk)) hr.le))
  have hzero : f =ᵐ[μ] 0 :=
    (integral_eq_zero_iff_of_nonneg hn hi).mp hz
  by_contra! fail
  have ho : {y | 0 < f y} ∈ 𝓝 x :=
    hf.continuousAt.preimage_mem_nhds (Ioi_mem_nhds
      (lt_of_lt_of_le (sub_pos.mpr fail) (le_max_left _ _)))
  apply support x _ ho
  apply measure_mono_null _ (ae_iff.mp hzero)
  intro y hy hyy
  exact (show 0 < f y from hy).ne' hyy

#print axioms tangent
#print axioms separate
end Excitation
