import WilsonShearFourier

/-! Pointwise limit along any sequence of lattice modes. There is
no assumption here of convergence of the Wilson spectral measures. -/
noncomputable section
open MeasureTheory YangMills.Wilson Finset
namespace ObliqueWilson.Time.Shear
open Fold Wave Response Columns
attribute [local instance] Response.countable Response.prob
variable {N : ℕ} [NeZero N] (β : ℝ)
namespace Smear
variable {t B : ℕ}

open Filter Topology

def denom (r : ℝ) (k : Fin 3 → ℝ) := ∏ i, (1+(r*k i)^2)

theorem denom_one (r : ℝ) (k : Fin 3 → ℝ) : 1 ≤ denom r k :=
  one_le_prod (fun _ _ => le_add_of_nonneg_right (sq_nonneg _))

theorem mode {t : ℕ → ℕ} {z : ℕ → ℂ} {x : ℝ}
    (small : Tendsto z atTop (𝓝 0))
    (scale : Tendsto (fun n => (t n:ℂ) * z n) atTop (𝓝 ((x:ℂ)*Complex.I))) :
    Tendsto (fun n => Complex.normSq (factor (t n) (Complex.exp (z n))))
      atTop (𝓝 (1+x^2)) := by
  let f := Function.update (fun y : ℂ => (Complex.exp y - Complex.exp 0) / (y - 0))
    0 (Complex.exp 0)
  have h : Tendsto f (𝓝 0) (𝓝 1) := by
    have c : ContinuousAt f 0 := (Complex.hasDerivAt_exp 0).continuousAt_div
    simpa [ContinuousAt,show f 0 = 1 by simp [f]] using c
  have eq (n : ℕ) : factor (t n) (Complex.exp (z n)) = 1-(t n:ℂ)*z n*f (z n) := by
    by_cases a : z n = 0
    · simp [factor,a]
    · simp only [factor,f,Function.update_of_ne a,Complex.exp_zero,sub_zero]
      field_simp
      ring
  have u := tendsto_const_nhds (x:=(1:ℂ)) |>.sub (scale.mul (h.comp small))
  have b : Complex.normSq (1-(x:ℂ)*Complex.I*1) = 1+x^2 := by
    simp [Complex.normSq_apply,pow_two]
  simp only [eq]
  rw [← b]
  exact Complex.continuous_normSq.continuousAt.tendsto.comp u

theorem power_limit (N t : ℕ → ℕ) [∀ n, NeZero (N n)]
    (z : ℕ → Fin 3 → ℂ) (r : ℝ) (k : Fin 3 → ℝ)
    (root : ∀ n i, Complex.exp (z n i) ^ N n = 1)
    (small : ∀ i, Tendsto (fun n => z n i) atTop (𝓝 0))
    (scale : ∀ i, Tendsto (fun n => (t n:ℂ) * z n i) atTop
      (𝓝 (((r*k i:ℝ):ℂ)*Complex.I))) :
    Tendsto (fun n => ‖transform (N n) (t n) (fun i => Complex.exp (z n i))‖ ^ 2)
      atTop (𝓝 (denom r k)⁻¹) := by
  simp only [fun n => power (N:=N n) (t n) (fun i => Complex.exp (z n i)) (root n)]
  apply Filter.Tendsto.inv₀ _ (show denom r k ≠ 0 by linarith [denom_one r k])
  unfold denom
  exact tendsto_finsetProd _ (fun i _ => mode (t:=t) (small i) (scale i))

#print axioms denom_one
#print axioms mode
#print axioms power_limit
end Smear
end ObliqueWilson.Time.Shear
