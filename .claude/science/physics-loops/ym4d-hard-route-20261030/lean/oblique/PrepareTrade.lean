import PreparePast

/-! A small normalized sample at j forces a large earlier one.
There is a cost for the distance to the earlier sample. -/
noncomputable section
open MeasureTheory Real Finset StressCharge Filter Topology
namespace ObliqueWilson.Time.Shear.Probe.LocalTime.Endpoint
open Smear
variable {A : Axis} {D q : ℕ} (J : Rotation A D) (hd : q+5 ≤ D)
variable {α : Type*} [MeasurableSpace α] (p : FaceRay.Data α)
  (curl : ∀ t, 0 < t → A.signal t = (p.u t).H)

include hd curl in
theorem delayed (low : ¬ Gap A) (j m : ℕ)
    (h : W J (j+4) ≤ floorW J * discount q ^ m) :
    floorW J < critical p j * R m ^ 2 := by
  have e := (Wave.Band.Transverse.sustained J low _).trans_le (propagate J hd p curl j m)
  exact (lt_max_iff.mp e).resolve_left (not_lt.mpr (by
    rw [div_le_iff₀ (pow_pos (R_pos _) _),← discount_pow]
    exact h))

include hd curl in
theorem delay_price (hq : 0 < q) (low : ¬ Gap A) (j : ℕ) :
    floorW J ^ (q+1) ≤ discount q * W J (j+4) * critical p j ^ q := by
  obtain ⟨m,h⟩ := pow_unbounded_of_one_lt (W J (j+4) / floorW J) (discount_gt hq)
  have pay : W J (j+4) ≤ floorW J * discount q ^ m := by
    rw [mul_comm]
    exact ((div_lt_iff₀ (floor_pos J)).mp h).le
  clear h
  induction m with
  | zero =>
    rw [pow_zero,mul_one] at pay
    exact ((Wave.Band.Transverse.sustained J low _).not_ge pay).elim
  | succ m ih =>
    rcases le_total (W J (j+4)) (floorW J * discount q ^ m) with a|a
    · exact ih a
    have d := discount_pos q
    have t := critical_nn p j
    have e := pow_le_pow_left₀ (floor_pos J).le (delayed J hd p curl low j _ pay).le q
    have eq : (R (m+1)^2)^q = discount q ^ (m+1) := by
      rw [← discount,discount_pow,discount_pow,Nat.mul_comm]
    rw [mul_pow,eq,pow_succ] at e
    rw [pow_succ]
    refine (mul_le_mul_of_nonneg_right e (floor_pos J).le).trans ?_
    calc
      _ = discount q * (floorW J * discount q ^ m) * critical p j ^ q := by ring
      _ ≤ _ := mul_le_mul_of_nonneg_right (mul_le_mul_of_nonneg_left a d.le) (by positivity)

include hd curl in
theorem past_product (hq : 0 < q) (low : ¬ Gap A) (s : ℕ) :
    ∀ᶠ j in atTop, ∃ i, s ≤ i ∧ i < j ∧
      floorW J ^ (q+1) * discount q ^ (j-(i+1)) ≤
        discount q * critical p i * critical p j ^ q := by
  filter_upwards [past_hit J hd p curl hq low s] with j hj
  obtain ⟨i,a,b,c⟩ := hj
  have := critical_nn p j
  have d := discount_pos q
  refine ⟨i,a,b,?_⟩
  apply (mul_le_mul_of_nonneg_right (delay_price J hd p curl hq low j)
    (pow_nonneg d.le (j-(i+1)))).trans
  calc
    _ = discount q * (W J (j+4) * discount q ^ (j-(i+1))) * critical p j ^ q := by ring
    _ ≤ _ := mul_le_mul_of_nonneg_right (mul_le_mul_of_nonneg_left c d.le) (by positivity)

#print axioms delayed
#print axioms delay_price
#print axioms past_product
end ObliqueWilson.Time.Shear.Probe.LocalTime.Endpoint
