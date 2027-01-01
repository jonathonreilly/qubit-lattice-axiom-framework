import ArmProfile

/-! If there are arbitrarily low positive energies, then starting
at any fixed d the charge has to be paid by a single k before s.
The same k works for every later endpoint. -/
noncomputable section
open MeasureTheory YangMills.Wilson Finset
namespace ObliqueWilson.Time.Shear.Ward
open Fold Wave Response Columns Information Information.Junction Overlap.Two
attribute [local instance] Response.countable Response.prob
namespace Arm
variable {N : ℕ} [NeZero N] (β : ℝ)

open Smear Probe Probe.LocalTime StressCharge Filter
open Probe.LocalTime.Recovery
namespace Distant
variable {α : Type*} [MeasurableSpace α] (p : FaceRay.Data α)

open Wave.Band.Transverse
variable {A : Axis} {D : ℕ} (J : Rotation A D) (hd : 6 ≤ D)
  (rad : Radial p) (upper : ∀ t, 0 < t → A.signal t ≤ (p.u t).H)

def thresholdCost := floorW J / (4096 * 3072)

theorem cost_pos : 0 < thresholdCost J := div_pos (floor_pos J) (by norm_num)

include hd rad upper in
theorem peak (low : ¬ Gap A) (d : ℕ) :
    ∀ᶠ s : ℕ in atTop, ∃ k, d ≤ k ∧ k < s ∧ ∀ l, s ≤ l →
      R s^2 * thresholdCost J < R k^4 * finiteDrop p k l := by
  obtain ⟨r,hr⟩ := pow_unbounded_of_one_lt (W J (d+1) / floorW J)
    (by norm_num : (1:ℝ) < 4)
  filter_upwards [eventually_ge_atTop (d+r)] with s hs
  obtain ⟨m,rfl⟩ := Nat.exists_eq_add_of_le (show d ≤ s by omega)
  have e := (div_le_iff₀ (floor_pos J)).mp
    (hr.le.trans (pow_le_pow_right₀ (by norm_num) (show r ≤ m by omega)))
  obtain ⟨i,hi,b⟩ := scale_hit J hd (d+1) m e
    (mul_lt_mul_of_pos_left (sustained J low _) (by positivity))
  rw [show d+1+i = d+i+1 by omega] at b
  refine ⟨d+i,by omega,by omega,?_⟩
  intro l hl
  have u := mul_lt_mul_of_pos_left b (show (0:ℝ) < 4^d by positivity)
  have w := mul_le_mul_of_nonneg_left (price_reading p rad upper (k:=d+i) (l:=l) (by omega))
    (show (0:ℝ) ≤ 4096 * 4^d * 4^i by positivity)
  rw [square_R,pow_add,show R (d+i)^4 = (R (d+i)^2)^2 by ring,square_R,pow_add,thresholdCost]
  rw [square_R,pow_add] at w
  linarith only [u,w]

#print axioms cost_pos
#print axioms peak
end Distant
end Arm
end ObliqueWilson.Time.Shear.Ward
