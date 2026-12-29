import ChargeGap
import HaarContour
import HaarStrip
import Mathlib.Algebra.Order.Field.GeomSum

/-!
Transfer of the calibrated sign test to the list observables.
The physical inputs to ChargeGap are still required. In
particular no list sign is assumed in the approximation lemma.
-/
noncomputable section
open Filter Topology MeasureTheory FaceRay FaceEdge LocalCharge Finset
namespace HaarLists

/-- r is the shortest possible escaping component size.
a m bounds the total error from components of size m.
K includes the cost of the marked support and observable.
C counts the possible components per step, u bounds the
mean cost of a single assignment per changed link, N counts slots. -/
structure Tail (x y : ℝ) where
  r : ℕ
  stop : ℕ
  K : ℝ
  C : ℝ
  N : ℝ
  u : ℝ
  a : ℕ → ℝ
  hk : 0 ≤ K
  hc : 0 ≤ C
  hn : 0 ≤ N
  hu : 0 ≤ u
  small : C*N*u ≤ 1/2
  error : |y-x| ≤ ∑ m ∈ Ico r stop, a m
  price : ∀ m ∈ Ico r stop, a m ≤ K * C^m * N^m * u^m

theorem Tail.bound {x y : ℝ} (T : Tail x y) :
    |y-x| ≤ 2*T.K * (1/2:ℝ)^T.r := by
  have h := mul_nonneg (mul_nonneg T.hc T.hn) T.hu
  apply T.error.trans
  calc
    _ ≤ ∑ m ∈ Ico T.r T.stop, T.K * (1/2:ℝ)^m := by
      apply sum_le_sum; intro m hm
      apply (T.price m hm).trans
      simpa only [mul_pow,mul_assoc] using
        mul_le_mul_of_nonneg_left (pow_le_pow_left₀ h T.small m) T.hk
    _ ≤ T.K * ((1/2:ℝ)^T.r / (1-1/2)) := by
      rw [← mul_sum]
      exact mul_le_mul_of_nonneg_left (geom_sum_Ico_le_of_lt_one (by norm_num) (by norm_num)) T.hk
    _ = _ := by ring

variable {α ι : Type*} [MeasurableSpace α] {p : Data α} {c : ℝ}
  {l : Filter ι} {raw noisy : ℕ → ι → ℝ}

/-- Only the tail of each inner filter needs admissible boxes. -/
structure Transfer (p : Data α) (c : ℝ) (l : Filter ι) (raw noisy : ℕ → ι → ℝ) where
  scale : ℕ → ι → ℝ
  limit : ∀ j, 2 ≤ j →
    Tendsto (fun i => scale j i ^ 2 * raw j i) l (𝓝 (reading p c j))
  negligible : ∀ j, 2 ≤ j → ∀ ε : ℝ, 0 < ε → ∀ᶠ i in l,
    ∃ T : Tail (raw j i) (noisy j i), scale j i ^ 2 * (2*T.K * (1/2:ℝ)^T.r) < ε

theorem Transfer.matching (T : Transfer p c l raw noisy) : Matching p c l noisy := by
  refine ⟨T.scale,?_⟩
  intro j hj
  have h : Tendsto (fun i => T.scale j i ^ 2 * (noisy j i - raw j i)) l (𝓝 0) := by
    apply Metric.tendsto_nhds.mpr
    intro ε he
    filter_upwards [T.negligible j hj ε he] with i hi
    obtain ⟨t,ht⟩ := hi
    rw [Real.dist_eq,sub_zero,abs_mul,abs_of_nonneg (sq_nonneg _)]
    exact lt_of_le_of_lt (mul_le_mul_of_nonneg_left t.bound (sq_nonneg _)) ht
  simpa only [Pi.add_apply,mul_sub,sub_add_cancel,zero_add] using h.add (T.limit j hj)

theorem list_gap (hc : 0 < c) (T : Transfer p c l raw noisy)
    (hits : Signs l noisy)
    {energy : Set ℝ} (charge : LocalLaw p energy) (excited : ∃ e ∈ energy, 0 < e) :
    (∃ e ∈ energy, 0 < e) ∧ 0 < b*c/(8*Real.pi) ∧
      ∀ e ∈ energy, 0 < e → b*c/(8*Real.pi) ≤ e :=
  gap_from_sign hc T.matching hits charge excited

/-- A negative tail is transported in the ungapped case
even when a sign right at zero could change. -/
theorem list_negative (hc : 0 < c) (T : Transfer p c l raw noisy) (below : ¬Edge p c) :
    ∀ᶠ j in atTop, ∀ᶠ i in l, noisy j i < 0 :=
  negative_tail p hc T.matching below

#print axioms Tail.bound
#print axioms Transfer.matching
#print axioms list_gap
#print axioms list_negative
end HaarLists
