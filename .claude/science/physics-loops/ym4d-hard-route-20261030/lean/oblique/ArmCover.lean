import ArmFiniteTest

/-! A polynomial square above the exact power on [0,1].
Averaging with one before taking the square preserves the
derivative at one. -/
noncomputable section
open MeasureTheory YangMills.Wilson Finset
namespace ObliqueWilson.Time.Shear.Ward
namespace Arm

open Smear Probe Probe.LocalTime StressCharge Filter Topology
open Probe.LocalTime.Recovery
namespace Distant.Single.Packet
open Real Polynomial
variable {α : Type*} [MeasurableSpace α] (p : FaceRay.Data α)


def q (n : ℕ) : ℝ[X] := C (1/2) * (1 + bend n)

theorem eval_q (n : ℕ) (x : ℝ) :
    (q n).eval x = (1 + (bend n).eval x)/2 := by simp [q]; ring

variable {x : ℝ} (hx : 0 ≤ x) (ht : x ≤ 1)
include hx ht

theorem increase (n : ℕ) : (q n).eval x ^ 4 ≤ (q (n+1)).eval x := by
  obtain ⟨a,b⟩ := LocalTime.unit n hx ht
  have e : 0 ≤ 15 - 6*(bend n).eval x - (bend n).eval x ^ 2 := by
    nlinarith only [a,b,mul_le_mul_of_nonneg_left b a]
  rw [eval_q,eval_q,bend,eval_pow,eval_sub,eval_mul,eval_C,eval_one]
  linarith only [mul_nonneg (sq_nonneg (1 - (bend n).eval x)) e]

theorem cover (n : ℕ) : x^(4^n:ℕ) ≤ (q n).eval x ^ 2 := by
  induction n with
  | zero =>
    rw [eval_q,bend,eval_X,pow_zero,pow_one]
    linarith only [sq_nonneg (1-x)]
  | succ n ih =>
    rw [pow_succ (4:ℕ),pow_mul]
    refine (pow_le_pow_left₀ (pow_nonneg hx _) ih 4).trans ?_
    rw [← pow_mul,mul_comm 2,pow_mul]
    exact pow_le_pow_left₀ (by positivity) (increase hx ht n) 2

theorem difference (n : ℕ) :
    (q n).eval x ^ 2 - (bend n).eval x ≤ ((4:ℝ)^n)^2 * (x-1)^2 := by
  have v := LocalTime.unit n hx ht
  have e : (q n).eval x ^ 2 ≤ (q n).eval x := by
    rw [eval_q]
    have a : (1 + (bend n).eval x)/2 ≤ 1 := by linarith only [v.2]
    rw [sq]
    exact mul_le_of_le_one_right (by linarith only [v.1]) a
  have a := (cover hx ht n).trans e
  have h := Recovery.powers hx zero_le_one ht le_rfl ((4:ℕ)^n)
  simp only [one_pow,mul_one] at h
  have b : (1-(bend n).eval x)/2 ≤ (4:ℝ)^n * |x-1| := by
    rw [eval_q] at a
    push_cast at h
    linarith only [a,(abs_le.mp h).1]
  have d := pow_le_pow_left₀ (by linarith only [v.2]) b 2
  rw [mul_pow,sq_abs] at d
  rw [eval_q]
  linarith only [d]

#print axioms increase
#print axioms cover
#print axioms difference
end Distant.Single.Packet
end Arm
end ObliqueWilson.Time.Shear.Ward
