import ArmEarlierBound

/-! At short lattice times a geometric progression is sufficient
to retain a fixed fraction of the eighth-power signal. -/
noncomputable section
open MeasureTheory Real Finset StressCharge Filter Topology
namespace ObliqueWilson.Time.Shear.Probe.LocalTime
open Smear Polynomial Moments
namespace Earlier

theorem round_up {v : ℝ} (hv : 1 < v) :
    ∃ k : ℕ, v ≤ R k ^ 5 ∧ R k ^ 5 ≤ 32*v := by
  classical
  have u : ∃ k : ℕ, v ≤ R k ^ 5 := by
    obtain ⟨k,h⟩ := pow_unbounded_of_one_lt v (by norm_num : (1:ℝ)<2)
    exact ⟨k,h.le.trans (le_self_pow₀ (one_le_pow₀ (by norm_num)) (by decide))⟩
  refine ⟨Nat.find u,Nat.find_spec u,?_⟩
  cases e : Nat.find u with
  | zero => simp [R]; linarith
  | succ k =>
    have h := not_le.mp (Nat.find_min u (show k < Nat.find u by omega))
    rw [R_succ,mul_pow]
    linarith

variable {α : Type*} [MeasurableSpace α] (p : FaceRay.Data α)

theorem discretize {c : ℝ} (hc : 0 < c)
    (peaks : ∃ᶠ v : ℝ in atTop, c*v^8 < (p.u (1/v/2)).V) :
    ∃ᶠ k in atTop, c / 64^8 < tick k^8 * (p.u (tick k)).V := by
  apply frequently_atTop.2
  intro d
  obtain ⟨v,z,hv,hd⟩ := (peaks.and_eventually
    ((eventually_gt_atTop 1).and (eventually_gt_atTop (R d^5)))).exists
  obtain ⟨k,t,q⟩ := round_up hv
  refine ⟨k,?_,?_⟩
  · by_contra! u
    exact hd.not_ge (t.trans (pow_le_pow_left₀ (R_pos _).le
      (pow_le_pow_right₀ (by norm_num) u.le) _))
  have h := tick_pos k
  have g := R_pos k
  have w : 0 < v := by linarith
  have r : tick k ≤ 1/v/2 := by
    rw [tick,div_div,div_le_div_iff₀ (by positivity) (by positivity)]
    linarith
  have e : 1/64 ≤ tick k*v := by
    rw [tick,div_mul_eq_mul_div,div_le_div_iff₀ (by positivity) (by positivity)]
    linarith
  have m : (p.u (1/v/2)).V ≤ (p.u (tick k)).V := by
    rw [p.heat _ (by positivity),p.heat _ h]
    exact CurlRay.decreasing _ (Real.log_le_log h r)
  apply lt_of_le_of_lt _ (mul_lt_mul_of_pos_left (z.trans_le m) (pow_pos h 8))
  convert mul_le_mul_of_nonneg_left (pow_le_pow_left₀ (by positivity) e 8) hc.le
    using 1 <;> ring

#print axioms round_up
#print axioms discretize
end Earlier
end ObliqueWilson.Time.Shear.Probe.LocalTime
