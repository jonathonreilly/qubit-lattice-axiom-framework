import RadiusChannelLive

/-! For every strictly smaller rate, a scalar limit bound forces success on finite grids. This proves necessity of the late test with slack in the rate. -/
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

open Real
open Averages
variable {φ : ℕ → ℕ} {u : ℝ → ℝ} (inc : StrictMono φ) (lim : realizes L φ u)
include inc lim

variable {m p : ℝ}

theorem eventual_pass (live : 0 < u 2) (rate : ∀ t : ℝ, 1 < t → exp m * u (t+1) ≤ u t)
    (slack : p < m) (k : ℕ) (kp : 1 ≤ k) : ∀ᶠ n in atTop, passes L p (φ n) k := by
  have a : 1 < (k:ℝ)+1 := by
    have : 0 < (k:ℝ) := by positivity
    linarith
  have b : 1 < ((↑(k+1:ℕ)):ℝ)+1 := by push_cast; linarith
  have h : exp p * u ((↑(k+1:ℕ):ℝ)+1) < u (k+1) := by
    push_cast
    exact (mul_lt_mul_of_pos_right (exp_lt_exp.mpr slack)
      (all_live L inc lim (by norm_num) live (by linarith : 1 < (k:ℝ)+1+1))).trans_le (rate _ a)
  have x := lim _ a _ (grid_clock L k)
  have y := lim _ b _ (grid_clock L (k+1))
  filter_upwards [((y.const_mul (exp p)).eventually_lt x h),
    inc.tendsto_atTop.eventually (placement L (grid_clock L (k+1)) (one_pos.trans b)),
    inc.tendsto_atTop.eventually (L.fits 1 one_pos)] with n v r f
  refine ⟨by omega,?_⟩
  rw [value,value,mul_left_comm] at v
  exact (lt_of_mul_lt_mul_left v (scale_nn L (le_trans (by decide) f.1) f.2)).le

theorem late_of_rate (live : 0 < u 2)
    (rate : ∀ t : ℝ, 1 < t → exp m * u (t+1) ≤ u t) (slack : p < m) :
    late L p φ := by
  intro j
  exact (eventual_pass L inc lim live rate slack (j+1) (by omega)).frequently.mono
    (fun _ h => ⟨j+1,by omega,h⟩)

#print axioms eventual_pass
#print axioms late_of_rate
end Channel
end ObliqueWilson.Time.Staple.Radius
