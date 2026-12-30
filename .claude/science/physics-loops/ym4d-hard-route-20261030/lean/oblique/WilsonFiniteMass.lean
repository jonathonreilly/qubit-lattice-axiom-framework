import WilsonGaugeProduct

/-!
A finite physical list with a certified one-sided matching error
suffices for an explicit spectral exclusion. The continuum data,
including the rotation bound, remain hypotheses.
-/
noncomputable section
open MeasureTheory YangMills.Wilson StressCharge
namespace ObliqueWilson.Wave.Band.Transverse
open Fold

variable {A : Axis} {D : ℕ} (P : Rotation A D) (hd : 6 ≤ D)

theorem early_bound (n : ℕ) : W P n ≤ 1024^n * P.B := by
  induction n with
  | zero => simp [W]
  | succ n ih =>
    have b : R n ^ 10 * A.Q (R n) ≤ W P n := by
      simpa only [div_self (R_pos n).ne',max_self,one_pow,mul_one] using
        StressCharge.majorant P n (R n) (R_pos n)
    have c : 1 ≤ R (2*D) := one_le_pow₀ (by norm_num)
    have d : 0 ≤ W P n := W_nonnegative _ _
    rw [W,pow_succ' (1024:ℝ) n]
    apply max_le
    · have q : (2:ℝ)^10 * W P n / R (2*D) ≤ 2^10 * W P n :=
        div_le_self (by positivity) c
      linarith only [q,ih]
    · linarith only [b,ih]

variable {α : Type*} [MeasurableSpace α] (p : FaceRay.Data α)
  (curl : ∀ t, 0 < t → A.signal t = (p.u t).H)
  {G : GaugeModel} [SecondCountableTopology G.Carrier]
  (ct : Continuous G.normalizedRealTrace) (c : Cutoff) (w : ℝ) (j m : ℕ)

def calibrated (G : GaugeModel) (ε : ℝ) : Prop :=
  ∀ k < m, 256^k * ((p.u (R (j+8+k))).pair 0 0 -
    w^2 * pair G c.beta (location c (j+k))) ≤ ε

include ct in
theorem one_list (r : ℕ → ℝ) (step : ∀ k < m, power c G (j+k+1) ≤ r k * power c G (j+k))
    (fits : ∀ k < m, room c (j+k)) {ε : ℝ} (ep : 0 ≤ ε) (matchOne : calibrated p c w j m G ε)
    {k : ℕ} (hk : k < m) :
    1024^k * (p.u (R (j+8+k))).pair 0 0 ≤
      4^m * (penalty r m * (w^2 * power c G j) + ε) := by
  let x (n : ℕ) := w^2 * power c G (j+n)
  have t : ∀ n, 0 ≤ x n := fun n => mul_nonneg (sq_nonneg _) (power_nn _ _ _)
  have a : ∀ n < m, x (n+1) ≤ r n * x n := by
    intro n hn
    unfold x
    rw [← Nat.add_assoc,mul_left_comm (r n)]
    exact mul_le_mul_of_nonneg_left (step n hn) (sq_nonneg _)
  have b := ratio_prefix x r m t a k hk.le
  have e := mul_le_mul_of_nonneg_left (matchOne k hk) (by positivity : (0:ℝ) ≤ 4^k)
  rw [← mul_assoc,← mul_pow,show (4:ℝ)*256=1024 by norm_num] at e
  have h : w^2 * pair G c.beta (location c (j+k)) ≤ x k :=
    mul_le_mul_of_nonneg_left ((le_abs_self _).trans (lattice c ct (j+k) (fits k hk))) (sq_nonneg _)
  have y := mul_le_mul_of_nonneg_left h (by positivity : (0:ℝ) ≤ 1024^k)
  have z := mul_le_mul_of_nonneg_right (show (4:ℝ)^k ≤ 4^m by gcongr; norm_num) ep
  change _ ≤ 4^m * (penalty r m * x 0 + ε)
  linarith only [b,e,y,z]

include hd curl ct in
theorem finite_mass (r : ℕ → ℝ) (step : ∀ k < m, power c G (j+k+1) ≤ r k * power c G (j+k))
    (fits : ∀ k < m, room c (j+k)) {ε : ℝ} (ep : 0 ≤ ε) (matchOne : calibrated p c w j m G ε)
    (early : 1024^(j+8) * P.B ≤ 4^m * floorW P)
    (small : factor (j+8) * (penalty r m * (w^2 * power c G j) + ε) ≤ floorW P) :
    ∀ e ∈ A.energy, 0 < e → 1/(4 * R (j+8+m)) ≤ e := by
  intro e he hp
  by_contra! low
  have v := paid P (j+8+m) e he hp low _ le_rfl
  obtain ⟨k,hk,b⟩ := scale_hit P hd (j+8) m ((early_bound P _).trans early)
    (mul_lt_mul_of_pos_left v (by positivity))
  have u := one_list p ct c w j m r step fits ep matchOne hk
  apply (b.trans_le (transverse_read p curl (j+8) k)).not_ge
  rw [mul_assoc]
  refine (mul_le_mul_of_nonneg_left u (factor_pos _).le).trans ?_
  rw [mul_left_comm (factor _)]
  exact mul_le_mul_of_nonneg_left small (by positivity)

#print axioms early_bound
#print axioms one_list
#print axioms finite_mass
end ObliqueWilson.Wave.Band.Transverse
