import Thermal.Vacuum

/-! Integrating an odd function against a positive weight. Each
involution changes a separate factor in the weight. -/

namespace GapChain.Thermal
open MeasureTheory
noncomputable section

variable {X I : Type*} [Group X] [TopologicalSpace X] [IsTopologicalGroup X]
  [CompactSpace X] [MeasurableSpace X] [BorelSpace X]

def asymmetry (w : C(X, ℝ)) (a x : X) := (w x - w (a*x)) / (w x + w (a*x))

omit [IsTopologicalGroup X] [CompactSpace X] [MeasurableSpace X] [BorelSpace X] in
theorem asymmetry_le (w : C(X, ℝ)) (a : X) (ha : a*a = 1)
    (hw : ∀ x, 0 < w x) (m : ℝ)
    (h : ∀ x, m * w x ≤ w (a*x)) (x : X) :
    |asymmetry w a x| ≤ Real.exp (-m) := by
  have hh := h (a*x)
  rw [← mul_assoc,ha,one_mul] at hh
  have hp : 0 < w x + w (a*x) := add_pos (hw _) (hw _)
  have hm : m ≤ 1 := by
    apply le_of_mul_le_mul_right _ hp
    linarith only [h x,hh]
  unfold asymmetry
  rw [abs_div,abs_of_pos hp]
  refine le_trans ?_ (Real.add_one_le_exp (-m))
  rw [div_le_iff₀ hp,abs_le]
  constructor <;> linarith only [h x,hh,mul_le_mul_of_nonneg_right hm (hw x).le,
    mul_le_mul_of_nonneg_right hm (hw (a*x)).le]

theorem asymmetry_identity (μ : Measure X) [IsProbabilityMeasure μ] [μ.IsMulLeftInvariant]
    (w : C(X, ℝ)) (hw : ∀ x, 0 < w x) (a : I → X)
    (ha : ∀ i, a i * a i = 1)
    (hi : ∀ i j, i ≠ j → ∀ x, w (a i*x) * w (a j*x) = w x * w (a i*(a j*x)))
    (f : C(X, ℝ)) (hf : ∀ i x, f (a i*x) = -f x) (s : Finset I) :
    (∫ x, w x * f x ∂μ) = ∫ x, w x * f x * ∏ i ∈ s, asymmetry w (a i) x ∂μ := by
  classical
  have hc (i : I) : Continuous (asymmetry w (a i)) := by
    unfold asymmetry
    exact (by fun_prop : Continuous (fun x => w x - w (a i*x))).div
      (by fun_prop) fun x => (add_pos (hw _) (hw _)).ne'
  induction s using Finset.induction_on with
  | empty => simp
  | insert j s hj ih =>
    let P (x : X) := ∏ i ∈ s, asymmetry w (a i) x
    have hp : Continuous P := continuous_finsetProd _ fun i _ => hc i
    have he (x : X) : P (a j*x) = P x := by
      refine Finset.prod_congr rfl fun i h => ?_
      have hh := hi i j (by rintro rfl; contradiction) x
      unfold asymmetry
      rw [div_eq_div_iff (add_pos (hw _) (hw _)).ne' (add_pos (hw _) (hw _)).ne']
      linarith only [hh]
    let A (x : X) := w x * f x * P x
    let B (x : X) := w x * f x * (asymmetry w (a j) x * P x)
    have hA : Integrable A μ := Continuous.integrable_of_hasCompactSupport
      (by unfold A; fun_prop) (HasCompactSupport.of_compactSpace _)
    have hB : Integrable B μ := Continuous.integrable_of_hasCompactSupport
      (by unfold B; have := hc j; fun_prop) (HasCompactSupport.of_compactSpace _)
    simp_rw [Finset.prod_insert hj]
    rw [ih]
    change (∫ x, A x ∂μ) = ∫ x, B x ∂μ
    rw [← sub_eq_zero,← integral_sub hA hB]
    apply integral_eq_zero_of_mul_left_eq_neg (g := a j)
    intro x
    simp only [A,B,he,hf,asymmetry,← mul_assoc (a j) (a j),ha,one_mul]
    rw [add_comm (w (a j*x)) (w x)]
    have hx := (add_pos (hw x) (hw (a j*x))).ne'
    field_simp
    ring

theorem asymmetry_bound (μ : Measure X) [IsProbabilityMeasure μ] [μ.IsMulLeftInvariant]
    (w : C(X, ℝ)) (hw : ∀ x, 0 < w x) (a : I → X)
    (ha : ∀ i, a i * a i = 1)
    (hi : ∀ i j, i ≠ j → ∀ x, w (a i*x) * w (a j*x) = w x * w (a i*(a j*x)))
    (f : C(X, ℝ)) (hf : ∀ i x, f (a i*x) = -f x) (s : Finset I)
    (m : I → ℝ) (h : ∀ i x, m i * w x ≤ w (a i*x)) :
    (∫ x, w x * f x ∂μ) ≤ Real.exp (-(∑ i ∈ s, m i)) * ∫ x, w x * |f x| ∂μ := by
  rw [asymmetry_identity μ w hw a ha hi f hf s,← integral_const_mul]
  have hc (i : I) : Continuous (asymmetry w (a i)) := by
    unfold asymmetry
    exact (by fun_prop : Continuous (fun x => w x - w (a i*x))).div
      (by fun_prop) fun x => (add_pos (hw _) (hw _)).ne'
  have hp : Continuous (fun x => ∏ i ∈ s, asymmetry w (a i) x) :=
    continuous_finsetProd _ fun i _ => hc i
  apply integral_mono
    (Continuous.integrable_of_hasCompactSupport (by fun_prop) (HasCompactSupport.of_compactSpace _))
    (Continuous.integrable_of_hasCompactSupport (by fun_prop) (HasCompactSupport.of_compactSpace _))
  intro x
  refine le_trans (le_abs_self _) ?_
  simp only [abs_mul,abs_of_pos (hw x), Finset.abs_prod]
  rw [mul_comm (Real.exp _),← Finset.sum_neg_distrib,Real.exp_sum]
  exact mul_le_mul_of_nonneg_left (Finset.prod_le_prod (fun i _ => abs_nonneg _)
    fun i _ => asymmetry_le w _ (ha i) hw _ (h i) x) (mul_nonneg (hw x).le (abs_nonneg _))

#print axioms asymmetry_le
#print axioms asymmetry_identity
#print axioms asymmetry_bound
end
end GapChain.Thermal
