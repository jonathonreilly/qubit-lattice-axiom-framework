import RadiusLagWitness
import RadiusFlatSignal

/-! A nonzero matched refinement cannot approach the Haar point, with no bound on the common normalization. -/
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

theorem away_from_zero :
    ∀ᶠ n in atTop, 1/100000000000000000000 < L.β n := by
  obtain ⟨K,k⟩ := pow_unbounded_of_one_lt (4/Seam.strength) (by norm_num : (1:ℝ) < 2)
  filter_upwards [flat p L g live later K 16,L.fits 1 zero_lt_one,
    (Mixing.long L).eventually_ge_atTop 2] with n h r t
  refine lt_of_not_ge fun e => ?_
  obtain ⟨u,w⟩ := h (by rw [abs_of_nonneg (L.bp n)]; linarith only [e])
  have b : 4 ≤ L.B n + 1 := by omega
  have v : Seam.strength * (L.β n)^16 ≤ shortLag L n 3 :=
    Seam.lag_witness (N:=side L n) (L.β n) rfl b u.le e
  have s := mul_le_mul_of_nonneg_right ((div_lt_iff₀ Seam.strength_pos).mp k).le
    (pow_nonneg u.le 16)
  rw [mul_assoc] at s
  exact (w 3 le_rfl (by omega)).not_ge
    (s.trans (mul_le_mul_of_nonneg_left (v.trans (le_abs_self _)) (by positivity)))

theorem no_Haar_subsequence {φ : ℕ → ℕ} (far : Tendsto φ atTop atTop) :
    ¬ Tendsto (L.β ∘ φ) atTop (𝓝 0) := by
  intro z
  obtain ⟨n,h,e⟩ := ((far.eventually (away_from_zero p L g live later)).and
    (z.eventually (gt_mem_nhds (show (0:ℝ) < 1/100000000000000000000 by norm_num)))).exists
  exact h.not_ge e.le


#print axioms away_from_zero
#print axioms no_Haar_subsequence
end Averages
end ObliqueWilson.Time.Staple.Radius
