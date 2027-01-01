import Thermal.StripGauge
import Thermal.EraseAll

namespace GapChain.Thermal
open Wilson MeasureTheory
noncomputable section

variable {R : Box}
variable {G : Type*} [Group G] [TopologicalSpace G] [IsTopologicalGroup G]
  [CompactSpace G] [MeasurableSpace G] [BorelSpace G] [SecondCountableTopology G]
  (μ : Measure G) [IsProbabilityMeasure μ] [μ.IsMulLeftInvariant]

theorem right_mean (F : G → ℝ) (hf : Continuous F) (b : G) :
    (∫ x, F (x*b) ∂μ) = ∫ x, F x ∂μ := by
  have hinv (f : G → ℝ) (h : Continuous f) :
      (∫ x, f (x⁻¹) ∂μ) = ∫ x, f x ∂μ := by
    let J (x y : G) := f (x⁻¹*y)
    have hi : Integrable (Function.uncurry J) (μ.prod μ) :=
      Continuous.integrable_of_hasCompactSupport (by unfold Function.uncurry J; fun_prop)
        (HasCompactSupport.of_compactSpace _)
    have h₁ (x : G) : (∫ y, J x y ∂μ) = ∫ y, f y ∂μ :=
      integral_mul_left_eq_self f x⁻¹
    have h₂ (y : G) : (∫ x, J x y ∂μ) = ∫ x, f (x⁻¹) ∂μ := by
      rw [← integral_mul_left_eq_self (μ := μ) (fun x => J x y) y]
      simp [J,mul_assoc]
    have he := integral_integral_swap (f := J) hi
    simpa only [h₁,h₂,integral_const,probReal_univ,one_smul] using he.symm
  rw [← hinv (fun x => F (x*b)) (by fun_prop),← hinv F hf,
    ← integral_mul_left_eq_self (μ := μ) (fun x => F (x⁻¹*b)) b]
  simp [mul_assoc]

def endGauge (k : PairFn (Slice R)) :=
  ∀ x y g, k (x,gaugeAction R (y,g)) = k (x,y)

theorem cylinder_endGauge (β : ℝ) (R : Box) (t : ℕ) : endGauge (cylinder β R t) := by
  have he : endGauge (transferKernel β R) := by
    intro x y g
    let a := gaugeAction R
    let w := halfWeight β R
    let k := temporal β R
    change w x * w (gaugeAction R (y,g)) * (∫ h, k (x,a (a (y,g),h)) ∂gaugeHaar R) =
      w x * w y * (∫ h, k (x,a (y,h)) ∂gaugeHaar R)
    rw [magnetic_half,← right_mean (gaugeHaar R) (fun h => k (x,a (y,h))) (by fun_prop) g]
    simp only [a,w,gauge_mul]
  cases t with
  | zero => exact he
  | succ t =>
    intro x y g
    rw [cylinder_succ,cylinder_succ]
    exact integral_congr_ae (ae_of_all _ fun u =>
      congrArg (fun a => cylinder β R t (x,u) * a) (he u y g))

theorem hidden_endGauge {k : PairFn (Slice R)} (hk : endGauge k) (e : Edge R) :
    endGauge (hidden e k) := by
  intro x y g
  let b := g e.1
  let F (h : SU2) := k (put e h (x,y)) ^ 2
  have hf : Continuous F := by unfold F put; fun_prop
  have he (h : SU2) :
      k (put e h (x,gaugeAction R (y,g))) ^ 2 = F (b⁻¹*h*b) := by
    have ha : put e h (x,gaugeAction R (y,g)) =
        (x,gaugeAction R (((rotateLink e (b⁻¹*h*b))⁻¹*y),g)) := by
      refine Prod.ext ?_ ?_
      · rfl
      funext j
      by_cases hj : j = e
      · subst j
        simp [put,hideAt,gaugeAction,rotateLink,b,mul_assoc]
      simp [put,hideAt,gaugeAction,rotateLink,hj]
    rw [ha,hk]
    rfl
  change √(∫ h, k (put e h (x,gaugeAction R (y,g))) ^ 2 ∂linkHaar) = √(∫ h, F h ∂linkHaar)
  simp_rw [he]
  rw [integral_mul_left_eq_self (μ := linkHaar) (fun h => F (h*b)) b⁻¹,
    right_mean linkHaar F hf b]

theorem hide_endGauge {k : PairFn (Slice R)} (hk : endGauge k) (s : List (Edge R)) :
    endGauge (hideAll s k) := by
  induction s generalizing k with
  | nil => exact hk
  | cons e s ih => exact ih (hidden_endGauge hk e)

#print axioms right_mean
#print axioms cylinder_endGauge
#print axioms hidden_endGauge
#print axioms hide_endGauge
end
end GapChain.Thermal
