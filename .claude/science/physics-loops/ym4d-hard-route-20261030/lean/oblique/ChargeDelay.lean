import ChargeDecay

/-! One earlier sample can make the initial envelope arbitrarily
small in units of R_j². Delay by floor(j/q) minus a fixed number
of doublings to balance the two terms. -/
noncomputable section
open MeasureTheory Real Finset StressCharge Filter Topology
namespace ObliqueWilson.Time.Shear.Probe.LocalTime.Endpoint
open Smear
variable {A : Axis} {D q : ℕ} (J : Rotation A D) (hd : q+5 ≤ D)
variable {α : Type*} [MeasurableSpace α] (p : FaceRay.Data α)
  (curl : ∀ t, 0 < t → A.signal t = (p.u t).H)

variable {C : ℝ} (good : ∃ᶠ j in atTop, load q j * sampleV p j ≤ C)

theorem large {ε : ℝ} (he : 0 < ε) (M : ℝ) : ∀ᶠ j in atTop, M ≤ ε * R j ^ 2 := by
  have r : Tendsto R atTop atTop := tendsto_pow_atTop_atTop_of_one_lt (by norm_num)
  filter_upwards [r.eventually_ge_atTop (M/ε)] with j h
  rw [mul_comm]
  exact (div_le_iff₀ he).mp (h.trans (le_self_pow₀ (one j) (by decide)))

include hd curl good in
theorem small_old {ε : ℝ} (he : 0 < ε) :
    ∀ᶠ j in atTop, W J (j+4) ≤ ε * R j ^ 2 := by
  obtain ⟨i,a,b⟩ := (good.and_eventually (large he (K*C))).exists
  have v : K * (R i ^ 8 * sampleV p i) ≤ ε * R i ^ 2 := by
    apply le_trans _ b
    apply mul_le_mul_of_nonneg_left _ kpos.le
    apply le_trans _ a
    exact mul_le_mul_of_nonneg_right
      (le_mul_of_one_le_right (pow_pos (R_pos _) _).le (one_le_pow₀ (one _))) (p.u _).bounds.1
  filter_upwards [eventually_ge_atTop i,large he (W J (i+4))] with j h d
  obtain ⟨n,rfl⟩ := Nat.exists_eq_add_of_le h
  rw [show i+n+4=i+4+n by omega]
  apply (propagate J hd p curl i n).trans
  refine max_le ((div_le_self (W_nonnegative _ _) (one_le_pow₀ (one _))).trans d) ?_
  rw [splitR i n,mul_pow,← mul_assoc ε]
  exact mul_le_mul_of_nonneg_right v (sq_nonneg _)

theorem duration {j l m : ℕ} (hq : 0 < q) (d : j/q = m+l) :
    R j ^ 2 ≤ R (q*(l+1)) ^ 2 * R (q*m)^2 := by
  rw [← mul_pow,← splitR]
  apply pow_le_pow_left₀ (R_pos _).le
  apply mono
  have a := Nat.mod_add_div j q
  rw [d,Nat.mul_add] at a
  rw [Nat.mul_succ]
  have := Nat.mod_lt j hq
  omega

theorem pay_new {j l m : ℕ} (d : j/q = m+l)
    (a : load q j * sampleV p j ≤ C) (b : K*C ≤ floorW J * R l ^ 2) :
    K * (R j^8 * sampleV p j) * R m^2 ≤ floorW J := by
  apply le_of_mul_le_mul_right _ (pow_pos (R_pos l) 2)
  have h := (mul_le_mul_of_nonneg_left a kpos.le).trans b
  rw [load,d,splitR,mul_pow] at h
  linarith only [h]

#print axioms large
#print axioms small_old
#print axioms duration
#print axioms pay_new
end ObliqueWilson.Time.Shear.Probe.LocalTime.Endpoint
