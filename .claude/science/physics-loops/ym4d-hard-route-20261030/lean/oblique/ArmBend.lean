import ArmCover

/-! The square is bounded by the earlier forecast, mode by
mode. Doubling the polynomial degree suffices. -/
noncomputable section
open MeasureTheory YangMills.Wilson Finset
namespace ObliqueWilson.Time.Shear.Ward
namespace Arm

open Smear Probe Probe.LocalTime StressCharge Filter Topology
open Probe.LocalTime.Recovery
namespace Distant.Single.Packet
open Real Polynomial
variable {α : Type*} [MeasurableSpace α] (p : FaceRay.Data α)


def half (j k : ℕ) : ℝ[X] := q (2*j) ^ (2*k*2^j:ℕ)

theorem degree (j k : ℕ) (fit : 2*k ≤ 2^j) :
    (half j k).natDegree ≤ width j := by
  have a : (q (2*j)).natDegree ≤ 2^(2*j) := by
    unfold q
    apply (natDegree_C_mul_le _ _).trans
    exact (natDegree_add_le _ _).trans (max_le (by simp) (deg _))
  rw [half,natDegree_pow]
  apply (Nat.mul_le_mul (Nat.mul_le_mul_right _ fit) a).trans
  rw [mul_comm 2 j,pow_mul,width]
  exact le_of_eq (by ring)

theorem enclose (j k : ℕ) {x : ℝ} (hx : 0 ≤ x) (ht : x ≤ 1) :
    x^(steps j k) ≤ (half j k).eval x ^ 2 ∧
    (half j k).eval x ^ 2 ≤ (short j k).eval x + Recovery.cost j k 1 * (x-1)^2 := by
  let n := 2*j
  let m := (2*k*2^j:ℕ)
  obtain ⟨a,b⟩ := LocalTime.unit n hx ht
  have u : (q n).eval x ^ 2 ≤ 1 := by
    rw [eval_q]
    exact pow_le_one₀ (by linarith only [a]) (by linarith only [b])
  have h : 0 ≤ (q n).eval x ^ 2 - (bend n).eval x := by
    rw [eval_q]
    linarith only [sq_nonneg (1-(bend n).eval x)]
  have d := Recovery.powers (sq_nonneg _) a u b m
  simp only [one_pow,mul_one,abs_of_nonneg h] at d
  have z := mul_le_mul_of_nonneg_left (difference hx ht n) (Nat.cast_nonneg (α:=ℝ) m)
  rw [half,short,eval_pow,eval_pow,← pow_mul,mul_comm _ 2,pow_mul,← count_steps,
    pow_mul x,Recovery.cost,one_mul,← Recovery.count_cost]
  refine ⟨pow_le_pow_left₀ (by positivity) (cover hx ht n) m,?_⟩
  change (eval x (q n) ^ 2)^m ≤ (eval x (bend n))^m + m * ((4:ℝ)^n)^2 * (x-1)^2
  linarith only [(abs_le.mp d).2,z]

#print axioms degree
#print axioms enclose
end Distant.Single.Packet
end Arm
end ObliqueWilson.Time.Shear.Ward
