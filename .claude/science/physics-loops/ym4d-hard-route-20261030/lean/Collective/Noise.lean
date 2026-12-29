import Mathlib

/-! Heat flow of two crossed experiments. -/
open MeasureTheory Real Finset
namespace Collective
noncomputable section

/-- In each class, distinct summands have zero inner product.
No orthogonality between different classes is required. -/
theorem scoreSum {X I : Type*} [MeasurableSpace X] [Fintype I]
    (μ : Measure X) (s : Fin 6 → I → X → ℝ)
    (ij : ∀ c i j, Integrable (fun x => s c i x * s c j x) μ)
    (off : ∀ c i j, i ≠ j → (∫ x, s c i x * s c j x ∂μ) = 0)
    {β : ℝ} (one : ∀ c i, (∫ x, (s c i x)^2 ∂μ) ≤ 216*β^2) :
    (∫ x, (∑ c, ∑ i, s c i x)^2 ∂μ) ≤ 3888*(2*Fintype.card I:ℝ)*β^2 := by
  classical
  have a (c : Fin 6) (x : X) :
      (∑ i, s c i x)^2 = ∑ i, ∑ j, s c i x * s c j x := by
    rw [sq, sum_mul]
    simp_rw [mul_sum]
  have h (c : Fin 6) : Integrable (fun x => (∑ i, s c i x)^2) μ := by
    simp_rw [a]
    exact integrable_finsetSum _ fun i _ => integrable_finsetSum _ fun j _ => ij c i j
  have b (c : Fin 6) : (∫ x, (∑ i, s c i x)^2 ∂μ) ≤ Fintype.card I*(216*β^2) := by
    simp_rw [a]
    rw [integral_finsetSum _ fun i _ => integrable_finsetSum _ fun j _ => ij c i j]
    calc
      _ ≤ ∑ _i : I, 216*β^2 := by
        refine sum_le_sum fun i _ => ?_
        rw [integral_finsetSum _ (fun j _ => ij c i j), sum_eq_single i]
        · simpa only [sq] using one c i
        · exact fun j _ hj => off c i j (Ne.symm hj)
        · simp
      _ = _ := by rw [sum_const, card_univ, nsmul_eq_mul]
  have pt (x : X) : (∑ c, ∑ i, s c i x)^2 ≤ 6*∑ c, (∑ i, s c i x)^2 := by
    have e : (∑ c, ∑ i, s c i x)^2 ≤
        ((univ : Finset (Fin 6)).card : ℝ) * ∑ c, (∑ i, s c i x)^2 :=
      sq_sum_le_card_mul_sum_sq
    simpa using e
  have t := integral_mono_of_nonneg (Filter.Eventually.of_forall fun x => sq_nonneg _)
    ((integrable_finsetSum _ (fun c _ => h c)).const_mul 6) (Filter.Eventually.of_forall pt)
  rw [integral_const_mul, integral_finsetSum _ (fun c _ => h c)] at t
  have u := sum_le_sum (s := univ) fun c _ => b c
  rw [sum_const, card_univ, Fintype.card_fin, nsmul_eq_mul] at u
  norm_num at u
  linarith

/-- Cauchy-Schwarz for a score and a centered likelihood square
root, expressed by their first two moments. -/
theorem affinitySpeed {X : Type*} [MeasurableSpace X] (μ : Measure X)
    [IsProbabilityMeasure μ] (S R : X → ℝ)
    (s : Integrable S μ) (r : Integrable R μ)
    (s2 : Integrable (fun x => S x ^ 2) μ)
    (r2 : Integrable (fun x => R x ^ 2) μ)
    (sr : Integrable (fun x => S x * R x) μ)
    {A D B : ℝ} (zero : (∫ x, S x ∂μ) = 0) (unit : (∫ x, R x^2 ∂μ) = 1)
    (mean : (∫ x, R x ∂μ) = A) (speed : (∫ x, S x * R x ∂μ) = D)
    (hB : 0 < B) (budget : (∫ x, S x^2 ∂μ) ≤ B) :
    D^2 ≤ B*(1-A^2) := by
  have c : Integrable (fun x => (R x - A)^2) μ := by
    simp_rw [sub_sq]
    exact (r2.sub ((r.const_mul 2).mul_const A)).add (integrable_const _)
  have n : (∫ x, (R x - A)^2 ∂μ) = 1-A^2 := by
    simp_rw [sub_sq]
    have ja : Integrable (fun x => 2*R x*A) μ := (r.const_mul 2).mul_const A
    have jb : Integrable (fun x => R x ^ 2 - 2*R x*A) μ := r2.sub ja
    rw [integral_add jb (integrable_const _),
      integral_sub r2 ja, integral_mul_const,
      integral_const_mul, mean, unit, integral_const, probReal_univ, one_smul]
    ring
  have e : (∫ x, S x*(R x - A) ∂μ) = D := by
    simp_rw [mul_sub]
    rw [integral_sub sr (s.mul_const _), integral_mul_const, zero, speed]
    ring
  have isr : Integrable (fun x => S x*(R x-A)) μ := by
    simp_rw [mul_sub]
    exact sr.sub (s.mul_const _)
  have p : Integrable (fun x => D^2*S x^2) μ := s2.const_mul _
  have q : Integrable (fun x => 2*D*B*(S x*(R x-A))) μ := isr.const_mul _
  have h : Integrable (fun x => D^2*S x^2 - 2*D*B*(S x*(R x-A))) μ := p.sub q
  have j : Integrable (fun x => B^2*(R x-A)^2) μ := c.const_mul _
  have l : 0 ≤ ∫ x, D^2*S x^2 - 2*D*B*(S x*(R x-A)) + B^2*(R x-A)^2 ∂μ := by
    apply integral_nonneg
    intro x
    simp only [Pi.zero_apply]
    linarith only [sq_nonneg (D*S x-B*(R x-A))]
  rw [integral_add h j, integral_sub p q, integral_const_mul,
    integral_const_mul, integral_const_mul, n, e] at l
  apply le_of_mul_le_mul_left _ hB
  linarith only [l, mul_le_mul_of_nonneg_left budget (sq_nonneg D)]

#print axioms scoreSum
#print axioms affinitySpeed
end
end Collective

namespace Collective
noncomputable section

/-- For the score after marginalization, orthogonality against the
observed score and the constants follows by differentiation of the
marginal integral. This statement only needs the first identity. -/
theorem scoreProjection {X : Type*} [MeasurableSpace X] (μ : Measure X)
    (S T : X → ℝ) (s : Integrable (fun x => S x ^ 2) μ)
    (t : Integrable (fun x => T x ^ 2) μ)
    (st : Integrable (fun x => S x * T x) μ)
    (h : (∫ x, S x * T x ∂μ) = ∫ x, T x ^ 2 ∂μ) :
    (∫ x, T x ^ 2 ∂μ) ≤ ∫ x, S x ^ 2 ∂μ := by
  have e : (∫ x, 2 * (S x * T x) ∂μ) ≤ ∫ x, S x ^ 2 + T x ^ 2 ∂μ := by
    refine integral_mono (st.const_mul 2) (s.add t) ?_
    intro x
    change 2 * (S x * T x) ≤ S x ^ 2 + T x ^ 2
    linarith [sq_nonneg (S x-T x)]
  rw [integral_const_mul, h, integral_add s t] at e
  linarith

theorem speedBound {A D B : ℝ} (hb : 0 ≤ B) (d : D^2 ≤ B^2*(1-A^2)) :
    |D| ≤ B := by
  rw [← sq_le_sq₀ (abs_nonneg _) hb, sq_abs]
  linarith [mul_nonneg (sq_nonneg B) (sq_nonneg A)]

/-- Relate the cut at v to a strict upper bound on the original
thermal deficit when only a bound on the remaining loss is given. -/
theorem heatBudget {v B δ : ℝ} (A : ℝ → ℝ) (hv : 0 < v) (hb : 0 ≤ B)
    (ct : ContinuousOn A (Set.Icc 0 v)) (df : DifferentiableOn ℝ A (Set.Ioo 0 v))
    (bound : ∀ s ∈ Set.Ioo 0 v, (deriv A s)^2 ≤ B^2*(1-A s^2))
    (tail : 1-A v + v*B < δ) : 1-A 0 < δ := by
  obtain ⟨c, hc, he⟩ := exists_deriv_eq_slope A hv ct df
  have h := (le_abs_self _).trans (speedBound hb (bound c hc))
  rw [he, sub_zero, div_le_iff₀ hv] at h
  linarith

#print axioms scoreProjection
#print axioms speedBound
#print axioms heatBudget
end
end Collective
