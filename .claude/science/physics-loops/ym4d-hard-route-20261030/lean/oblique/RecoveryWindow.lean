import RecoveryTail
import WilsonPlaneEnvelope

/-! An upper bound on the adjacent drops controls the entire
charge envelope. One small drop over a sufficiently long interval
then excludes low energies. -/
noncomputable section
open MeasureTheory Real Finset StressCharge Filter Topology
namespace ObliqueWilson.Time.Shear.Probe.LocalTime
open Smear Polynomial
namespace Recovery

open Wave.Band.Transverse
variable {α : Type*} [MeasurableSpace α] (p : FaceRay.Data α)

def Flat : Prop :=
  (∃ B : ℝ, 0 < B ∧ ∀ᶠ j in atTop, fall p j 1 ≤ B) ∧
  ∀ m : ℕ, ∀ ε : ℝ, 0 < ε → ∃ᶠ j in atTop, fall p j m ≤ ε

theorem small_tail (h : Flat p) {ε : ℝ} (e : 0 < ε) :
    ∃ᶠ j in atTop, ∀ m, fall p j m ≤ ε := by
  obtain ⟨⟨B,b,t⟩,d⟩ := h
  obtain ⟨s,hs⟩ := eventually_atTop.1 t
  obtain ⟨m,l⟩ := pow_unbounded_of_one_lt (2*B / (ε/2)) (by norm_num : (1:ℝ) < 4)
  have a : 2*B / 4^m ≤ ε/2 := (div_le_iff₀ (by positivity)).mpr (by
    rw [mul_comm (ε/2)]
    exact ((div_lt_iff₀ (half_pos e)).mp l).le)
  refine ((d m (ε/2) (half_pos e)).and_eventually (eventually_ge_atTop s)).mono ?_
  rintro j ⟨hj,sj⟩ k
  rcases le_total k m with km|mk
  · have z := sixth p (R_pos (j+k)) (show R (j+k) ≤ R (j+m) from
      pow_le_pow_right₀ (by norm_num) (by omega))
    exact (mul_le_mul_of_nonneg_left (sub_le_sub_left z (scaled p (R j))) (sq_nonneg (R j))).trans
      (hj.trans (half_le_self e.le))
  obtain ⟨i,rfl⟩ := Nat.exists_eq_add_of_le mk
  rw [split_fall]
  have c := tail_bound p b i (j+m) (fun r hr => hs r (by omega))
  linarith only [hj,(div_le_div_of_nonneg_right c (by positivity : (0:ℝ) ≤ 4^m)).trans a]

variable {A : Axis} {D : ℕ} (J : Rotation A D) (hd : 6 ≤ D)

include hd in
theorem cap {s : ℕ} {C : ℝ} (pay : ∀ j, s ≤ j → reading A (j+1) ≤ C) :
    ∀ j, s ≤ j → W J (j+1) ≤ max (W J (s+1)) (4096*C) := by
  intro j hj
  induction j,hj using Nat.le_induction with
  | base => exact le_max_left _ _
  | succ j hj ih =>
    have a := scale_step J hd (j+1) 0
    simp only [Nat.add_zero,pow_zero,mul_one,zero_add,one_mul,pow_one] at a
    have b := W_nonnegative J (j+1+1)
    refine le_trans (show W J (j+1+1) ≤ 4*W J (j+1+1) by linarith) (a.trans ?_)
    exact max_le ih (le_max_of_le_right
      (mul_le_mul_of_nonneg_left (pay j hj) (by norm_num)))

include J hd in
theorem gap_of_flat (b : Radial p) (upper : ∀ t, 0 < t → A.signal t ≤ (p.u t).H)
    (h : Flat p) : Gap A := by
  obtain ⟨B,hB,u⟩ := h.1
  obtain ⟨s,hs⟩ := eventually_atTop.1 u
  have z := cap J hd (s:=s) (C:=3072*(2*B)) (fun j hj =>
    tail_price p A b upper j (fun m => tail_bound p hB m j (fun i hi => hs i (hj.trans hi))))
  have pos := floor_pos J
  obtain ⟨r,hr⟩ := pow_unbounded_of_one_lt
    (max (W J (s+1)) (4096*(3072*(2*B))) / floorW J) (by norm_num : (1:ℝ) < 4)
  obtain ⟨j,a,hj⟩ := ((small_tail p h (ε:=floorW J / (1024^r*3072))
    (by positivity)).and_eventually (eventually_ge_atTop s)).exists
  have cur := mul_le_mul_of_nonneg_left (tail_price p A b upper j a)
    (show (0:ℝ) ≤ 1024^r by positivity)
  rw [← mul_assoc,mul_div_cancel₀ _ (by positivity)] at cur
  have q := R_pos (j+1+r)
  exact ⟨A.excited,1/(4*R (j+1+r)),by positivity,Curvature.window J hd (j+1) r
    ((z j hj).trans ((div_lt_iff₀ pos).mp hr).le) cur⟩

#print axioms small_tail
#print axioms cap
#print axioms gap_of_flat
end Recovery
end ObliqueWilson.Time.Shear.Probe.LocalTime
