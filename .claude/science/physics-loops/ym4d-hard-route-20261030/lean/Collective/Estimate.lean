import Windows
import Loss

/-! Assembly of the two-end estimate. Conditional densities are with
respect to the product of their own marginals. The input on a good
exterior is an individual factor bound, before the product is taken.
No factorization of either endpoint marginal is assumed. -/
open Finset MeasureTheory Real
namespace Collective
noncomputable section

theorem conditionalDensity
    {X Y I : Type*} [MeasurableSpace X] [MeasurableSpace Y]
    (μ : Measure X) (ν : Measure Y) [IsProbabilityMeasure μ] [IsProbabilityMeasure ν]
    (K : X → Y → ℝ) (s : Finset I) (A : X → X → Y → Y → I → ℝ)
    (pos : ∀ x y, 0 ≤ K x y)
    (row : ∀ x, Integrable (K x) ν ∧ ∫ y, K x y ∂ν = 1)
    (col : ∀ y, Integrable (fun x => K x y) μ ∧ ∫ x, K x y ∂μ = 1)
    (split : ∀ x u y v, K x y * K u v = (∏ i ∈ s, A x u y v i) * (K x v * K u y))
    {r : ℝ} (hr : 0 ≤ r) (small : s.card * r ≤ 1/2)
    (one : ∀ x u y v, ∀ i ∈ s, 0 ≤ A x u y v i ∧ A x u y v i ≤ 1+r)
    (x : X) (y : Y) : |K x y - 1| ≤ 2*s.card*r := by
  have h (a u : X) (b v : Y) :
      K a b * K u v ≤ (1+2*s.card*r)*K a v * K u b := by
    have p := panels s (A a u b v) (fun _ => 1) hr
      (fun i hi => (one a u b v i hi).1) (fun _ _ => zero_le_one)
      (fun i hi => by simpa using (one a u b v i hi).2) small
    rw [prod_const_one, mul_one] at p
    rw [split a u b v, mul_assoc (1+_)]
    exact mul_le_mul_of_nonneg_right p (mul_nonneg (pos a v) (pos u b))
  have z := densityRatio μ ν K (fun _ => 1) (fun _ => 1) (Z := 1)
    (ε := 2*s.card*r) (mul_nonneg (mul_nonneg (by norm_num) (Nat.cast_nonneg _)) hr) (fun a => (row a).1) (fun b => (col b).1)
    (fun a => (row a).2) (fun b => (col b).2) (integrable_const _)
    (by simp) h x y
  simp only [mul_one] at z
  exact z

/-- μ is the product experiment integrated over good observations.
bad is the signed contribution of the true law on the remaining ones.
For equal tests, L and R are the two squared prediction norms,
change is the squared distance of the predictions. -/
theorem slab
    {Ω E X Y I : Type*} [MeasurableSpace Ω] [MeasurableSpace X] [MeasurableSpace Y]
    (μ : Measure Ω) (e : Ω → E) (x : Ω → X) (y : Ω → Y)
    (left : E → Measure X) (right : E → Measure Y)
    [∀ d, IsProbabilityMeasure (left d)] [∀ d, IsProbabilityMeasure (right d)]
    (K : E → X → Y → ℝ) (s : Finset I) (A : E → X → X → Y → Y → I → ℝ)
    (pos : ∀ d a b, 0 ≤ K d a b)
    (row : ∀ d a, Integrable (K d a) (right d) ∧ ∫ b, K d a b ∂right d = 1)
    (col : ∀ d b, Integrable (fun a => K d a b) (left d) ∧ ∫ a, K d a b ∂left d = 1)
    (split : ∀ d a u b v, K d a b * K d u v =
      (∏ i ∈ s, A d a u b v i) * (K d a v * K d u b))
    {T F b l : ℝ} (k : ℕ)
    (hb : 0 < b) (hF : 0 < F) (hk : 1 ≤ k)
    (size : l+1 ≤ 2*b^2*F) (rest : T < 2*(k+1:ℝ)*(l+1))
    (small : s.card * exp (-F/100)^k ≤ 1/2)
    (one : ∀ d a u z v, ∀ i ∈ s,
      0 ≤ A d a u z v i ∧ A d a u z v i ≤ 1+exp (-F/100)^k)
    (f g : Ω → ℝ)
    (ij : Integrable (fun t => K (e t) (x t) (y t) * (f t*g t)) μ)
    (ip : Integrable (fun t => f t*g t) μ)
    (hf : Integrable (fun t => (f t)^2) μ ∧ (∫ t, (f t)^2 ∂μ) ≤ 1)
    (hg : Integrable (fun t => (g t)^2) μ ∧ (∫ t, (g t)^2 ∂μ) ≤ 1)
    {U M bad : ℝ}
    (pair : (∫ t, K (e t) (x t) (y t) * (f t*g t) ∂μ) = U-bad)
    (means : (∫ t, f t*g t ∂μ) = M)
    (exceptional : |bad| ≤ s.card * exp (-F/100)^k) :
    |U-M| ≤ 3*s.card * exp (-T/(800*b^2)) ∧
    ∀ L R change : ℝ, change = L+R-2*M →
       (1-L+(1-R)+change)/2 ≤ 1-U + 3*s.card * exp (-T/(800*b^2)) := by
  let r := exp (-F/100)^k
  have h := productError μ (fun t => K (e t) (x t) (y t)) f g
    (ε := 2*s.card*r) (by unfold r; positivity)
    (fun t => conditionalDensity (left (e t)) (right (e t)) (K (e t)) s
      (A (e t)) (pos (e t)) (row (e t)) (col (e t)) (split (e t))
      (by positivity) small (one (e t)) (x t) (y t)) ij ip hf.1 hg.1
  rw [pair, means] at h
  have n : 0 ≤ 2*(s.card:ℝ)*r/2 := by unfold r; positivity
  have p := mul_le_mul_of_nonneg_left (add_le_add hf.2 hg.2) n
  have good : |U-bad-M| ≤ 2*s.card*r*1 := by linarith
  have exc : |bad| ≤ s.card*r*1 := by rw [mul_one]; exact exceptional
  have rate := mul_le_mul_of_nonneg_left (windowRate k hb hF hk size rest)
    (show 0 ≤ 3*(s.card:ℝ) by positivity)
  change 3*(s.card:ℝ)*r ≤ _ at rate
  constructor
  · have m := (loss good exc (L := M) (R := M) (change := 0) (by ring)).1
    linarith
  · intro L R change hid
    linarith [(loss good exc hid).2]

#print axioms conditionalDensity
#print axioms slab
end
end Collective
