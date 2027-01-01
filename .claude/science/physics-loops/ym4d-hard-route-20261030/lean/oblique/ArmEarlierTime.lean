import ArmMinorant

/-! Exact spacing for a target at the k-th tick, with
the grid index k+i tending to infinity. -/
noncomputable section
open MeasureTheory Real Finset StressCharge Filter Topology
namespace ObliqueWilson.Time.Shear.Probe.LocalTime
open Smear Polynomial Moments
namespace Earlier

def offset (k i : ℕ) := (2*before k-1)*before i

theorem split (k i : ℕ) : before i + offset k i = 2*before (k+i) := by
  have h : 1 ≤ before k := one_le_pow₀ (one_le_pow₀ (by decide))
  rw [offset,← one_add_mul,Nat.add_sub_of_le (by omega : 1 ≤ 2*before k)]
  unfold before
  rw [pow_add,mul_pow,mul_assoc]

theorem tick_pos (k : ℕ) : 0 < tick k := by have := R_pos k; unfold tick; positivity

theorem clock (k i : ℕ) : (offset k i:ℝ)*tick (k+i) = 1 - tick k := by
  have a : (before i:ℝ) + offset k i = 2*(before (k+i):ℝ) := by exact_mod_cast split k i
  rw [eq_sub_of_add_eq' a]
  simp only [tick,before,R,pow_add]
  push_cast
  field_simp

theorem available (k i : ℕ) : lengthAt i ≤ 2*width (k+i) := by
  have b := Nat.lt_two_pow_self (n:=k+i)
  have u : (2:ℕ)^(k+i) ≤ width (k+i) := le_self_pow₀ (one_le_pow₀ (by decide)) (by decide)
  unfold lengthAt
  omega

theorem tick_limit (k : ℕ) : Tendsto (fun i => tick (k+i)) atTop (𝓝 0) := by
  have z : Tendsto (fun i : ℕ => R (k+i)) atTop atTop :=
    tendsto_atTop_mono (f:=R) (fun _ => pow_le_pow_right₀ (by norm_num) (by omega))
      (tendsto_pow_atTop_atTop_of_one_lt (by norm_num))
  have u : Tendsto (fun i => R (k+i)^5) atTop atTop :=
    tendsto_atTop_mono (fun i => le_self_pow₀
      (show 1 ≤ R (k+i) from one_le_pow₀ (by norm_num)) (by decide : 5 ≠ 0)) z
  exact tendsto_const_nhds.div_atTop (u.const_mul_atTop (by norm_num : (0:ℝ)<2))

#print axioms split
#print axioms clock
#print axioms available
#print axioms tick_limit
end Earlier
end ObliqueWilson.Time.Shear.Probe.LocalTime
