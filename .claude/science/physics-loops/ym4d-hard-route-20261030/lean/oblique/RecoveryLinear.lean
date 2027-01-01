import RecoveryList

/-! Below the indicated total cost the finite energy threshold is
explicit. Arbitrarily soft energies force a linear lower bound
on every sufficiently long list. -/
noncomputable section
open MeasureTheory Real Finset StressCharge Filter Topology
namespace ObliqueWilson.Time.Shear.Probe.LocalTime
open Smear Polynomial
namespace Recovery

variable {α : Type*} [MeasurableSpace α] (p : FaceRay.Data α)
variable {A : Axis} {D : ℕ} (J : Rotation A D) (hd : 6 ≤ D)
  (b : Radial p) (upper : ∀ t, 0 < t → A.signal t ≤ (p.u t).H)

include hd b upper
theorem threshold (n : ℕ) (long : J.B ≤ 2^n * floorW J)
    (pay : reading A 0 + 4096 * total p (48*n) + 3072 * scaled p 1 ≤ n * tol J) :
    ∀ e ∈ A.energy, 0 < e → 1/(4*R (12*n)) ≤ e := by
  apply exclude_by_sum J hd n long
  have l := list_cost p A b upper (12*n)
  rw [show 4*(12*n) = 48*n by omega] at l
  exact l.trans pay

theorem linear (low : ¬ Gap A) :
    ∀ᶠ N : ℕ in atTop, (N:ℝ) * (tol J / 786432) < total p N := by
  obtain ⟨m,hm⟩ := pow_unbounded_of_one_lt
    (J.B / floorW J) (by norm_num : (1:ℝ) < 2)
  have c := tol_pos J
  obtain ⟨k,hk⟩ := exists_nat_gt (2 * (reading A 0 + 3072 * scaled p 1) / tol J)
  filter_upwards [eventually_ge_atTop (48*(m+k+1))] with N hN
  let n := N / 48
  have mn : m ≤ n := by unfold n; omega
  have kn : k ≤ n := by unfold n; omega
  have lo : 48*n ≤ N := by unfold n; omega
  have hi : N ≤ 96*n := by unfold n; omega
  have long := (div_le_iff₀ (floor_pos J)).mp
    (hm.le.trans (pow_le_pow_right₀ (by norm_num) mn))
  have l := (div_lt_iff₀ c).mp (hk.trans_le (Nat.cast_le.mpr kn))
  have t := mul_le_mul_of_nonneg_right
    (show (N:ℝ) ≤ 96*(n:ℝ) by exact_mod_cast hi) c.le
  by_contra! a
  have r := R_pos (12*n)
  refine low ⟨A.excited,1/(4*R (12*n)),by positivity,threshold p J hd b upper n long ?_⟩
  linarith only [a,l,t,total_mono p lo]

#print axioms threshold
#print axioms linear
end Recovery
end ObliqueWilson.Time.Shear.Probe.LocalTime
