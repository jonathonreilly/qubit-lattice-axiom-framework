import Mathlib

/-! Mean error comparison before projecting to noisy gauge orbits. -/
open Real Finset MeasureTheory
namespace Collective
noncomputable section

/-- Cost of a tree-gauge path with at most k swaps. -/
theorem pathFourth {I : Type*} (s : Finset I) (d : I → ℝ)
    {r : ℝ} (hr : 0 ≤ r) (path : r ≤ ∑ i ∈ s, d i) :
    r^4 ≤ (s.card : ℝ)^3 * ∑ i ∈ s, d i ^ 4 := by
  have u : (∑ i ∈ s, d i)^2 ≤ (s.card:ℝ) * ∑ i ∈ s, d i ^ 2 :=
    sq_sum_le_card_mul_sum_sq
  have v : (∑ i ∈ s, d i ^ 2)^2 ≤ (s.card:ℝ) * ∑ i ∈ s, (d i ^ 2)^2 :=
    sq_sum_le_card_mul_sum_sq
  have h := pow_le_pow_left₀ (sq_nonneg r) ((pow_le_pow_left₀ hr path 2).trans u) 2
  rw [mul_pow] at h
  have w := h.trans (mul_le_mul_of_nonneg_left v (sq_nonneg _))
  simp only [← pow_mul] at w
  exact w.trans_eq (by ring)

/-- No commutation of consecutive edge transports. z gives signed
logarithms including on the two reversed sides. -/
theorem linearProduct {I R : Type*} [NormedRing R] (u z : I → R)
    (unit : ∀ i, ‖u i‖ ≤ 1)
    (chord : ∀ i, ‖u i-1‖ ≤ ‖z i‖)
    (rem : ∀ i, ‖u i-1-z i‖ ≤ ‖z i‖^2/2) (p : List I) :
    ‖(p.map u).prod - 1 - (p.map z).sum‖ ≤
      ((p.map fun i => ‖z i‖).sum)^2/2 := by
  have normBound (l : List I) : ‖(l.map z).sum‖ ≤ (l.map fun i => ‖z i‖).sum := by
    induction l with
    | nil => simp
    | cons j l h =>
      simp only [List.map_cons, List.sum_cons]
      exact (norm_add_le _ _).trans (add_le_add le_rfl h)
  induction p with
  | nil => simp
  | cons i p ih =>
    simp only [List.map_cons, List.prod_cons, List.sum_cons]
    let A := (p.map u).prod
    let Z := (p.map z).sum
    let L := (p.map fun j => ‖z j‖).sum
    have bound : ‖Z‖ ≤ L := normBound p
    have one := (norm_mul_le (u i) (A-1-Z)).trans
      (mul_le_mul (unit i) ih (norm_nonneg _) zero_le_one)
    have two := (norm_mul_le (u i-1) Z).trans
      (mul_le_mul (chord i) bound (norm_nonneg _) (norm_nonneg _))
    have id : u i*A - 1 - (z i+Z) =
        u i*(A-1-Z) + (u i-1-z i) + (u i-1)*Z := by noncomm_ring
    change ‖u i*A - 1 - (z i+Z)‖ ≤ (‖z i‖ + L)^2/2
    rw [id]
    refine (norm_add_le _ _).trans ?_
    refine (add_le_add ((norm_add_le _ _).trans (add_le_add one (rem i))) two).trans ?_
    dsimp [L]
    linarith

/-- Quadratic action error in terms of a true radius and a
linearization error. -/
theorem radiusCost {a b e : ℝ} (ha : 0 ≤ a) (hb : 0 ≤ b)
    (h : |b-a| ≤ e) :
    |b^2 - a^2| ≤ 2*a*e + e^2 := by
  rw [show b^2-a^2=(b-a)*(b+a) by ring, abs_mul, abs_of_nonneg (add_nonneg hb ha)]
  have he := (abs_nonneg _).trans h
  have t := (abs_le.mp h).2
  exact (mul_le_mul h (show b+a ≤ 2*a+e by linarith)
    (add_nonneg hb ha) he).trans_eq (by ring)

/-- The signed mean cost needs the true second moment and only
the mean squared error of the linearized radius. -/
theorem meanCost {X : Type*} [MeasurableSpace X] (μ : Measure X)
    (a b e : X → ℝ) {s C : ℝ} (hs : 0 < s)
    (ha : ∀ x, 0 ≤ a x) (hb : ∀ x, 0 ≤ b x) (h : ∀ x, |b x-a x| ≤ e x)
    (ia : Integrable (fun x => a x^2) μ) (ib : Integrable (fun x => b x^2) μ)
    (ie : Integrable (fun x => e x^2) μ)
    (size : (∫ x, a x^2 ∂μ) ≤ C) (err : (∫ x, e x^2 ∂μ) ≤ C*s^2) :
    (∫ x, |b x^2-a x^2| ∂μ) ≤ C*(2*s+s^2) := by
  have f : Integrable (fun x => s*a x^2) μ := ia.const_mul _
  have g : Integrable (fun x => (1+s)/s*e x^2) μ := ie.const_mul _
  have u : (∫ x, |b x^2-a x^2| ∂μ) ≤ ∫ x, s*a x^2 + (1+s)/s*e x^2 ∂μ := by
    refine integral_mono (ib.sub ia).abs (f.add g) ?_
    intro x
    refine (radiusCost (ha x) (hb x) (h x)).trans ?_
    change _ ≤ s*a x^2 + (1+s)/s*e x^2
    field_simp
    linarith [sq_nonneg (s*a x-e x)]
  rw [integral_add f g, integral_const_mul, integral_const_mul] at u
  refine u.trans ((add_le_add (mul_le_mul_of_nonneg_left size hs.le)
    (mul_le_mul_of_nonneg_left err (by positivity))).trans_eq ?_)
  field_simp
  ring

#print axioms pathFourth
#print axioms linearProduct
#print axioms radiusCost
#print axioms meanCost
end
end Collective
