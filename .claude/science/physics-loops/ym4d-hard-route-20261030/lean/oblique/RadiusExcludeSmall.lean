import RadiusUniformThird

/-! Local average matching with two nonzero physical values eventually leaves the entire explicit strong coupling interval. -/
noncomputable section
open MeasureTheory YangMills.Wilson Finset
namespace ObliqueWilson.Time.Staple.Radius
open Fold Wave Information Response Shear
open Strip _root_.ObliqueWilson.Time.Staple.Binary
attribute [local instance] Response.countable Response.prob
variable {N : ℕ} [NeZero N] (β : ℝ) {f : Obs G N}

namespace Averages
open Drift

open Shear.Smear Shear.Probe Shear.Probe.LocalTime StressCharge Filter Topology
open Shear.Probe.LocalTime.Recovery Shear.Ward.Arm Shear.Ward.Arm.Distant
variable {α : Type*} [MeasurableSpace α] (p : FaceRay.Data α) (L : Mesh)


variable (g : Local p L) (live : 0 < (p.u 1).V) (later : 0 < (p.u 2).V)
include g live later

theorem exclude_small : ∀ᶠ n in atTop, 1/64000 < L.β n := by
  apply exclude_power p L g live later Seam.third_constant_pos 26
  filter_upwards [L.fits 1 zero_lt_one,(Mixing.long L).eventually_ge_atTop 2] with n r t
  intro u b
  refine ⟨3,le_rfl,by omega,?_⟩
  have v : Seam.third_constant * (L.β n)^26 ≤ shortLag L n 3 :=
    Seam.uniform_third (N:=side L n) (B:=L.B n+1) (L.β n) rfl (by omega) u.le b
  exact v.trans (le_abs_self _)

theorem beta_limit {φ : ℕ → ℕ} (far : Tendsto φ atTop atTop) {b : ℝ}
    (limit : Tendsto (L.β ∘ φ) atTop (𝓝 b)) : 1/64000 ≤ b :=
  ge_of_tendsto limit ((far.eventually (exclude_small p L g live later)).mono fun _ h => h.le)


#print axioms exclude_small
#print axioms beta_limit
end Averages
end ObliqueWilson.Time.Staple.Radius
