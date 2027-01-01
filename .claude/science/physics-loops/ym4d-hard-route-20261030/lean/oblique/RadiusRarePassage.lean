import RadiusRareCompare

/-! Transfer a bound on signed correlations along two successively cofinal sets between any two lattices of readings with the same positive physical reference. -/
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


def affordable (r : ℕ) (x : ℕ → ℕ → ℝ) : Prop :=
  ∃ C : ℝ, ∃ᶠ j in atTop, ∃ᶠ n in atTop, multiplier r j * x n j ≤ C * x n 0

theorem reprice {r : ℕ} {x y : ℕ → ℕ → ℝ} {w v a : ℕ → ℝ}
    (ha : 0 < a 0) (wp : ∀ᶠ n in atTop, 0 < w n) (vp : ∀ᶠ n in atTop, 0 < v n)
    (t : ∀ j, Tendsto (fun n => w n * x n j) atTop (𝓝 (a j)))
    (s : ∀ j, Tendsto (fun n => v n * y n j) atTop (𝓝 (a j)))
    (h : affordable r x) : affordable r y := by
  obtain ⟨C,b⟩ := h
  refine ⟨C+1,b.mono fun j hj => ?_⟩
  have cost : multiplier r j * a j ≤ C * a 0 := by
    refine le_of_tendsto_of_tendsto_of_frequently ((t j).const_mul _)
      ((t 0).const_mul _) ((hj.and_eventually wp).mono ?_)
    rintro n ⟨u,d⟩
    rw [mul_left_comm,mul_left_comm C]
    exact mul_le_mul_of_nonneg_left u d.le
  have lt : multiplier r j * a j < (C+1) * a 0 := by linarith only [cost,ha]
  apply Eventually.frequently
  filter_upwards [vp, ((s j).const_mul (multiplier r j)).eventually_lt
    ((s 0).const_mul (C+1)) lt] with n hn z
  rw [mul_left_comm,mul_left_comm (C+1)] at z
  exact (lt_of_mul_lt_mul_left z hn.le).le

def readings (n j : ℕ) := unitLag L n (height L n j)

theorem price_eq (r : ℕ) : affordable r (readings L) ↔ Occasional L (single L) r := by
  simp only [affordable,readings,Occasional,single_lag,Shear.Probe.height,pow_zero,one_mul]

#print axioms reprice
#print axioms price_eq
end Averages
end ObliqueWilson.Time.Staple.Radius
