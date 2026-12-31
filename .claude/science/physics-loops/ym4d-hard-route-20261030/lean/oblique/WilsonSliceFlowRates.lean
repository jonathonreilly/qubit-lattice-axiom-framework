import WilsonSliceFlowCost

/-! Allow the number of blocks to grow with the cutoff. -/
noncomputable section
open Filter
namespace ObliqueWilson.Time.Transfer

theorem overhead_mul (q : ℕ) {r : ℕ} (p : 0 < r) :
    overhead (q*r) ≤ (overhead q)^r := by
  let C : ℝ := 16*(2*q+1)
  have pc : 2 ≤ C := by unfold C; linarith only [Nat.cast_nonneg (α:=ℝ) q]
  have a : (r:ℝ)*C ≤ C^r := by
    induction r,p using Nat.le_induction with
    | base => simp
    | succ r h ih =>
      rw [Nat.cast_succ,pow_succ]
      have t : (1:ℝ) ≤ r := by exact_mod_cast h
      have c : 0 ≤ C := by linarith only [pc]
      linarith only [mul_le_mul_of_nonneg_right ih c,
        mul_le_mul_of_nonneg_left pc (mul_nonneg (zero_le_one.trans t) c),
        mul_le_mul_of_nonneg_right t c]
  have b : 16*(2*((q:ℝ)*r)+1) ≤ C^r := by
    refine le_trans ?_ a
    unfold C
    linarith only [show (1:ℝ) ≤ r by exact_mod_cast p]
  simp only [overhead,Nat.cast_mul,mul_pow (16 * _) ((60:ℝ)^q) r,← pow_mul]
  exact mul_le_mul_of_nonneg_right b (by positivity)

theorem overhead_scale (q : ℕ) {ε : ℝ} (ep : 0 < ε) :
    ∀ᶠ m : ℕ in atTop, ∀ r : ℕ, 0 < r → overhead (q*r) ≤ ((2:ℝ)^m)^r * ε := by
  let δ := min ε 1
  have pd : 0 < δ := by unfold δ; positivity
  have a : Tendsto (fun m : ℕ => (2:ℝ)^m) atTop atTop :=
    tendsto_pow_atTop_atTop_of_one_lt (by norm_num)
  filter_upwards [a.eventually (eventually_ge_atTop (overhead q/δ))] with m h r p
  have e := pow_le_pow_left₀ (by unfold overhead; positivity) ((div_le_iff₀ pd).mp h) r
  rw [mul_pow] at e
  refine ((overhead_mul q p).trans e).trans (mul_le_mul_of_nonneg_left ?_ (by positivity))
  exact (pow_le_of_le_one pd.le (min_le_right ε 1) p.ne').trans (min_le_left _ _)

theorem fit_mul {q r : ℕ} {t : ℝ} (ht : 1 < t) (qfit : (q:ℝ) ≤ ((q:ℝ)-3+1)*t) :
    ((q*r:ℕ):ℝ) ≤ (((q*r:ℕ):ℝ)-((2*r:ℕ):ℝ)+1)*t := by
  push_cast
  linarith only [mul_le_mul_of_nonneg_right qfit (Nat.cast_nonneg (α:=ℝ) r),ht]

theorem absorb_flow {m r q : ℕ} {w E ε F : ℝ}
    (cost : w^2 * E^2 ≤ ((2:ℝ)^m)^r) (h : overhead (q*r) ≤ ((2:ℝ)^m)^r*ε)
    (a : ((2:ℝ)^m)^(2*r) * F ≤ overhead (q*r) * E^2) :
    w^2 * F ≤ ε := by
  let z := ((2:ℝ)^m)^r
  have p : 0 < z := by unfold z; positivity
  have nn : 0 ≤ overhead (q*r) := by unfold overhead; positivity
  apply le_of_mul_le_mul_left _ (sq_pos_of_pos p)
  rw [Nat.mul_comm,pow_mul] at a
  unfold z at *
  linarith only [mul_le_mul_of_nonneg_left a (sq_nonneg w),
    mul_le_mul_of_nonneg_left cost nn,mul_le_mul_of_nonneg_left h p.le]

#print axioms overhead_mul
#print axioms overhead_scale
#print axioms fit_mul
#print axioms absorb_flow
end ObliqueWilson.Time.Transfer
