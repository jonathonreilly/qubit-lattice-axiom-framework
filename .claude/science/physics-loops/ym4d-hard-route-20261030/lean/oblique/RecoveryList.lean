import RecoverySum

/-! A list of m readings uses only the first 4m adjacent
differences and a single boundary cost. -/
noncomputable section
open MeasureTheory Real Finset StressCharge Filter Topology
namespace ObliqueWilson.Time.Shear.Probe.LocalTime
open Smear Polynomial
namespace Recovery

variable {α : Type*} [MeasurableSpace α] (p : FaceRay.Data α)

theorem boundary {m j : ℕ} (h : j ≤ m) :
    R j^2 * (R j / R (4*m) * scaled p (R j)) ≤ scaled p 1 / R m := by
  have a : 0 ≤ scaled p (R j) := mul_nonneg (pow_nonneg (R_pos _).le _) (p.u _).bounds.1
  have u : scaled p (R j) ≤ scaled p 1 := sixth p one_pos (one_le_pow₀ (by norm_num))
  have d : R j^3 * R m ≤ R (4*m) := by
    unfold R
    rw [← pow_mul,← pow_add]
    exact pow_le_pow_right₀ (by norm_num) (by omega)
  have r := R_pos (4*m)
  have s := R_pos m
  field_simp
  linarith only [mul_le_mul_of_nonneg_right d a,mul_le_mul_of_nonneg_left u r.le]

variable (A : Axis) (b : Radial p) (upper : ∀ t, 0 < t → A.signal t ≤ (p.u t).H)

include b upper
theorem one_read {m j : ℕ} (h : j < m) :
    reading A (j+1) ≤ 3072 * (toEnd p (4*m) j + scaled p 1 / R m) := by
  have k : 2*R j ≤ R (4*m) := by
    rw [← R_succ]
    exact pow_le_pow_right₀ (by norm_num) (by omega)
  have d := drop p A b upper (R_pos j) k
  rw [reading,A.realize _ (R_pos _),R_succ]
  unfold toEnd
  linarith only [boundary p h.le,mul_le_mul_of_nonneg_left d (sq_nonneg (R j))]

theorem list_cost (m : ℕ) :
    (∑ j ∈ range m, reading A j) ≤
      reading A 0 + 4096 * total p (4*m) + 3072 * scaled p 1 := by
  have l := sum_le_sum (s:=range m) (fun j hj => one_read p A b upper (mem_range.mp hj))
  rw [← mul_sum,sum_add_distrib,sum_const,card_range,nsmul_eq_mul] at l
  have a : (m:ℝ) ≤ R m := by
    unfold R
    exact_mod_cast (Nat.lt_two_pow_self (n:=m)).le
  have z : 0 ≤ scaled p 1 := mul_nonneg (by norm_num) (p.u 1).bounds.1
  have c : m * (scaled p 1 / R m) ≤ scaled p 1 := by
    rw [← mul_div_assoc,div_le_iff₀ (R_pos _),mul_comm]
    exact mul_le_mul_of_nonneg_left a z
  have y := sum_range_succ' (reading A) m
  rw [sum_range_succ] at y
  linarith only [l,y,c,sum_tails p (N:=4*m) (m:=m) (by omega),reading_pos (A:=A) m]

#print axioms boundary
#print axioms one_read
#print axioms list_cost
end Recovery
end ObliqueWilson.Time.Shear.Probe.LocalTime
