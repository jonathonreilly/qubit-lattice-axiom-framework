import RecoveryDrop

/-! Bounds on finite dyadic intervals. The far endpoint of each
interval is fixed before taking the continuum limit. -/
noncomputable section
open MeasureTheory Real Finset StressCharge Filter Topology
namespace ObliqueWilson.Time.Shear.Probe.LocalTime
open Smear Polynomial
namespace Recovery

variable {α : Type*} [MeasurableSpace α] (p : FaceRay.Data α)

def fall (j m : ℕ) := (R j)^2 * (scaled p (R j) - scaled p (R (j+m)))

theorem split_fall (j m k : ℕ) :
    fall p j (m+k) = fall p j m + fall p (j+m) k / 4^m := by
  have a : R (j+m) = R j * R m := pow_add _ _ _
  have c : R m ^ 2 = 4^m := by
    unfold R
    rw [← pow_mul,Nat.mul_comm,pow_mul]
    norm_num
  unfold fall
  rw [← Nat.add_assoc,a,mul_pow,c]
  field_simp
  ring

theorem tail_bound {B : ℝ} (hb : 0 < B) (m j : ℕ)
    (h : ∀ i, j ≤ i → fall p i 1 ≤ B) : fall p j m ≤ 2*B := by
  induction m generalizing j with
  | zero => simp [fall,hb.le]
  | succ m ih =>
    rw [Nat.add_comm m,split_fall]
    have a := ih (j+1) (fun i hi => h i (by omega))
    norm_num
    linarith only [a,h j le_rfl,hb]

variable (A : Axis)

theorem tail_price (b : Radial p) (upper : ∀ t, 0 < t → A.signal t ≤ (p.u t).H)
    (j : ℕ) {B : ℝ} (h : ∀ m, fall p j m ≤ B) :
    reading A (j+1) ≤ 3072 * B := by
  have x := R_pos j
  have r : reading A (j+1) = 1024 * R j ^ 2 * (R j^8 * A.Q (2*R j)) := by
    rw [reading,A.realize _ (R_pos _),R_succ]
    ring
  by_contra! a
  have pos := sub_pos.mpr a
  obtain ⟨m,hm⟩ := pow_unbounded_of_one_lt
    (3072 * (R j)^2 * scaled p (R j) / (reading A (j+1) - 3072*B))
    (by norm_num : (1:ℝ) < 2)
  have y : 2*R j ≤ R (j+(m+1)) := by
    rw [← R_succ]
    exact pow_le_pow_right₀ (by norm_num) (by omega)
  have d := drop p A b upper x y
  have t : 3072 * R j^2 * (R j / R (j+(m+1)) * scaled p (R j)) <
      reading A (j+1) - 3072*B := by
    rw [show R (j+(m+1)) = R j * R (m+1) from pow_add _ _ _,
      div_mul_eq_div_div,div_self x.ne',one_div,inv_mul_eq_div,← mul_div_assoc]
    exact (div_lt_iff₀ (R_pos _)).mpr (by
      rw [mul_comm (reading _ _ - _)]
      exact (div_lt_iff₀ pos).mp (hm.trans_le (pow_le_pow_right₀ (by norm_num) (by omega))))
  have l := h (m+1)
  unfold fall at l
  linarith only [t,l,r,mul_le_mul_of_nonneg_left d (sq_nonneg (R j))]

#print axioms split_fall
#print axioms tail_bound
#print axioms tail_price
end Recovery
end ObliqueWilson.Time.Shear.Probe.LocalTime
