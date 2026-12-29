import Overlap

/-! A uniform conditional second moment bound that needs no
marked-plaquette input. -/
open MeasureTheory Real Finset
open scoped RealInnerProductSpace
namespace Separation
noncomputable section

theorem oneRatio {β : ℝ} (hb : 0 ≤ β) (h v : Four) (hv : ‖v‖ ≤ 2)
    (s : Four) (hs : ‖s‖ = 1) :
    exp (β * ⟪h,s⟫) ≤ exp (2*β) * exp (β * ⟪h+v,s⟫) ∧
    exp (β * ⟪h+v,s⟫) ≤ exp (2*β) * exp (β * ⟪h,s⟫) := by
  have e : |⟪v,s⟫| ≤ 2 := (abs_real_inner_le_norm v s).trans (by rwa [hs,mul_one])
  rw [← exp_add, ← exp_add, exp_le_exp, exp_le_exp, inner_add_left]
  rw [abs_le] at e
  constructor <;> nlinarith

theorem normalizedRatio {x y a b β : ℝ} (hx : 0 ≤ x) (ha : 0 < a) (hb : 0 < b)
    (s : x ≤ exp (2*β)*y) (z : b ≤ exp (2*β)*a) :
    x/a ≤ exp (4*β)*(y/b) := by
  rw [← mul_div_assoc, div_le_div_iff₀ ha hb]
  calc
    _ ≤ x * (exp (2*β)*a) := mul_le_mul_of_nonneg_left z hx
    _ ≤ exp (2*β)*y * (exp (2*β)*a) := mul_le_mul_of_nonneg_right s (by positivity)
    _ = _ := by
      rw [show 4*β = 2*β+2*β by ring, exp_add]
      ring

theorem secondMoment {X : Type*} [MeasurableSpace X] (μ : Measure X)
    {L : X → ℝ} {C : ℝ} (ip : Integrable L μ)
    (isq : Integrable (fun x => L x ^ 2) μ) (mass : ∫ x, L x ∂μ = 1)
    (hl : ∀ᵐ x ∂μ, 0 ≤ L x ∧ L x ≤ C) :
    (∫ x, L x ^ 2 ∂μ) ≤ C := by
  calc
    _ ≤ (∫ x, C * L x ∂μ) := by
      refine integral_mono_ae isq (ip.const_mul _) ?_
      filter_upwards [hl] with x hx
      rw [sq]
      exact mul_le_mul_of_nonneg_right hx.2 hx.1
    _ = _ := by rw [integral_const_mul, mass, mul_one]

theorem maskSum {ι : Type*} [Fintype ι] (u : Finset ι → ℝ)
    (K : ι → ℝ) {θ C : ℝ}
    (hc : 0 ≤ C) (hK : ∀ i, 0 ≤ K i ∧ K i ≤ C)
    (hu : ∀ s, 0 ≤ u s ∧ u s ≤ θ^s.card) :
    (∑ s ∈ (univ : Finset ι).powerset, (u s)^2 * ∏ i ∈ s, K i) ≤
      exp (Fintype.card ι * (θ^2*C)) := by
  classical
  calc
    _ ≤ ∑ s ∈ (univ : Finset ι).powerset, ∏ _i ∈ s, (θ^2*C) := by
      refine sum_le_sum fun s _ => ?_
      have b : (∏ i ∈ s, K i) ≤ ∏ _i ∈ s, C :=
        prod_le_prod (fun i _ => (hK i).1) (fun i _ => (hK i).2)
      have a := mul_le_mul (pow_le_pow_left₀ (hu s).1 (hu s).2 2) b
        (prod_nonneg fun i _ => (hK i).1) (sq_nonneg _)
      rw [prod_const, ← pow_mul, Nat.mul_comm, pow_mul] at a
      rw [prod_const, mul_pow]
      exact a
    _ = ∏ _i : ι, (1+θ^2*C) := by rw [prod_one_add]
    _ ≤ ∏ _i : ι, exp (θ^2*C) := by
      refine prod_le_prod (fun _ _ => by positivity) ?_
      exact fun _ _ => by linarith [Real.add_one_le_exp (θ^2*C)]
    _ = _ := by rw [prod_const, card_univ, Real.exp_nat_mul]

#print axioms oneRatio
#print axioms normalizedRatio
#print axioms secondMoment
#print axioms maskSum
end
end Separation
