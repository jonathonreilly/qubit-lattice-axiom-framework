import WilsonShearRatio

/-! Transfer a loss of order 1/j beyond dimension four on each
sufficiently late doubling to the full energy set of the axis. -/
noncomputable section
open MeasureTheory Real Finset StressCharge
namespace ObliqueWilson.Time.Shear.Smear
variable {α : Type*} [MeasurableSpace α] {p : FaceRay.Data α}
open Filter Topology Wave.Band.Transverse
variable {A : Axis} {D : ℕ} (P : Rotation A D) (K : Momentum p) (L : Mesh)

include P in
theorem gap_of_test (hd : 6 ≤ D)
    (curl : ∀ r : ℝ, 0 < r → A.signal r = (p.u r).H)
    (adj : Adjacent K L) (test : Test L) : Gap A := by
  have f := floor_pos P
  obtain ⟨j,hj⟩ := eventually_atTop.1
    (small K L adj test (c:=floorW P / (4096*4*4^8)) (by positivity))
  obtain ⟨m,hm⟩ := pow_unbounded_of_one_lt (W P (j+2) / floorW P) (by norm_num : (1:ℝ) < 4)
  have early := (div_lt_iff₀ f).mp hm
  by_contra low
  have late := mul_lt_mul_of_pos_left (sustained P low (j+2+m))
    (show 0 < (4:ℝ)^m by positivity)
  obtain ⟨k,hk,big⟩ := scale_hit P hd (j+2) m early.le late
  have a := (lt_div_iff₀ (by norm_num : (0:ℝ) < 4096*4*4^8)).mp (hj (j+k) (by omega))
  have h : 4096 * reading A (j+2+k) ≤ floorW P := by
    rw [show j+2+k = j+k+2 by omega]
    linarith only [a,read_bound K curl (j+k)]
  have t : (4:ℝ)^k ≤ 4^m := pow_le_pow_right₀ (by norm_num) hk.le
  linarith only [big,mul_le_mul_of_nonneg_right t f.le,
    mul_le_mul_of_nonneg_left h (by positivity : (0:ℝ) ≤ 4^k)]

#print axioms gap_of_test
end ObliqueWilson.Time.Shear.Smear
