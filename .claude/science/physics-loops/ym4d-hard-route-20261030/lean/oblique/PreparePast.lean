import ChargeEndpoint

/-! Trace an envelope value back to a contributing shell. A fixed
initial interval can be omitted at all sufficiently late scales. -/
noncomputable section
open MeasureTheory Real Finset StressCharge Filter Topology
namespace ObliqueWilson.Time.Shear.Probe.LocalTime.Endpoint
open Smear
variable {A : Axis} {D q : ℕ} (J : Rotation A D) (hd : q+5 ≤ D)
variable {α : Type*} [MeasurableSpace α] (p : FaceRay.Data α)
  (curl : ∀ t, 0 < t → A.signal t = (p.u t).H)

def critical (j : ℕ) := K * (R j ^ 8 * sampleV p j)
def discount (q : ℕ) := R q ^ 2

theorem critical_nn (j : ℕ) : 0 ≤ critical p j :=
  mul_nonneg kpos.le (mul_nonneg (pow_pos (R_pos j) _).le (p.u _).bounds.1)

theorem discount_gt (hq : 0 < q) : 1 < discount q :=
  one_lt_pow₀ (one_lt_pow₀ (by norm_num) hq.ne') (by decide)

theorem discount_pos (q : ℕ) : 0 < discount q := pow_pos (R_pos q) _

theorem discount_pow (q m : ℕ) : discount q ^ m = R (q*m) ^ 2 := by
  rw [discount,← pow_mul,mul_comm 2,pow_mul,R,R,pow_mul (2:ℝ) q m]

include hd curl in
theorem one_step (j : ℕ) :
    W J (j+1+4) ≤ max (W J (j+4) / discount q) (critical p j) := by
  rw [show j+1+4 = j+4+1 by omega,W]
  apply max_le_max (old J hd _)
  simpa only [critical,Nat.add_zero,show R 0 = 1 by simp [R],one_pow,mul_one] using fresh p curl j 0

include hd curl in
theorem past {s j : ℕ} (le : s ≤ j) :
    W J (j+4) * discount q ^ (j-s) ≤ W J (s+4) ∨
    ∃ i, s ≤ i ∧ i < j ∧ W J (j+4) * discount q ^ (j-(i+1)) ≤ critical p i := by
  induction j,le using Nat.le_induction with
  | base => exact Or.inl (by simp)
  | succ j h ih =>
    have d := discount_pos q
    rcases le_max_iff.mp (one_step J hd p curl j) with a|a
    · have step (i : ℕ) (hi : i ≤ j) :
          W J (j+1+4) * discount q ^ (j+1-i) ≤ W J (j+4) * discount q ^ (j-i) := by
        rw [show j+1-i = j-i+1 by omega,pow_succ',← mul_assoc]
        exact mul_le_mul_of_nonneg_right ((le_div_iff₀ d).mp a) (by positivity)
      rcases ih with b|⟨i,lo,hi,b⟩
      · exact Or.inl ((step s h).trans b)
      · exact Or.inr ⟨i,lo,by omega,(step (i+1) hi).trans b⟩
    · exact Or.inr ⟨j,h,by omega,by simpa using a⟩

include hd curl in
theorem past_hit (hq : 0 < q) (low : ¬ Gap A) (s : ℕ) :
    ∀ᶠ j in atTop, ∃ i, s ≤ i ∧ i < j ∧
      W J (j+4) * discount q ^ (j-(i+1)) ≤ critical p i := by
  obtain ⟨m,h⟩ := pow_unbounded_of_one_lt (W J (s+4) / floorW J) (discount_gt hq)
  filter_upwards [eventually_ge_atTop (s+m)] with j hj
  apply (past J hd p curl (show s ≤ j by omega)).resolve_left
  apply not_le.mpr
  rw [mul_comm]
  exact ((div_lt_iff₀ (floor_pos J)).mp h).trans_le
    (mul_le_mul (pow_le_pow_right₀ (discount_gt hq).le (by omega))
      (Wave.Band.Transverse.sustained J low _).le (floor_pos J).le (by
        have := discount_pos q
        positivity))

#print axioms discount_pow
#print axioms one_step
#print axioms past
#print axioms past_hit
end ObliqueWilson.Time.Shear.Probe.LocalTime.Endpoint
