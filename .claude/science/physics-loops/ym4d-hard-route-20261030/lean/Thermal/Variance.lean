import Thermal.HaarVariance

namespace GapChain.Thermal
open Wilson MeasureTheory
noncomputable section
variable {R : Box}

def spread (β : ℝ) := Real.exp (-12*β) * traceMoment

theorem spread_pos (β : ℝ) : 0 < spread β := mul_pos (Real.exp_pos _) traceMoment_pos

theorem variance {β : ℝ} (hb : 0 ≤ β) {u : C(Slice R, ℝ)}
    (hp : ∀ x, 0 ≤ u x) (hm : ‖transfer β R‖ * ‖trial u‖^2 ≤ form β u u)
    (e : Edge R) (F : C(Slice R, ℝ))
    (he : ∀ x, ∃ a : SU2, ∀ g : SU2, F (rotateLink e g * x) = halfTrace (g*a))
    (α : ℝ) :
    spread β * ‖trial u‖^2 ≤ ‖trial ((F - ContinuousMap.const _ α) * u)‖^2 := by
  let G := F - ContinuousMap.const _ α
  let c := Real.exp (-12*β)
  let J (g : SU2) (x : Slice R) := G (rotateLink e g * x)^2 * (c*u x^2)
  have hc : 0 < c := Real.exp_pos _
  have hi : Integrable (Function.uncurry J) (linkHaar.prod (sliceHaar R)) := by
    have hr := rotate_continuous e
    apply Continuous.integrable_of_hasCompactSupport _ (HasCompactSupport.of_compactSpace _)
    unfold Function.uncurry J
    fun_prop
  have h (g : SU2) : (∫ x, J g x ∂sliceHaar R) ≤ ‖trial (G*u)‖^2 := by
    rw [trial_norm,← integral_mul_left_eq_self (fun x => (G*u) x ^ 2) (rotateLink e g)]
    refine integral_mono_ae (Continuous.integrable_of_hasCompactSupport
      (by unfold J; fun_prop) (HasCompactSupport.of_compactSpace _))
      (Continuous.integrable_of_hasCompactSupport (by fun_prop) (HasCompactSupport.of_compactSpace _)) ?_
    filter_upwards [top_single hb hp hm e g] with x hx
    rw [ContinuousMap.mul_apply,mul_pow]
    have hsq := pow_le_pow_left₀ (mul_nonneg (Real.exp_pos _).le (hp x)) hx 2
    rw [mul_pow,sq (Real.exp _),← Real.exp_add,show -6*β + -6*β = -12*β by ring] at hsq
    exact mul_le_mul_of_nonneg_left hsq (sq_nonneg _)
  have hh := integral_mono hi.integral_prod_left (integrable_const _) h
  dsimp only [Function.uncurry] at hh
  rw [integral_integral_swap (f := J) hi,integral_const,probReal_univ,one_smul] at hh
  refine le_trans ?_ hh
  rw [trial_norm,← integral_const_mul]
  refine integral_mono (Continuous.integrable_of_hasCompactSupport (by fun_prop)
    (HasCompactSupport.of_compactSpace _)) hi.integral_prod_right fun x => ?_
  obtain ⟨a,ha⟩ := he x
  simp only [J,G,ContinuousMap.sub_apply,ContinuousMap.const_apply,ha,integral_mul_const]
  exact le_trans (le_of_eq (by unfold spread c; ring))
    (mul_le_mul_of_nonneg_right (haar_variance α a) (mul_nonneg hc.le (sq_nonneg _)))

#print axioms spread_pos
#print axioms variance
end
end GapChain.Thermal
