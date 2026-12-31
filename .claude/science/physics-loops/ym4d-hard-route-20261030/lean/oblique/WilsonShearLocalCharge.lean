import WilsonShearLocalSquare
import WilsonShearSixth

/-! Compare the charge envelope directly. Heat times up to twice
the sampled radius and all later times use different estimates. -/
noncomputable section
open MeasureTheory Real Finset StressCharge Filter Topology
namespace ObliqueWilson.Time.Shear.Probe.LocalTime
open Smear

variable {A : Axis} {D : ℕ} (J : Rotation A D) (hd : 6 ≤ D)

variable {α : Type*} [MeasurableSpace α] (p : FaceRay.Data α)
  (curl : ∀ t, 0 < t → A.signal t = (p.u t).H)

include curl in
theorem tail {x u : ℝ} (hx : 0 < x) (xu : 2*x ≤ u) :
    u^8 * A.Q u ≤ 128 * (x^6 * (p.u x).V) := by
  have h : 0 < u := by linarith
  have a := FaceRay.support (a:=0) p (show 0 < u/2 by positivity) h
  rw [exp_zero,one_mul,sub_zero,one_mul] at a
  have b := (p.u u).bounds.2.2.2
  rw [p.derivative _ h] at b
  have c := (A.realize _ h).symm.trans (curl _ h)
  have g : u^2 * A.Q u ≤ 2 * (p.u (u/2)).V := by
    linarith only [a,b,c,(p.u u).bounds.1]
  linarith only [mul_le_mul_of_nonneg_left g (show 0 ≤ u^6 by positivity),
    sixth p hx (show x ≤ u/2 by linarith)]

include hd in
theorem rescale {s u q W : ℝ} (hs : 0 < s) (hu : 0 < u)
    (w : 0 ≤ W) {k : ℕ} (hk : k ≤ 12)
    (v : s^10 * (u^k*q) ≤ W*s^k) :
    s^10 * q ≤ W*(max 1 (s/u))^(2*D) := by
  have a : s^10 * q ≤ W*(s/u)^k := by
    rw [div_pow,← mul_div_assoc,le_div_iff₀ (by positivity)]
    linarith only [v]
  refine a.trans (mul_le_mul_of_nonneg_left ?_ w)
  exact (pow_le_pow_left₀ (by positivity) (le_max_right 1 (s/u)) k).trans
    (pow_le_pow_right₀ (le_max_left _ _) (by omega))

include hd J curl in
theorem cap {s x : ℝ} (hs : 1 ≤ s) (hx : 0 < x)
    (cold : J.B ≤ floorW J * s^2)
    (mid : 2 * (p.u (1/2)).V * (2*x)^4 ≤ floorW J * s^2)
    (hot : 128 * (x^6 * (p.u x).V) * s^2 ≤ floorW J)
    (u : ℝ) (hu : 0 < u) : s^10 * A.Q u ≤ floorW J * (max 1 (s/u))^(2*D) := by
  have ss : 0 < s := by linarith
  have w := (floor_pos J).le
  by_cases low : u ≤ 1
  · rw [max_eq_right ((one_le_div hu).mpr (low.trans hs)),div_pow,← mul_div_assoc,
      le_div_iff₀ (by positivity)]
    have a := pow_le_pow_right₀ hs (show 12 ≤ 2*D by omega)
    have b := (J.small_time u hu low).trans cold
    linarith only [mul_le_mul_of_nonneg_left a w,
      mul_le_mul_of_nonneg_left b (show 0 ≤ s^10 by positivity)]
  by_cases late : 2*x ≤ u
  · refine rescale hd ss hu w (k:=8) (by decide) ?_
    have a := mul_le_mul_of_nonneg_right (tail p curl hx late) (sq_nonneg s)
    linarith only [mul_le_mul_of_nonneg_left (a.trans hot) (show 0 ≤ s^8 by positivity)]
  refine rescale hd ss hu w (k:=12) le_rfl ?_
  have v := tail p curl (show (0:ℝ)<1/2 by norm_num) (show 2*(1/2) ≤ u by linarith)
  have e := pow_le_pow_left₀ hu.le (not_le.mp late).le 4
  have b : u^12 * A.Q u ≤ floorW J * s^2 := by
    linarith only [mid,mul_le_mul_of_nonneg_right v (show 0 ≤ u^4 by positivity),
      mul_le_mul_of_nonneg_left e (p.u (1/2)).bounds.1]
  linarith only [mul_le_mul_of_nonneg_left b (show 0 ≤ s^10 by positivity)]

#print axioms tail
#print axioms cap
end ObliqueWilson.Time.Shear.Probe.LocalTime
