import Mathlib.MeasureTheory.Integral.Bochner.Set
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Positivity
import Mathlib.Tactic.Ring

/-! Projections that survive averaging the bare product over translations.
Each selected pair of links produces a separate orthogonal test. -/
noncomputable section
open MeasureTheory Finset
namespace FaceVariance

/-- The centered difference in both links of one translated product.
p and q contain all terms unaffected by the two link variations. -/
theorem mixed (p q u v a b : ℝ) :
    (p-u/4)*(q-v/4) - (p-a/4)*(q-v/4) -
    (p-u/4)*(q-b/4) + (p-a/4)*(q-b/4) = (u-a)*(v-b)/16 := by ring

variable {Ω : Type*} [MeasurableSpace Ω]

/-- A deterministic two-interval bound for the variance of a tilted
coordinate. Use either tail according to the location of the mean. -/
theorem spread (μ : Measure Ω) (Y : Ω → ℝ) (a d p m : ℝ)
    (hd : 0 ≤ d) (i : Integrable (fun x => (Y x-m)^2) μ)
    (A B : Set Ω) (ha : MeasurableSet A) (hb : MeasurableSet B)
    (pa : p ≤ μ.real A) (pb : p ≤ μ.real B)
    (lo : ∀ x ∈ A, Y x ≤ a) (hi : ∀ x ∈ B, a+d ≤ Y x)
    [IsFiniteMeasure μ] : p * (d/2)^2 ≤ ∫ x, (Y x-m)^2 ∂μ := by
  have step (S : Set Ω) (hs : MeasurableSet S) (ps : p ≤ μ.real S)
      (inside : ∀ x ∈ S, (d/2)^2 ≤ (Y x-m)^2) :
      p * (d/2)^2 ≤ ∫ x, (Y x-m)^2 ∂μ := by
    refine (mul_le_mul_of_nonneg_right ps (sq_nonneg _)).trans ?_
    rw [← smul_eq_mul, ← setIntegral_const, ← integral_indicator hs]
    apply integral_mono ((integrable_const _).indicator hs) i
    intro x
    by_cases h : x ∈ S
    · simpa only [Set.indicator_of_mem h] using inside x h
    rw [Set.indicator_of_notMem h]
    exact sq_nonneg _
  by_cases h : a+d/2 ≤ m
  · apply step A ha pa
    intro x hx
    have g : d/2 ≤ m-Y x := by linarith [lo x hx]
    nlinarith [sq_nonneg (m-Y x-d/2)]
  apply step B hb pb
  intro x hx
  have g : d/2 ≤ Y x-m := by linarith [hi x hx]
  nlinarith [sq_nonneg (Y x-m-d/2)]

variable [TopologicalSpace Ω] [CompactSpace Ω] [OpensMeasurableSpace Ω]
  (μ : Measure Ω) [IsFiniteMeasure μ] {ι : Type*}

/-- For an arbitrary constant center, score against the orthogonal
products of the two centered link coordinates. -/
theorem subtraction (I : Finset ι) (T : ι → Ω → ℝ) (c : ι → ℝ)
    (ct : ∀ i, Continuous (T i))
    (orth : ∀ i ∈ I, ∀ j ∈ I, i ≠ j → (∫ x, T i x * T j x ∂μ) = 0)
    (S : Ω → ℝ) (cs : Continuous S)
    (score : ∀ i ∈ I, (∫ x, S x * T i x ∂μ) = (c i) * ∫ x, (T i x)^2 ∂μ) :
    (∫ x, (S x - ∑ i ∈ I, c i * T i x)^2 ∂μ) +
      ∑ i ∈ I, (c i)^2 * (∫ x, (T i x)^2 ∂μ) = ∫ x, (S x)^2 ∂μ := by
  classical
  have it {g : Ω → ℝ} (h : Continuous g) : Integrable g μ :=
    h.integrable_of_hasCompactSupport (.of_compactSpace _)
  induction I using Finset.induction_on generalizing S with
  | empty => simp
  | @insert i I h ih =>
    let F := fun x => S x - c i * T i x
    have cf : Continuous F := cs.sub (continuous_const.mul (ct _))
    have e (j : ι) (hj : j ∈ I) :
        (∫ x, F x * T j x ∂μ) = (c j) * ∫ x, (T j x)^2 ∂μ := by
      have ne : i ≠ j := by rintro rfl; exact h hj
      unfold F
      simp_rw [sub_mul, mul_assoc]
      have a : Integrable (fun x => S x * T j x) μ := it (cs.mul (ct j))
      have b : Integrable (fun x => T i x * T j x) μ := it ((ct i).mul (ct j))
      rw [integral_sub a (b.const_mul (c i)),
        integral_const_mul, orth i (by simp) j (by simp [hj]) ne, mul_zero, sub_zero]
      exact score j (by simp [hj])
    have rest := ih (fun j hj k hk => orth j (mem_insert_of_mem hj) k
      (mem_insert_of_mem hk)) F cf e
    have diff : (∫ x, F x ^ 2 ∂μ) = (∫ x, S x ^ 2 ∂μ) -
        (c i)^2 * (∫ x, (T i x)^2 ∂μ) := by
      simp_rw [show ∀ x, F x ^ 2 =
        S x ^ 2 - (2*c i)*(S x * T i x) + (c i)^2 * (T i x)^2 from fun x => by unfold F; ring]
      have si : Integrable (fun x => S x ^ 2) μ := it (cs.pow 2)
      have ti : Integrable (fun x => T i x ^ 2) μ := it ((ct i).pow 2)
      have mi : Integrable (fun x => S x * T i x) μ := it (cs.mul (ct i))
      have pair : Integrable (fun x => S x ^ 2 - (2*c i)*(S x*T i x)) μ :=
        si.sub (mi.const_mul (2*c i))
      rw [integral_add pair (ti.const_mul ((c i)^2)),
        integral_sub si (mi.const_mul _), integral_const_mul, integral_const_mul,
        score i (by simp)]
      ring
    simp_rw [sum_insert h, ← sub_sub]
    unfold F at rest diff
    linarith only [diff,rest]

/-- b bounds each link variance from below. The coefficient w i
is the sum of the weights of the two placements at the common face. -/
theorem price (I : Finset ι) (T : ι → Ω → ℝ) (w : ι → ℝ)
    (ct : ∀ i, Continuous (T i))
    (orth : ∀ i ∈ I, ∀ j ∈ I, i ≠ j → (∫ x, T i x * T j x ∂μ) = 0)
    (S : Ω → ℝ) (cs : Continuous S)
    (score : ∀ i ∈ I, (∫ x, S x * T i x ∂μ) = w i / 16 * ∫ x, (T i x)^2 ∂μ)
    (b : ℝ) (lower : ∀ i ∈ I, b^2 ≤ ∫ x, (T i x)^2 ∂μ) :
    (∫ x, (S x - ∑ i ∈ I, w i / 16 * T i x)^2 ∂μ) +
      b^2 / 256 * (∑ i ∈ I, (w i)^2) ≤ ∫ x, (S x)^2 ∂μ := by
  refine le_trans ?_ (subtraction μ I T (fun i => w i / 16) ct orth S cs score).le
  apply add_le_add le_rfl
  rw [mul_sum]
  apply sum_le_sum
  intro i hi
  exact le_trans (le_of_eq (by ring))
    (mul_le_mul_of_nonneg_left (lower i hi) (sq_nonneg (w i / 16)))

#print axioms mixed
#print axioms spread
#print axioms subtraction
#print axioms price
end FaceVariance
