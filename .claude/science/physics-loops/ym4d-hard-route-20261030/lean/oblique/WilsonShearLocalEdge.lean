import WilsonShearLocalCharge

/-! One small value of t¹⁰ V(8t) excludes all positive energies
below an explicit multiple of t⁻² in the charge axis. -/
noncomputable section
open MeasureTheory Real Finset StressCharge Filter Topology
namespace ObliqueWilson.Time.Shear.Probe.LocalTime
open Smear

variable {A : Axis} {D : ℕ} (J : Rotation A D) (hd : 6 ≤ D)

variable {α : Type*} [MeasurableSpace α] (p : FaceRay.Data α)
  (curl : ∀ t, 0 < t → A.signal t = (p.u t).H)

def ready (m : ℕ) : Prop :=
  max J.B (2*(p.u (1/2)).V*16^4) ≤ floorW J * (R m)^2

def price (m : ℕ) := floorW J / (128 * 8^6 * R m ^ 2)

theorem prepare : ∃ m, ready J p m := by
  obtain ⟨m,a⟩ := pow_unbounded_of_one_lt (max J.B (2*(p.u (1/2)).V*16^4) / floorW J)
    (by norm_num : (1:ℝ) < 4)
  have n : (4:ℝ)^m = R m ^ 2 := by
    rw [R,← pow_mul,mul_comm m,pow_mul]; norm_num
  rw [n,div_lt_iff₀ (floor_pos J),mul_comm _ (floorW J)] at a
  exact ⟨m,a.le⟩

theorem price_pos (m : ℕ) : 0 < price J m := by
  have := floor_pos J
  have := R_pos m
  unfold price
  positivity

include hd curl in
theorem single_edge (m j : ℕ) (a : ready J p m)
    (b : R j ^ 10 * (p.u (8*R j)).V ≤ price J m) :
    ∀ e ∈ A.energy, 0 < e → 1/(4*R (m+2*j)) ≤ e := by
  have y : R (m+2*j) = R m * R j ^ 2 := by
    unfold R
    rw [pow_add,mul_comm 2 j,pow_mul]
  have q : 1 ≤ R j := one_le_pow₀ (by norm_num : (1:ℝ) ≤ 2)
  have s : 1 ≤ R (m+2*j) := one_le_pow₀ (by norm_num : (1:ℝ) ≤ 2)
  have h := R_pos j
  have u := R_pos m
  obtain ⟨cold,mid⟩ := max_le_iff.mp a
  have v := (le_div_iff₀ (show 0 < 128 * 8^6 * R m ^ 2 by positivity)).mp b
  have w := floor_pos J
  have k : (J.charge (m+2*j))^2 ≤ J.C * floorW J := by
    refine J.compare _ _ w.le (cap J hd p curl s (show 0 < 8*R j by positivity) ?_ ?_ ?_)
    · rw [y]
      linarith only [cold,mul_le_mul_of_nonneg_left (one_le_pow₀ (n:=4) q)
        (show 0 ≤ floorW J * R m ^ 2 by positivity)]
    · rw [y]
      linarith only [mul_le_mul_of_nonneg_right mid (show 0 ≤ R j ^ 4 by positivity)]
    · rw [y]
      linarith only [v]
  rw [floorW,mul_div_cancel₀ _ J.const_pos.ne'] at k
  exact exclude J _ (by nlinarith only [k,budget_pos J])

#print axioms prepare
#print axioms price_pos
#print axioms single_edge
end ObliqueWilson.Time.Shear.Probe.LocalTime
