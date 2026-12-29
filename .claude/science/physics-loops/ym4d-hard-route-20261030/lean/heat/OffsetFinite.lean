import OffsetRaw

/-!
A quantitative test on a single finite prefix with the constants
of the charge theorem. Failure of a gap forces at least logarithmic
negative growth of the signed sums.
-/
noncomputable section
open MeasureTheory Real FaceRay Finset Filter Topology StressCharge
namespace Offset

variable {A : Axis} {D : ℕ} (P : Rotation A D)

theorem charge_decay (h : 6 ≤ D) (i : ℕ) :
    StressCharge.W P (i+1) ≤ StressCharge.W P i / 4 + 1024 * reading A i := by
  have a := W_nonnegative P i
  have b := reading_pos (A := A) i
  have r : 4096 ≤ R (2*D) := calc
    (4096:ℝ) = 2^12 := by norm_num
    _ ≤ R (2*D) := pow_le_pow_right₀ (by norm_num) (by omega)
  rw [StressCharge.W]
  apply max_le
  · apply le_trans _ (le_add_of_nonneg_right (by positivity))
    rw [div_le_iff₀ (R_pos _)]
    linarith only [mul_le_mul_of_nonneg_left r a]
  · unfold reading
    rw [A.realize _ (R_pos i)]
    linarith only [a]

theorem charge_sum (h : 6 ≤ D) (n : ℕ) {e : ℝ} (he : e ∈ A.energy) (ep : 0 < e)
    (low : e < 1/(4*R (n+4))) :
    3/4*n*floorW P + StressCharge.W P (n+4) ≤
      StressCharge.W P 4 + 1024 * ∑ i ∈ range n, reading A (i+4) := by
  have g := paid P (n+4) e he ep low
  clear low
  induction n with
  | zero => simp
  | succ n ih =>
    have k := ih (fun j hj => g j (by omega))
    rw [sum_range_succ,Nat.cast_succ]
    linarith only [k, charge_decay P h (n+4),g (n+4) (by omega)]

variable {α : Type*} [MeasurableSpace α] (p : Data α)
  (curl : ∀ t, 0 < t → A.signal t = (p.u t).H)

include curl in
theorem blocks (n : ℕ) :
    (∑ i ∈ range n, reading A (i+4)) ≤
      16^10 * ∑ j ∈ Ico 1 (2^n), debit p unit j := by
  induction n with
  | zero => simp
  | succ n ih =>
    have a := block p A.Q A.pos A.decay
      (fun t ht => (curl t ht).symm.trans (A.realize _ ht)) n
    rw [sum_range_succ, reading, curl _ (R_pos _),
      ← sum_Ico_consecutive _ (one_le_pow₀ (by decide : (1:ℕ) ≤ 2) (n := n))
        (pow_le_pow_right₀ (by decide : (1:ℕ) ≤ 2) (Nat.le_succ n)), mul_add]
    exact add_le_add ih a

def initial := (∑ j ∈ Ico 1 7, debit p unit j) + 7/12*reserve p unit 6

theorem integer_cost (ch : Channels p) {n : ℕ} (hn : 6 ≤ n) :
    (∑ j ∈ Ico 1 n, debit p unit j) ≤ initial p - 7/12*total p unit n := by
  have r : 0 ≤ reserve p unit n := mul_nonneg (by positivity) (positive _).1
  have h := ledger p ch unit_pos hn
  unfold initial
  have i := sum_Ico_consecutive (debit p unit) (by decide : 1 ≤ 7) (show 7 ≤ n+1 by omega)
  have j := sum_Ico_succ_top (show 1 ≤ n by omega) (debit p unit)
  linarith only [i,j,debit_nn p unit n,r,h]

def intercept := StressCharge.W P 4 + 1024 * 16^10 * initial p
def factor : ℝ := 1024 * 16^10 * (7/12)

include curl in
theorem soft_cost (ch : Channels p) (h : 6 ≤ D) {n : ℕ} (hn : 3 ≤ n)
    {e : ℝ} (he : e ∈ A.energy) (ep : 0 < e) (low : e < 1/(4*R (n+4))) :
    factor * total p unit (2^n) + 3/4*n*floorW P ≤ intercept P p := by
  have nn : 6 ≤ (2:ℕ)^n :=
    le_trans (by decide : 6 ≤ (2:ℕ)^3) (pow_le_pow_right₀ (by decide) hn)
  unfold factor intercept
  linarith only [charge_sum P h n he ep low,W_nonnegative P (n+4),
    blocks p curl n,integer_cost p ch nn]

include curl in
theorem finite (ch : Channels p) (h : 6 ≤ D) {n : ℕ} (hn : 3 ≤ n)
    (test : intercept P p < factor * total p unit (2^n) + 3/4*n*floorW P) :
    Gap A ∧ ∀ e ∈ A.energy, 0 < e → 1/(4*R (n+4)) ≤ e := by
  have g : ∀ e ∈ A.energy, 0 < e → 1/(4*R (n+4)) ≤ e := by
    intro e he ep
    exact le_of_not_gt fun low => (not_le.mpr test) (soft_cost P p curl ch h hn he ep low)
  have := R_pos (n+4)
  exact ⟨⟨A.excited,_,by positivity,g⟩,g⟩

include curl P in
theorem sublinear (ch : Channels p) (h : 6 ≤ D)
    (test : ∀ ε : ℝ, 0 < ε → ∃ᶠ n : ℕ in atTop, -ε*n ≤ total p unit (2^n)) : Gap A := by
  have f := floor_pos P
  have a : 0 < factor := by unfold factor; positivity
  obtain ⟨k,hk⟩ := exists_nat_gt (4*intercept P p/floorW P)
  obtain ⟨n,b,hn,kn⟩ := ((test (floorW P/(2*factor)) (by positivity)).and_eventually
    ((eventually_ge_atTop 3).and (eventually_ge_atTop k))).exists
  refine (finite P p curl ch h hn ?_).1
  have j := mul_le_mul_of_nonneg_left b a.le
  rw [← mul_assoc,mul_neg,show factor * (floorW P / (2*factor)) = floorW P/2
      by field_simp] at j
  have z : 4*intercept P p < n*floorW P :=
    (div_lt_iff₀ f).mp (hk.trans_le (by exact_mod_cast kn))
  linarith only [j,z]

#print axioms charge_decay
#print axioms charge_sum
#print axioms blocks
#print axioms integer_cost
#print axioms soft_cost
#print axioms finite
#print axioms sublinear
end Offset
