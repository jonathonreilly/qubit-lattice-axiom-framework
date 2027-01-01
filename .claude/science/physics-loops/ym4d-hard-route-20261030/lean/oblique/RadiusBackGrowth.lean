import RadiusBackLimit

/-! The shell derivative gives enough growth at shorter times to dominate a quadratic price on the short rows. -/
noncomputable section
open MeasureTheory YangMills.Wilson Finset
namespace ObliqueWilson.Time.Staple.Radius
open Fold Wave Information Response Shear
open Strip _root_.ObliqueWilson.Time.Staple.Binary
attribute [local instance] Response.countable Response.prob
variable {N : ℕ} [NeZero N] (β : ℝ) {f : Obs G N}

namespace Averages
open Drift

open Shear.Smear Shear.Probe Shear.Probe.LocalTime StressCharge Filter Topology
open Shear.Probe.LocalTime.Recovery Shear.Ward.Arm Shear.Ward.Arm.Distant
variable {α : Type*} [MeasurableSpace α] (p : FaceRay.Data α) (L : Mesh)


theorem reverse_scale (n : ℕ) :
    (p.u 1).V ≤ (1/R n)^4 * (p.u (1/R n)).V := by
  induction n with
  | zero => simp [R]
  | succ n ih =>
    refine ih.trans ?_
    rw [R_succ,show 1/(2*R n) = 1/R n/2 by ring]
    have h := Shear.Smear.half p (by have := R_pos n; positivity : 0 < 1/R n)
    have s := (p.u (1/R n)).bounds.1
    linarith only [h,mul_nonneg (by positivity : 0 ≤ (1/R n)^4) s]

theorem quadratic (live : 0 < (p.u 1).V) (k : ℕ) :
    (1 / tick k^2) * (p.u 1).V < (p.u (tick k)).V := by
  have v : (p.u 1).V ≤ tick k ^ 4 * (p.u (tick k)).V := by
    have z := reverse_scale p (5*k+1)
    rwa [show 1/R (5*k+1) = tick k by rw [tick,R_succ,R,R,mul_comm 5 k,pow_mul]] at z
  have a := Earlier.tick_pos k
  have d : tick k < 1 := by
    have e : 1 ≤ R k ^ 5 := one_le_pow₀ (one_le_pow₀ (by norm_num))
    rw [tick,div_lt_one (by linarith)]
    linarith
  have r := pos_of_mul_pos_right (live.trans_le v) (by positivity)
  rw [one_div,inv_mul_lt_iff₀ (by positivity)]
  have s : tick k ^ 2 < 1 := by nlinarith only [a,d]
  have e : tick k ^ 4 < tick k ^ 2 := by
    simpa only [mul_one,← pow_add] using
      mul_lt_mul_of_pos_left s (by positivity : 0 < tick k ^ 2)
  exact v.trans_lt (mul_lt_mul_of_pos_right e r)

theorem jump (g : Local p L) (live : 0 < (p.u 1).V) (k : ℕ) :
    ∃ a : ℕ → ℕ, Located L a (tick k) ∧
      ∀ᶠ n in atTop, unitLag L n (step L n) < tick k^2 * unitLag L n (a n) := by
  obtain ⟨a,h,b⟩ := Drift.earlier p L (single L) (Drift.thin p L _ (raw_tables p L g))
    k (quadratic p live k)
  refine ⟨a,h,?_⟩
  filter_upwards [b] with n hn
  rw [single_lag,one_mul,one_div,inv_mul_lt_iff₀ (by have := Earlier.tick_pos k; positivity),
    atHeight,single_pair,← two_mul] at hn
  exact hn

#print axioms reverse_scale
#print axioms quadratic
#print axioms jump
end Averages
end ObliqueWilson.Time.Staple.Radius
