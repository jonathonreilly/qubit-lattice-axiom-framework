import ChargePolynomial

/-! Keep the full decay of old contributions to W. At a sample 8R_j
the shell bound controls every new contribution thereafter. -/
noncomputable section
open MeasureTheory Real Finset StressCharge Filter Topology
namespace ObliqueWilson.Time.Shear.Probe.LocalTime.Endpoint
open Smear
variable {A : Axis} {D q : ℕ} (J : Rotation A D) (hd : q+5 ≤ D)
variable {α : Type*} [MeasurableSpace α] (p : FaceRay.Data α)
  (curl : ∀ t, 0 < t → A.signal t = (p.u t).H)

def K : ℝ := 2^10 * 128 * 8^6 * 16^2
def sampleV (j : ℕ) := (p.u (8 * R j)).V
def load (q j : ℕ) := R j ^ 8 * R (j/q) ^ 2

theorem kpos : 0 < K := by unfold K; positivity

theorem mono {i j : ℕ} (h : i ≤ j) : R i ≤ R j :=
  pow_le_pow_right₀ (by norm_num) h

theorem splitR (m n : ℕ) : R (m+n) = R m * R n := pow_add _ _ _

theorem one (m : ℕ) : 1 ≤ R m := one_le_pow₀ (by norm_num)

theorem load_pos (q j : ℕ) : 0 < load q j :=
  mul_pos (pow_pos (R_pos _) _) (pow_pos (R_pos _) _)

theorem window (j m : ℕ) : R (j+4+m) = 16 * R j * R m := by
  rw [splitR,splitR,show R 4 = 16 by norm_num [R]]
  ring

include curl in
theorem fresh (j m : ℕ) :
    2^10 * (R (j+4+m)^10 * A.Q (R (j+4+m))) ≤ K * (R j^8 * sampleV p j) * R m^2 := by
  have r := R_pos j
  have a : 2 * (8*R j) ≤ R (j+4+m) := by
    rw [window]
    linarith only [mul_le_mul_of_nonneg_left (one m) r.le]
  have v := tail p curl (show 0 < 8*R j by positivity) a
  have b := mul_le_mul_of_nonneg_left v (sq_nonneg (R (j+4+m)))
  rw [window] at b ⊢
  unfold K sampleV
  linarith only [b]

include hd in
theorem old (n : ℕ) :
    2^10 * W J n / R (2*D) ≤ W J n / R q^2 := by
  have r : (2:ℝ)^10 * R q^2 ≤ R (2*D) := by
    rw [R,← pow_mul,← pow_add]
    exact mono (by omega)
  rw [div_le_div_iff₀ (R_pos _) (pow_pos (R_pos _) _)]
  linarith only [mul_le_mul_of_nonneg_right r (W_nonnegative J n)]

include hd curl in
theorem propagate (j m : ℕ) :
    W J (j+4+m) ≤ max (W J (j+4) / R (q*m)^2) (K * (R j^8 * sampleV p j) * R m^2) := by
  have s := R_pos q
  have k : 0 ≤ K * (R j^8 * sampleV p j) :=
    mul_nonneg kpos.le (mul_nonneg (pow_pos (R_pos _) _).le (p.u _).bounds.1)
  induction m with
  | zero => simp [R]
  | succ m ih =>
    rw [← Nat.add_assoc,W]
    have r : K * (R j^8 * sampleV p j) * R m^2 ≤ K * (R j^8 * sampleV p j) * R (m+1)^2 :=
      mul_le_mul_of_nonneg_left (pow_le_pow_left₀ (R_pos _).le (mono (by omega)) 2) k
    refine max_le ((old J hd _).trans ?_) ((fresh p curl j m).trans (r.trans (le_max_right _ _)))
    rcases le_max_iff.mp ih with h|h
    · apply le_max_of_le_left
      rw [Nat.mul_succ,splitR,mul_pow,← div_div]
      exact div_le_div_of_nonneg_right h (by positivity)
    · exact le_max_of_le_right ((div_le_self (W_nonnegative _ _)
        (one_le_pow₀ (one q))).trans (h.trans r))

#print axioms fresh
#print axioms old
#print axioms propagate
end ObliqueWilson.Time.Shear.Probe.LocalTime.Endpoint
