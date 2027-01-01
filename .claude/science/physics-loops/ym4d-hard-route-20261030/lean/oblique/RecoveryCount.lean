import RecoveryWindow

/-! A quantitative finite test from the total of the readings.
It uses the exponent six in the rotation argument. -/
noncomputable section
open MeasureTheory Real Finset StressCharge Filter Topology
namespace ObliqueWilson.Time.Shear.Probe.LocalTime
open Smear Polynomial
namespace Recovery

variable {A : Axis} {D : ℕ} (J : Rotation A D)

theorem missed (m : ℕ) :
    ((m:ℝ) - hits A (tol J) m) * tol J ≤ ∑ i ∈ range m, reading A i := by
  let I := (range m).filter fun i => ¬ reading A i ≤ tol J
  have c : m = hits A (tol J) m + I.card := by
    simpa [I,hits] using (card_filter_add_card_filter_not
      (s:=range m) (fun i => reading A i ≤ tol J)).symm
  have d : (m:ℝ) = hits A (tol J) m + (I.card:ℝ) := by exact_mod_cast c
  rw [d,add_sub_cancel_left,← nsmul_eq_mul,← sum_const]
  calc
    _ ≤ ∑ i ∈ I, reading A i := sum_le_sum fun i hi =>
      le_of_not_ge (mem_filter.mp hi).2
    _ ≤ _ := sum_le_sum_of_subset_of_nonneg (filter_subset _ _) fun i _ _ => reading_pos i

theorem exclude_by_sum (hd : 6 ≤ D) (n : ℕ) (long : J.B ≤ 2^n * floorW J)
    (small : (∑ i ∈ range (12*n), reading A i) ≤ n * tol J) :
    ∀ e ∈ A.energy, 0 < e → 1/(4*R (12*n)) ≤ e := by
  have c := le_of_mul_le_mul_right ((missed J (12*n)).trans small) (tol_pos J)
  have l : 11*n ≤ hits A (tol J) (12*n) := by
    push_cast at c
    have h : (11:ℝ)*n ≤ hits A (tol J) (12*n) := by linarith
    exact_mod_cast h
  have d : 10*(12*n)+n ≤ 2*D*hits A (tol J) (12*n) := by
    have e := Nat.mul_le_mul_right (hits A (tol J) (12*n)) (show 12 ≤ 2*D by omega)
    omega
  apply finite_gap J (12*n)
  calc
    _ ≤ 2^(10*(12*n)) * (2^n * floorW J) :=
      mul_le_mul_of_nonneg_left long (by positivity)
    _ = 2^(10*(12*n)+n) * floorW J := by rw [pow_add,mul_assoc]
    _ ≤ _ := by
      unfold R
      rw [← pow_mul]
      exact mul_le_mul_of_nonneg_right (pow_le_pow_right₀ (by norm_num) d) (floor_pos J).le

#print axioms missed
#print axioms exclude_by_sum
end Recovery
end ObliqueWilson.Time.Shear.Probe.LocalTime
