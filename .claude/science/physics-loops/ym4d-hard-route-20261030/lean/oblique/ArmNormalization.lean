import ArmSeparation
import ArmFailure

/-! What exponential decay in lattice time would cost on a
matched mesh. Only the product of all normalizations enters. -/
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

theorem huge (K : ℕ) (C : ℝ) :
    ∀ᶠ n in atTop, |L.β n| ≤ 1/64000 →
      C * 2^(K*step L n) < w n * L.Z n ^ 2 * L.β n ^ 2 := by
  let D := max C 0
  have d : 0 ≤ D := le_max_right _ _
  obtain ⟨_,_,t⟩ := Raw.fixed L p g ok live 0
  filter_upwards [t,match₁.eventually (lt_mem_nhds (half_lt_self hx)),
    tiny L p g ok live K (D/(x/2))] with n f a b
  intro small
  have h : lag L (Circle.localBlock L) n 1 = L.Z n^2 * bare L n 0 := sample_eq L n 0
  rw [h,← mul_assoc] at a
  have u : 0 < L.Z n^2 * bare L n 0 := by simpa [readings,h] using f.1
  have q := pos_of_mul_pos_right u (sq_nonneg _)
  have y := pos_of_mul_pos_left ((half_pos hx).trans a) q.le
  have i := mul_lt_mul_of_pos_left (b small) y
  have m := mul_le_mul_of_nonneg_left a.le (div_nonneg d (half_pos hx).le)
  rw [div_mul_cancel₀ _ (half_pos hx).ne'] at m
  have j := mul_le_mul_of_nonneg_right m (show 0 ≤ (2:ℝ)^(K*step L n) by positivity)
  apply lt_of_le_of_lt (mul_le_mul_of_nonneg_right (show C ≤ D from le_max_left _ _)
    (by positivity : (0:ℝ) ≤ 2^(K*step L n)))
  linarith only [i,j]

theorem away {K : ℕ} {C : ℝ}
    (growth : ∀ᶠ n in atTop, w n * L.Z n ^ 2 * L.β n ^ 2 ≤ C * 2^(K*step L n)) :
    ∀ᶠ n in atTop, 1/64000 < L.β n := by
  filter_upwards [growth,huge L p g ok live hx match₁ K C] with n h u
  exact lt_of_not_ge fun a => h.not_gt (u (by rwa [abs_of_nonneg (L.bp n)]))

end Mixing

#print axioms Mixing.huge
#print axioms Mixing.away
end Arm
end ObliqueWilson.Time.Shear.Ward
