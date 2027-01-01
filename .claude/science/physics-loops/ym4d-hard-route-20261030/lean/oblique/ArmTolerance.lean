import ArmForecast

/-! Uniform per-entry errors propagated through the signed
polynomial and the second difference. -/
noncomputable section
open MeasureTheory YangMills.Wilson Finset
namespace ObliqueWilson.Time.Shear.Ward
namespace Arm

open Smear Probe Probe.LocalTime StressCharge Filter Topology
open Probe.LocalTime.Recovery
namespace Distant.Single
open Real Polynomial
variable {α : Type*} [MeasurableSpace α] (p : FaceRay.Data α)


def weight (j k : ℕ) :=
  (∑ i ∈ range (2*width j+1), |(short j k).coeff i|) + 4 * Recovery.cost j k 1

def close (j : ℕ) (f g : ℕ → ℝ) (ε : ℝ) :=
  ∀ i, i ≤ 2*width j → |f i - g i| ≤ ε

theorem reverse {f g : ℕ → ℝ} {j : ℕ} {ε : ℝ} (a : close j f g ε) :
    close j g f ε := fun i h => (abs_sub_comm _ _).trans_le (a i h)

theorem weight_nonneg (j k : ℕ) : 0 ≤ weight j k :=
  add_nonneg (sum_nonneg fun _ _ => abs_nonneg _)
    (by have := R_pos j; unfold Recovery.cost; positivity)

theorem error {f g : ℕ → ℝ} {j : ℕ} {ε : ℝ} (a : close j f g ε) (k : ℕ) :
    forecast j k f ≤ forecast j k g + weight j k * ε := by
  have w : 1 ≤ width j := by unfold width; exact one_le_pow₀ (one_le_pow₀ (by decide))
  have b : second f - second g ≤ 4*ε := by
    unfold Recovery.second
    linarith only [abs_le.mp (a 0 (by omega)),abs_le.mp (a 1 (by omega)),
      abs_le.mp (a 2 (by omega))]
  have u : estimate j k f - estimate j k g ≤
      (∑ i ∈ range (2*width j+1), |(short j k).coeff i|)*ε := by
    rw [Recovery.estimate,Recovery.estimate,← sum_sub_distrib,sum_mul]
    apply sum_le_sum
    intro i hi
    rw [← mul_sub]
    refine (le_abs_self _).trans ?_
    rw [abs_mul]
    exact mul_le_mul_of_nonneg_left (a i (Nat.le_of_lt_succ (mem_range.mp hi))) (abs_nonneg _)
  unfold forecast weight
  linarith only [u,mul_le_mul_of_nonneg_left b
    (show 0 ≤ Recovery.cost j k 1 by have := R_pos j; unfold Recovery.cost; positivity)]

def extra (i : ℕ) := (2:ℕ)^i-1

theorem offset (i : ℕ) : (extra i:ℝ)+1 = R i := by simp [extra,R]

theorem certified {f : ℕ → ℝ} {j i : ℕ} {ε : ℝ} (fit : extra i ≤ 2^j)
    (a : close j (data (still p) origin j) f ε) :
    (p.u 1).V ≤ f 0 + ε ∧
    (p.u (R i)).V ≤ forecast j (extra i) f + weight j (extra i) * ε := by
  have h := (abs_le.mp (a 0 (Nat.zero_le _))).2
  rw [data,show LocalTime.time j 0 = 1 by simp [LocalTime.time],point_value p one_pos] at h
  have t := heat p fit
  rw [offset] at t
  exact ⟨by linarith only [h],t.trans (error a _)⟩

#print axioms weight_nonneg
#print axioms error
#print axioms certified
end Distant.Single
end Arm
end ObliqueWilson.Time.Shear.Ward
