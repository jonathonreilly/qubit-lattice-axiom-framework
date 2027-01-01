import ArmRounding

/-! Under the first-moment comparison alone, bounded payments at
arbitrarily sparse indices are incompatible with arbitrarily
low positive energies. Use one such index to bound the earlier
terms and a later one to finish the estimate. -/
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

variable {A : Axis} {D r : ℕ} (J : Rotation A D) (hr : 1 ≤ r) (hd : r+5 ≤ D)
  (upper : ∀ t, 0 < t → A.signal t ≤ (p.u t).H)

theorem small_from_large {C c : ℝ} (hc : 0 < c) {r : ℕ}
    (h : ∃ᶠ i in atTop, payment p r i ≤ C) (b : ℕ) :
    ∃ d, 4^b * profile p d ≤ c := by
  obtain ⟨j,hj⟩ := pow_unbounded_of_one_lt (4^b * C / c) (by norm_num : (1:ℝ) < 4)
  obtain ⟨d,w,u⟩ := (h.and_eventually (eventually_ge_atTop j)).exists
  have a : j ≤ index r d := u.trans (Nat.le_add_right d _)
  have t := (div_le_iff₀ hc).mp (hj.le.trans (pow_le_pow_right₀ (by norm_num) a))
  refine ⟨d,le_of_mul_le_mul_left ?_ (by positivity : (0:ℝ) < 4^(index r d))⟩
  unfold payment at w
  linarith only [t,mul_le_mul_of_nonneg_left w (by positivity : (0:ℝ) ≤ 4^b)]

include J hr hd upper in
theorem growth (low : ¬ Gap A) : Tendsto (payment p r) atTop atTop := by
  refine tendsto_atTop.2 fun C => ?_
  by_contra b
  have h : ∃ᶠ i in atTop, payment p r i ≤ C := by
    have f : ∃ᶠ i in atTop, payment p r i < C := by simpa [Filter.Frequently] using b
    exact f.mono fun _ h => h.le
  have z := price_positive J r
  obtain ⟨a,u⟩ := pow_unbounded_of_one_lt (C / price J r) (by norm_num : (1:ℝ) < 4)
  obtain ⟨d,v⟩ := small_from_large p z h (r*a+r)
  obtain ⟨m,hm⟩ := eventually_atTop.1 (weighted p J hr hd upper low d)
  obtain ⟨i,w,x⟩ := (h.and_eventually (eventually_ge_atTop (m+a))).exists
  have a₁ : i ≤ index r i := Nat.le_add_right i _
  let s := index r i-a
  have e : s+a = index r i := Nat.sub_add_cancel (by omega)
  obtain ⟨k,dk,ks,t⟩ := hm s (by omega)
  apply t.not_ge
  rcases le_total k i with ki|ik
  · exact earlier p hr dk ki e v
  exact later p ik ks.le e (w.trans ((div_lt_iff₀ z).mp u).le)

#print axioms small_from_large
#print axioms growth
end Distant
end Arm
end ObliqueWilson.Time.Shear.Ward
