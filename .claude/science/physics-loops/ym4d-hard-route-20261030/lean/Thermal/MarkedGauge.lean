import Thermal.MarkedTrace

namespace GapChain.Thermal
open Wilson Kernel MeasureTheory
noncomputable section

variable {R : Box}

def markedMean (β : ℝ) (R : Box) (n : ℕ) : PairFn (Slice R) →ₗ[ℝ] ℝ :=
  (markedCycle β R n).comp (sandwich (gaugeHaar R) (gaugeAction R) (halfWeight β R)).toLinearMap

theorem marked_gram {β : ℝ} (hb : 0 ≤ β) (n : ℕ) {p : PairFn (Slice R)}
    (hp : p ∈ closure {q | FiniteGram q}) : 0 ≤ markedMean β R n p :=
  marked_positive hb n _ (positive_sandwich _ _ _ _ hp)

theorem marked_temporal (β : ℝ) (R : Box) (n : ℕ) :
    markedMean β R n (temporal β R) = Z β (n+2) R := by
  have h := marked_total β R n
  rw [transferKernel_eq_sandwich] at h
  exact h

theorem marked_order (β : ℝ) (n : ℕ) {p q : PairFn (Slice R)}
    (h : ∀ x y, p (x,y) ≤ q (x,y)) : markedMean β R n p ≤ markedMean β R n q := by
  let a := gaugeAction R
  let b := sandwich (gaugeHaar R) a (halfWeight β R)
  refine marked_mono β n (p := b p) (q := b q) ?_
  intro x y
  let v (g : Gauges R × Gauges R) := (a (x,g.1),a (y,g.2))
  have hi (f : PairFn (Slice R)) :
      Integrable (fun g => f (v g)) ((gaugeHaar R).prod (gaugeHaar R)) :=
    Continuous.integrable_of_hasCompactSupport (by unfold v; fun_prop)
      (HasCompactSupport.of_compactSpace _)
  have hw : 0 ≤ gram (halfWeight β R) (x,y) := mul_nonneg (Real.exp_pos _).le (Real.exp_pos _).le
  exact mul_le_mul_of_nonneg_left (integral_mono (hi p) (hi q) fun _ => h _ _) hw

theorem marked_invariant (β : ℝ) (q : PairFn (Slice R))
    (hq : ∀ x y h, q (gaugeAction R (x,h),gaugeAction R (y,h)) = q (x,y)) (x y : Slice R) :
    sandwich (gaugeHaar R) (gaugeAction R) (halfWeight β R) q (x,y) =
    gram (halfWeight β R) (x,y) * ∫ h, q (x,gaugeAction R (y,h)) ∂gaugeHaar R := by
  let a := gaugeAction R
  let ν := gaugeHaar R
  change _ * (∫ p : Gauges R × Gauges R, q (a (x,p.1),a (y,p.2)) ∂ν.prod ν) = _ * _
  congr 1
  have hi : Integrable (fun p : Gauges R × Gauges R => q (a (x,p.1),a (y,p.2))) (ν.prod ν) :=
    Continuous.integrable_of_hasCompactSupport (by fun_prop) (HasCompactSupport.of_compactSpace _)
  rw [integral_prod _ hi]
  have he (g : Gauges R) :
      (∫ h, q (a (x,g),a (y,h)) ∂ν) = ∫ h, q (x,a (y,h)) ∂ν := by
    rw [← integral_mul_left_eq_self (μ := ν) (fun h => q (a (x,g),a (y,h))) g]
    exact integral_congr_ae (ae_of_all _ fun h => by
      dsimp only [a]
      rw [← gauge_mul,hq])
  simp only [he,integral_const,probReal_univ,one_smul]
  rfl

#print axioms marked_gram
#print axioms marked_temporal
#print axioms marked_order
#print axioms marked_invariant
end
end GapChain.Thermal
