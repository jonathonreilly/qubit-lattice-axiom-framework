import RadiusRelativeAnchor

/-! The periodic return contribution is exponentially small relative to the reference even for couplings approaching zero faster than any fixed rate. -/
noncomputable section
open MeasureTheory YangMills.Wilson Finset
namespace ObliqueWilson.Time.Staple.Radius
open Fold Wave Information Response Shear
open Strip _root_.ObliqueWilson.Time.Staple.Binary
attribute [local instance] Response.countable Response.prob
variable {N : ℕ} [NeZero N] (β : ℝ) {f : Obs G N}

namespace Channel
open Shear.Smear Shear.Probe Shear.Probe.LocalTime Filter Topology
variable (L : Mesh)

open Shear.Ward.Arm

theorem absorb {x q A : ℝ} (h : 2 ≤ q) (a : 0 ≤ A)
    {s K T : ℕ} (cost : 1 ≤ q^(K*s) * x)
    (v : A * q^((K+2)*s) < q^T) :
    A / q^T ≤ rate s ^ 2 * x := by
  have qp : 0 < q := by linarith
  have e : (4:ℝ)^s ≤ q^(2*s) := by
    rw [pow_mul]
    exact pow_le_pow_left₀ (by norm_num) (by nlinarith) _
  have w := mul_le_mul_of_nonneg_right e (mul_nonneg a (pow_nonneg qp.le (K*s)))
  rw [add_mul,pow_add] at v
  rw [rate_sq,one_div,inv_mul_eq_div,div_le_div_iff₀ (by positivity) (by positivity)]
  apply le_of_mul_le_mul_right _ (pow_pos qp (K*s))
  linarith only [v,w,mul_le_mul_of_nonneg_left cost (pow_pos qp T).le]

theorem paid : ∀ᶠ n in atTop, L.β n ≤ 1/64000 → 0 < unit L n →
    ∃ q : ℝ, 2 ≤ q ∧ 16000*|L.β n| * q ≤ 1 ∧
      16 * (side L n:ℝ)^4 / q^(L.B n-2*step L n) ≤ rate (step L n)^2 * unit L n := by
  obtain ⟨K,k⟩ := anchor_price L
  filter_upwards [k,Averages.deep L one_pos (K+2)] with n p d
  intro h e
  obtain ⟨q,t,c,b⟩ := p h e
  refine ⟨q,t,c,absorb t (by positivity) b ?_⟩
  simpa only [one_mul] using d q t

#print axioms absorb
#print axioms paid
end Channel
end ObliqueWilson.Time.Staple.Radius
