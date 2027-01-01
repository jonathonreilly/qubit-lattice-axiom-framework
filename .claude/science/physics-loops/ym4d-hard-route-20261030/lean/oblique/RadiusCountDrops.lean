import RadiusLongStrip

/-! Count scales using only products of inequalities.
Every step costs a factor of four. Each exception consumes
a further eight times r powers of two. -/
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


variable (u : ℕ → ℝ) (bad : ℕ → Prop) [DecidablePred bad] (r : ℕ)

def threshold (r : ℕ) := 4 * R (8*r)

theorem multiply (m : ℕ) (base : ∀ i < m, 4 * u (i+1) ≤ u i)
    (extra : ∀ i < m, bad i → threshold r * u (i+1) ≤ u i) :
    R (2*m + 8*r*((range m).filter bad).card) * u m ≤ u 0 := by
  induction m with
  | zero => simp [R]
  | succ m ih =>
    have z := ih (fun i l => base i (by omega)) (fun i l => extra i (by omega))
    let a := 2*m + 8*r*((range m).filter bad).card
    rw [range_add_one,filter_insert]
    by_cases k : bad m
    · have v : m ∉ (range m).filter bad := fun h =>
        (lt_irrefl m) (mem_range.mp (mem_filter.mp h).1)
      rw [if_pos k,card_insert_of_notMem v,show 2*(m+1)+8*r*(((range m).filter bad).card+1)
        = a+(2+8*r) by unfold a; ring]
      have e : R (a+(2+8*r)) = R a * threshold r := by
        rw [threshold,R,pow_add (2:ℝ) a,pow_add (2:ℝ) 2]
        norm_num [R]
      rw [e,mul_assoc]
      exact (mul_le_mul_of_nonneg_left (extra m (Nat.lt_succ_self m) k) (R_pos a).le).trans z
    rw [if_neg k,show 2*(m+1)+8*r*((range m).filter bad).card = a+2 by unfold a; ring]
    rw [show R (a+2) = R a * 4 by simp [R,pow_add]; ring,mul_assoc]
    exact (mul_le_mul_of_nonneg_left (base m (Nat.lt_succ_self m)) (R_pos a).le).trans z

theorem few (m : ℕ) (base : ∀ i < m, 4 * u (i+1) ≤ u i)
    (extra : ∀ i < m, bad i → threshold r * u (i+1) ≤ u i)
    (nn : 0 ≤ u m) (high : u 0 < R m ^ 10 * u m) :
    r * ((range m).filter bad).card < m := by
  by_contra! h
  have k : m*10 ≤ 2*m + 8*r*((range m).filter bad).card := by rw [mul_assoc]; omega
  have a := pow_le_pow_right₀ (by norm_num : (1:ℝ) ≤ 2) k
  rw [pow_mul] at a
  exact high.not_ge ((mul_le_mul_of_nonneg_right a nn).trans (multiply u bad r m base extra))

#print axioms multiply
#print axioms few
end Averages
end ObliqueWilson.Time.Staple.Radius
