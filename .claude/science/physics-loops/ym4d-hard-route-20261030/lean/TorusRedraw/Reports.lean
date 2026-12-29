import Mathlib

/-! A sequential lower bound on the cost of a wall redraw.
μ is the original law. Each ν i changes the conditional law of just
the next report. Orthogonality is always taken in the original law.
There is no independence hypothesis on the reports. -/

open MeasureTheory Finset
namespace TorusRedraw.Reports

variable {Ω : Type*} [MeasurableSpace Ω]

noncomputable def error (μ : Measure Ω) (F G : Ω → ℝ) :=
  ∫ x, (F x - G x)^2 ∂μ

structure Reveal (μ : Measure Ω) (F : Ω → ℝ) (P : ℕ → Ω → ℝ) (n : ℕ) : Prop where
  residual : ∀ i ≤ n, Integrable (fun x => (F x - P i x)^2) μ
  step : ∀ i < n, Integrable (fun x => (P (i+1) x - P i x)^2) μ
  cross : ∀ i < n, Integrable (fun x => (F x - P (i+1) x) * (P (i+1) x - P i x)) μ
  orth : ∀ i < n, (∫ x, (F x - P (i+1) x) * (P (i+1) x - P i x) ∂μ) = 0

variable {μ : Measure Ω} {F : Ω → ℝ} {P : ℕ → Ω → ℝ} {n : ℕ}

theorem Reveal.account (h : Reveal μ F P n) :
    (∑ i ∈ range n, error μ (P (i+1)) (P i)) + error μ F (P n) = error μ F (P 0) := by
  have changeAt (i : ℕ) (hi : i < n) :
      error μ (P (i+1)) (P i) + error μ F (P (i+1)) = error μ F (P i) := by
    have a : Integrable (fun x => (P (i+1) x - P i x)^2 + (F x - P (i+1) x)^2) μ :=
      (h.step i hi).add (h.residual _ hi)
    unfold error
    rw [show (fun x => (F x - P i x)^2) =
        (fun x => (P (i+1) x - P i x)^2 + (F x - P (i+1) x)^2 +
          2*((F x - P (i+1) x) * (P (i+1) x - P i x))) by funext x; ring]
    rw [integral_add a ((h.cross i hi).const_mul 2),
      integral_add (h.step i hi) (h.residual _ hi), integral_const_mul, h.orth i hi]
    ring
  have t (j : ℕ) (hj : j ≤ n) :
      (∑ i ∈ range j, error μ (P (i+1)) (P i)) + error μ F (P j) = error μ F (P 0) := by
    induction j with
    | zero => simp
    | succ j ih =>
      rw [sum_range_succ, add_assoc, changeAt j hj]
      exact ih (by omega)
  exact t n le_rfl

theorem lower {ν : Measure Ω} {a : ℝ} (ha : 0 ≤ a) (dom : ENNReal.ofReal a • ν ≤ μ)
    {f g : Ω → ℝ} (ints : Integrable (fun x => (f x - g x)^2) μ) :
    a * error ν f g ≤ error μ f g := by
  have h := integral_mono_measure dom (show 0 ≤ᵐ[μ] (fun x => (f x - g x)^2) from
    Filter.Eventually.of_forall fun _ => sq_nonneg _) ints
  rw [integral_smul_measure, ENNReal.toReal_ofReal ha, smul_eq_mul] at h
  exact h

theorem Reveal.compare (h : Reveal μ F P n) (ν : ℕ → Measure Ω)
    {a : ℝ} (ha : 0 ≤ a) (dom : ∀ i < n, ENNReal.ofReal a • ν i ≤ μ) :
    a * (∑ i ∈ range n, error (ν i) (P (i+1)) (P i)) + error μ F (P n) ≤
      error μ F (P 0) := by
  rw [← h.account, mul_sum]
  refine add_le_add ?_ le_rfl
  refine sum_le_sum fun i hi => ?_
  exact lower ha (dom _ (mem_range.mp hi)) (h.step _ (mem_range.mp hi))

#print axioms Reveal.account
#print axioms Reveal.compare

end TorusRedraw.Reports
