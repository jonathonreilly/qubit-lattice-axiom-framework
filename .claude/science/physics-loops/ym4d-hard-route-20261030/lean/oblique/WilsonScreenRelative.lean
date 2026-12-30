import WilsonScreenMixture

/-!
A relative estimate for an arbitrary continuous single-visit
trace. The decay exponent scales as the inverse first power
of 1+640|β|. No lower bound on the norm is assumed.
-/
noncomputable section
open YangMills.Wilson MeasureTheory Finset
namespace ObliqueWilson.Response.Screen
open Overlap.Two Fold Wave

variable {N : ℕ} [NeZero N] (β : ℝ)
attribute [local instance] countable prob
variable {D : Finset (Face N)} {f g : Obs G N}

theorem relative (hn : 2 ≤ N) (sep : spaced D)
    (visits : ∀ p ∈ D, singleVisit p f) (out : ∀ p ∈ D, outside p g) :
    let μ := law G N β
    test μ f g ^ 2 ≤ curve β D.card 0 * (test μ f f * test μ g g) := by
  let μ := law G N β
  dsimp only
  rcases D.eq_empty_or_nonempty with e|⟨p,hp⟩
  · norm_num [e,curve,peak,high]
    exact Orbit.cs β f g
  rw [mul_left_comm]
  apply Orbit.quad ((Wave.square μ).pos _)
  intro t
  have a := mix_bound β hn sep (unit_bound p (visits p hp)) visits out t 0
    (g := 1) (fun _ => zero_le_one) (fun _ _ _ _ _ => rfl)
  have k (v w : Obs G N) : test μ 1 (v*w) = test μ v w := by
    apply integral_congr_ae
    filter_upwards with U
    simp only [ContinuousMap.mul_apply,ContinuousMap.one_apply,one_mul,mul_comm]
  dsimp only at a
  rw [symmetry _ (g*g),symmetry _ (trialQ _ _ _ _ _),trialQ,map_sub,map_add,
    map_smul,map_smul,map_smul,k,k,k] at a
  simp only [smul_eq_mul,pow_zero] at a
  change 0 ≤ test μ f f * t^2 - 2*test μ f g*t + _
  linarith only [a]

theorem speed_bound : baseRate β ≤ Real.exp (-(3/70)*gapStep β) := by
  apply le_trans _ (Real.add_one_le_exp _)
  have h := (choose β).hi
  have a := (choose β).pos
  unfold baseRate meanStep gapStep
  nlinarith

theorem long_word (hn : 2 ≤ N) (sep : spaced D)
    (visits : ∀ p ∈ D, singleVisit p f) (out : ∀ p ∈ D, outside p g) :
    let μ := law G N β
    (∫ U, f U * g U ∂μ)^2 ≤
      4 * Real.exp (-(3/70)*gapStep β*D.card) *
        ((∫ U, f U^2 ∂μ) * (∫ U, g U^2 ∂μ)) := by
  let μ := law G N β
  have a := relative β hn sep visits out
  dsimp only at a
  rw [symmetry _ f g] at a
  have b := fast β D.card 0
  rw [pow_zero,mul_one] at b
  simp only [sq] at a ⊢
  apply a.trans
  apply mul_le_mul_of_nonneg_right _ (mul_nonneg ((Wave.square μ).pos _) ((Wave.square μ).pos _))
  apply b.trans
  rw [mul_comm _ (D.card : ℝ),Real.exp_nat_mul]
  exact mul_le_mul_of_nonneg_left (pow_le_pow_left₀ (by unfold baseRate; positivity)
    (speed_bound β) _) (by norm_num)

#print axioms relative
#print axioms speed_bound
#print axioms long_word
end ObliqueWilson.Response.Screen
