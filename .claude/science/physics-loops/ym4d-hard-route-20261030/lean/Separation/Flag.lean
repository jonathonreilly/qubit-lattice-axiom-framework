import Variance

/-! On each observation, accepting a completion from a common proposal
with probability at least three quarters gives an overlap lower bound.
The acceptance probabilities can depend on the true missing links. -/
open MeasureTheory
namespace Separation
noncomputable section
variable {X Y : Type*} [MeasurableSpace X] [MeasurableSpace Y]

theorem accepted (ρ : Measure X) [IsProbabilityMeasure ρ] {p q : X → ℝ}
    (ip : Integrable p ρ) (iq : Integrable q ρ)
    (hi : Integrable (fun x => min (p x) (q x)) ρ)
    (up : ∀ x, p x ≤ 1) (uq : ∀ x, q x ≤ 1)
    (hp : 3/4 ≤ ∫ x, p x ∂ρ) (hq : 3/4 ≤ ∫ x, q x ∂ρ) :
    1/2 ≤ ∫ x, min (p x) (q x) ∂ρ := by
  have b : (∫ x, p x + q x ∂ρ) ≤ ∫ x, min (p x) (q x) + 1 ∂ρ := by
    refine integral_mono (ip.add iq) (hi.add (integrable_const _)) fun x => ?_
    change p x + q x ≤ min (p x) (q x) + 1
    cases le_total (p x) (q x) with
    | inl h => rw [min_eq_left h]; linarith [uq x]
    | inr h => rw [min_eq_right h]; linarith [up x]
  rw [integral_add ip iq, integral_add hi (integrable_const _)] at b
  simp only [integral_const, probReal_univ, one_smul] at b
  linarith

/-- Conditional on any retained observation and the pass bit. ν is the
law of original slices on that fibre, ρ is the common refill proposal,
w is the conditional probability of accepting the completed triple.
Subtract the same constant from the original and refilled readings. -/
theorem passRisk (ρ : Measure X) [IsProbabilityMeasure ρ]
    (ν : Measure Y) [IsProbabilityMeasure ν]
    (w : Y → X → ℝ) (f : X → ℝ) (q : Y → ℝ)
    (nz : ∀ y, 0 ≤ w y) (up : ∀ y x, w y x ≤ 1)
    (iw : ∀ y, Integrable (w y) ρ)
    (im : ∀ y z, Integrable (fun x => min (w y x) (w z x)) ρ)
    (acc : ∀ y, 3/4 ≤ ∫ x, w y x ∂ρ)
    (iq : Integrable q ν) (isq : Integrable (fun y => (q y)^2) ν)
    (hq : (∫ y, q y ∂ν) = 0)
    (int : ∀ y, Integrable (errorTerm (w y) f (q y)) ρ)
    (id : Integrable (fun y => ∫ x, errorTerm (w y) f (q y) x ∂ρ) ν) :
    (∫ y, (q y)^2 ∂ν) ≤ 4 * ∫ y, ∫ x, errorTerm (w y) f (q y) x ∂ρ ∂ν := by
  have a := averageRisk ν iq isq id hq (fun y z =>
    pairRisk ρ (nz y) (nz z) (im y z) (int y) (int z)
      (accepted ρ (iw y) (iw z) (im y z) (up y) (up z) (acc y) (acc z)))
  linarith

/-- Transfer the two estimates from the joint law. inc is the mean
squared one-step increment, K is the likelihood cutoff, and tail
bounds the second moment of a neighbouring reading on rejections. -/
theorem flagBound {inc K tail risk pass fail : ℝ}
    (hg : pass ≤ 4*risk)
    (hi : risk ≤ 2*inc + 2*K*inc)
    (hb : fail / 4 ≤ 2*inc + 2*tail) :
    pass + fail ≤ (16+8*K)*inc + 8*tail := by linarith

/-- The variational predictor using only the kept data and pass flag
has norm independent of any pointwise bound on the original test. -/
theorem maskBudget {inc K tail risk pass fail B : ℝ}
    (hk : 0 < K) (hg : pass ≤ 4*risk)
    (hi : risk ≤ 2*inc + 2*K*inc)
    (hb : fail / 4 ≤ 2*inc + 2*tail)
    (hm : K*tail ≤ B) :
    pass + fail ≤ (16+8*K)*inc + 8*B/K := by
  have e := flagBound hg hi hb
  rw [mul_div_assoc]
  linarith [(le_div_iff₀ hk).mpr (show tail*K ≤ B by linarith)]

#print axioms accepted
#print axioms passRisk
#print axioms flagBound
#print axioms maskBudget
end
end Separation
