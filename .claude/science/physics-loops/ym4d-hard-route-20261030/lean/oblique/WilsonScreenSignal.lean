import WilsonScreenTariff
import WilsonTransversePeak

/-!
A gapless axis forces a positive continuum endpoint at every
fixed scale. Together with minimum this tests absolute summation
without requiring a uniform bound on the initial power.
-/
noncomputable section
open YangMills.Wilson MeasureTheory StressCharge Filter
namespace ObliqueWilson.Response.Screen
open Fold Wave Wave.Band Wave.Band.Transverse

variable {A : Axis} {n : ℕ} (P : Rotation A n) (hd : 6 ≤ n)
  {α : Type*} [MeasurableSpace α] (p : FaceRay.Data α)
  (curl : ∀ t, 0 < t → A.signal t = (p.u t).H)

include P hd in
theorem all_scales (low : ¬Gap A) (j : ℕ) : 0 < A.signal (R j) := by
  have big : Tendsto (fun m : ℕ => (4:ℝ)^m) atTop atTop :=
    tendsto_pow_atTop_atTop_of_one_lt (by norm_num)
  obtain ⟨m,hm⟩ := (big.eventually (eventually_ge_atTop (W P j / floorW P))).exists
  have early := (div_le_iff₀ (floor_pos P)).mp hm
  have late := mul_lt_mul_of_pos_left (sustained P low (j+m))
    (by positivity : (0:ℝ) < 4^m)
  obtain ⟨k,_,hit⟩ := scale_hit P hd j m early late
  have h := lt_trans (mul_pos (by positivity : (0:ℝ) < 4^m) (floor_pos P)) hit
  rw [reading,A.realize _ (R_pos _)] at h
  have b := R_pos (j+k)
  have a : 0 < A.Q (R (j+k)) :=
    pos_of_mul_pos_right (pos_of_mul_pos_right (pos_of_mul_pos_right h
      (by positivity)) (by positivity)) (by positivity)
  have e : R j ≤ R (j+k) :=
    pow_le_pow_right₀ (by norm_num : (1:ℝ) ≤ 2) (Nat.le_add_right j k)
  rw [A.realize _ (R_pos _)]
  exact mul_pos (pow_pos (R_pos _) _) (a.trans_le (A.decay _ _ (R_pos _) e))

include P hd curl in
theorem endpoint (low : ¬Gap A) (k : ℕ) : 0 < (p.u (R (k+8))).pair 0 0 := by
  have a := all_scales P hd low (k+8)
  rw [curl _ (R_pos _)] at a
  linarith only [a,charge_le (p.u (R (k+8)))]

#print axioms all_scales
#print axioms endpoint
end ObliqueWilson.Response.Screen
