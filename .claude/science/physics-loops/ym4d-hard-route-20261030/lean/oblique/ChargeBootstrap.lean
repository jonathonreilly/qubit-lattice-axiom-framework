import ChargeDelay

/-! A bounded subsequence at the endpoint power is sufficient. The
first use of the subsequence pays for the earlier scales. The second
pays for all scales up to the exclusion test. -/
noncomputable section
open MeasureTheory Real Finset StressCharge Filter Topology
namespace ObliqueWilson.Time.Shear.Probe.LocalTime.Endpoint
open Smear
variable {A : Axis} {D q : ℕ} (J : Rotation A D) (hd : q+5 ≤ D)
variable {α : Type*} [MeasurableSpace α] (p : FaceRay.Data α)
  (curl : ∀ t, 0 < t → A.signal t = (p.u t).H)

variable {C : ℝ}

include J hd curl in
theorem endpoint_gap (hq : 0 < q)
    (good : ∃ᶠ j in atTop, load q j * sampleV p j ≤ C) : Gap A := by
  obtain ⟨l,pay⟩ := (large (floor_pos J) (K*C)).exists
  have w := floor_pos J
  have r := R_pos (q*(l+1))
  have ε : 0 < floorW J / R (q*(l+1))^2 := by positivity
  obtain ⟨j,a,b,h⟩ := (good.and_eventually ((small_old J hd p curl good ε).and
    (eventually_ge_atTop (l*q)))).exists
  have d := (Nat.le_div_iff_mul_le hq).mpr h
  obtain ⟨m,e⟩ := Nat.exists_eq_add_of_le d
  rw [Nat.add_comm] at e
  have c : W J (j+4) / R (q*m)^2 ≤ floorW J := by
    rw [div_le_iff₀ (pow_pos (R_pos _) 2)]
    exact b.trans ((mul_le_mul_of_nonneg_left (duration hq e) ε.le).trans_eq (by field_simp))
  by_contra low
  exact (Wave.Band.Transverse.sustained J low (j+4+m)).not_ge
    ((propagate J hd p curl j m).trans (max_le c (pay_new J p e a pay)))

theorem load_le (q j : ℕ) : load q j ≤ R j ^ 10 := by
  rw [load,show 10 = 8+2 from rfl,pow_add]
  exact mul_le_mul_of_nonneg_left (pow_le_pow_left₀ (R_pos _).le
    (mono (Nat.div_le_self j q)) 2) (pow_pos (R_pos _) _).le

theorem price_error (q : ℕ) :
    ∀ᶠ j in atTop, load q j * error p j ≤ 1 := by
  filter_upwards [(fast p 10).eventually (gt_mem_nhds zero_lt_one)] with j h
  exact (mul_le_mul_of_nonneg_right (load_le q j)
    (mul_nonneg (exp_pos _).le (p.u _).bounds.1)).trans h.le

variable {p} (M : Momentum p) (P : Shape)

include J hd curl in
theorem endpoint_filter (hq : 0 < q)
    (good : ∃ᶠ j in atTop, load q j * value M P j ≤ C) : Gap A := by
  apply endpoint_gap J hd p curl (C := 16*C+17) hq
  refine (good.and_eventually (price_error p q)).mono ?_
  rintro j ⟨v,b⟩
  unfold sampleV
  linarith only [v,b,mul_le_mul_of_nonneg_left (transfer M P j) (load_pos q j).le]

#print axioms endpoint_gap
#print axioms load_le
#print axioms price_error
#print axioms endpoint_filter
end ObliqueWilson.Time.Shear.Probe.LocalTime.Endpoint
