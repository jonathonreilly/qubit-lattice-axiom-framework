import ChargePower

/-! The dyadic weight lies within a factor four of power 8+2/q.
Any fixed geometric gain over the eighth power suffices at an
appropriate finite degree. -/
noncomputable section
open MeasureTheory Real Finset StressCharge Filter Topology
namespace ObliqueWilson.Time.Shear.Probe.LocalTime.Endpoint
open Smear
variable {A : Axis} {D q : ℕ} (J : Rotation A D) (hd : q+5 ≤ D)
variable {α : Type*} [MeasurableSpace α] (p : FaceRay.Data α)
  (curl : ∀ t, 0 < t → A.signal t = (p.u t).H)

variable {p} (L : Mesh) (X : Block L)

theorem geometric {ρ : ℝ} (hr : 1 < ρ) (g : 4 ≤ ρ^q) (j : ℕ) :
    load q j ≤ R j ^ 8 * ρ^j := by
  apply mul_le_mul_of_nonneg_left _ (pow_pos (R_pos _) _).le
  have e : R (j/q)^2 = (4:ℝ)^(j/q) := by
    rw [R,← pow_mul,mul_comm (j/q),pow_mul]
    norm_num
  rw [e]
  refine (pow_le_pow_left₀ (by norm_num) g (j/q)).trans ?_
  rw [← pow_mul]
  exact pow_le_pow_right₀ hr.le (Nat.mul_div_le j q)

theorem exact_power (hq : 0 < q) (j : ℕ) :
    (load q j)^q ≤ (R j)^(8*q+2) ∧
    (R j)^(8*q+2) ≤ (4*load q j)^q := by
  have l : R (j/q)^q ≤ R j := by
    rw [R,← pow_mul]
    exact mono (Nat.div_mul_le_self _ _)
  have r : R j ≤ ((2:ℝ) * R (j/q))^q := by
    rw [← R_succ,show R (j/q+1) = (2:ℝ)^(j/q+1) by rfl,← pow_mul]
    apply mono
    have a := Nat.mod_add_div j q
    have b := Nat.mod_lt j hq
    rw [Nat.succ_mul,mul_comm (j/q)]
    omega
  have t := R_pos j
  have u := R_pos (j/q)
  rw [load,pow_add,pow_mul,mul_pow,← pow_mul (R (j/q)),mul_comm 2 q,pow_mul]
  constructor
  · exact mul_le_mul_of_nonneg_left (pow_le_pow_left₀ (by positivity) l _) (by positivity)
  · have a := mul_le_mul_of_nonneg_left (pow_le_pow_left₀ t.le r 2)
      (show 0 ≤ (R j^8)^q by positivity)
    refine a.trans_eq ?_
    rw [← pow_mul (2*R (j/q)),mul_comm q 2,pow_mul,
      ← mul_pow, mul_pow 2]
    congr 1
    ring

def Gain (ρ : ℝ) : Prop := ∃ C : ℝ, 0 < C ∧
  ∃ᶠ k in atTop, ∃ᶠ n in atTop, R (k+1)^8 * ρ^(k+1) *
    lag L X n (2^(k+1)+1) ≤ C * lag L X n 1

theorem of_gain {ρ : ℝ} (hr : 1 < ρ) (g : 4 ≤ ρ^q) (h : Gain L X ρ) :
    TwoReadings L X q := by
  obtain ⟨C,hC,a⟩ := h
  have nn : ∀ᶠ n in atTop, 0 ≤ lag L X n 1 := by
    simpa only [← at_scale,pow_zero] using positive L X 0
  refine ⟨C,hC,a.mono fun k u => (u.and_eventually nn).mono ?_⟩
  rintro n ⟨b,c⟩
  rcases le_total 0 (lag L X n (2^(k+1)+1)) with d|d
  · exact (mul_le_mul_of_nonneg_right (geometric hr g _) d).trans b
  · exact (mul_nonpos_of_nonneg_of_nonpos (load_pos _ _).le d).trans (mul_nonneg hC.le c)

theorem degree_of_gain {ρ : ℝ} (hr : 1 < ρ) (h : Gain L X ρ) :
    ∃ q : ℕ, 0 < q ∧ TwoReadings L X q := by
  obtain ⟨m,b⟩ := pow_unbounded_of_one_lt (4:ℝ) hr
  have a : 0 < m := Nat.pos_of_ne_zero (fun z => by rw [z,pow_zero] at b; norm_num at b)
  exact ⟨m,a,of_gain L X hr b.le h⟩

#print axioms geometric
#print axioms exact_power
#print axioms of_gain
#print axioms degree_of_gain
end ObliqueWilson.Time.Shear.Probe.LocalTime.Endpoint
