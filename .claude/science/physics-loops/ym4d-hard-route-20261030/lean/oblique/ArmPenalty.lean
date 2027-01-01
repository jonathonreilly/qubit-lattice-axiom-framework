import ArmNormalization

/-! The Haar trial must fail if the total normalization has
any fixed exponential upper bound in lattice time. -/
noncomputable section
open MeasureTheory YangMills.Wilson Finset
namespace ObliqueWilson.Time.Shear.Ward
open Fold Wave Response Columns Information Information.Junction Overlap.Two
attribute [local instance] Response.countable Response.prob
namespace Arm
variable {N : ℕ} [NeZero N] (β : ℝ)

open Smear Probe Probe.LocalTime StressCharge Filter Topology
open Probe.LocalTime.Recovery
variable (L : Mesh)

namespace Mixing
variable {α : Type*} [MeasurableSpace α] (p : FaceRay.Data α)
variable (g : Tables p L (Circle.localBlock L)) (ok : Probe.LocalTime.Aligned L)
  (live : 0 < (p.u 1).V)
variable {w : ℕ → ℝ} {x : ℝ} (hx : 0 < x)
  (match₁ : Tendsto (fun n => w n * lag L (Circle.localBlock L) n 1) atTop (𝓝 x))

include g ok live hx match₁

theorem penalty {K : ℕ} {C : ℝ}
    (growth : ∀ᶠ n in atTop, w n * L.Z n ^ 2 * L.β n ^ 2 ≤ C * 2^(K*step L n)) :
    Raw.Diverging L := by
  have h := away L p g ok live hx match₁ growth
  refine tendsto_atTop.2 fun c => ?_
  filter_upwards [h,(Raw.large_side L).eventually_ge_atTop (76800*64000^2*c),
    (Raw.large_side L).eventually_ge_atTop 1] with n a m u
  have v := le_self_pow₀ u (by decide : (3:ℕ) ≠ 0)
  have b := mul_le_mul_of_nonneg_left (pow_le_pow_left₀ (by norm_num) a.le 2)
    (show 0 ≤ (side L n:ℝ)^3 by positivity)
  unfold Raw.factor
  linarith only [v,b,m]

theorem unavoidable {K : ℕ} {C : ℝ}
    (growth : ∀ᶠ n in atTop, w n * L.Z n ^ 2 * L.β n ^ 2 ≤ C * 2^(K*step L n))
    (j : ℕ) (M : ℝ) : ∀ᶠ n in atTop, ∀ A : Slab (side L n),
    A.a = 5 → A.opposed → M * readings L n 0 <
      Q (L.β n) (stage (L.β n) (Information.both A) univ (placedStress L n j)) :=
  Raw.failure L p g ok live (penalty L p g ok live hx match₁ growth) j M

end Mixing

#print axioms Mixing.penalty
#print axioms Mixing.unavoidable
end Arm
end ObliqueWilson.Time.Shear.Ward
