import ArmBend

/-! The long moment lies below a square of a short polynomial
and that square lies below the forecast. -/
noncomputable section
open MeasureTheory YangMills.Wilson Finset
namespace ObliqueWilson.Time.Shear.Ward
namespace Arm

open Smear Probe Probe.LocalTime StressCharge Filter Topology
open Probe.LocalTime.Recovery
namespace Distant.Single.Packet
open Real Polynomial
variable {α : Type*} [MeasurableSpace α] (p : FaceRay.Data α)


def form (j k : ℕ) (f : ℕ → ℝ) :=
  ∑ a ∈ range (width j+1), ∑ b ∈ range (width j+1),
    (half j k).coeff a * (half j k).coeff b * f (a+b)

theorem expand (j k : ℕ) (fit : 2*k ≤ 2^j) (E V : ℝ) :
    form j k (Recovery.sample j E V) =
      exp (-E)*V*((half j k).eval (exp (-tick j * E)))^2 := by
  rw [eval_eq_sum_range' (Nat.lt_succ_of_le (degree j k fit)),sq,
    Finset.sum_mul_sum,mul_sum,form]
  refine sum_congr rfl fun a _ => ?_
  rw [mul_sum]
  refine sum_congr rfl fun b _ => ?_
  rw [Recovery.monomial,pow_add]
  ring

theorem mode (j k : ℕ) (fit : 2*k ≤ 2^j) {E A : ℝ} (h : 0 ≤ E) (a : 0 ≤ A) :
    exp (-(k+1:ℝ)*E)*A ≤ form j k (Recovery.sample j E A) ∧
    form j k (Recovery.sample j E A) ≤ forecast j k (Recovery.sample j E A) := by
  have r := R_pos j
  have u : exp (-tick j*E) ≤ 1 := by
    rw [exp_le_one_iff,neg_mul]
    unfold tick
    exact neg_nonpos.mpr (by positivity)
  have eq : exp (-(k+1:ℝ)*E)*A = exp (-E)*A*exp (-tick j*E)^(steps j k) := by
    rw [← exp_nat_mul,show -(k+1:ℝ)*E = -E+(steps j k:ℝ)*(-tick j*E)
      by rw [← time_step j k]; ring,exp_add]
    ring
  have p : 0 ≤ exp (-E)*A := by positivity
  obtain ⟨l,v⟩ := enclose j k (exp_pos _).le u
  rw [eq,expand j k fit,forecast,substitute j k (by omega),Recovery.second,
    Recovery.monomial,Recovery.monomial,Recovery.monomial]
  exact ⟨mul_le_mul_of_nonneg_left l p,
    (mul_le_mul_of_nonneg_left v p).trans_eq (by ring)⟩

#print axioms expand
#print axioms mode
end Distant.Single.Packet
end Arm
end ObliqueWilson.Time.Shear.Ward
