import RadiusBackDecay

/-! Normalizing the variance of a time average by the actual reference correlation. Signed weights with total one are allowed on any set of at most M times the reference half-lag. -/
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


open Columns

def assembled (n : ℕ) (c : ℕ → ℝ) := Noise.row (L.β n) (side L n) (L.B n+1) c

def unitWeight (n : ℕ) (M : ℝ) (c : ℕ → ℝ) : Prop :=
  ∃ s : Finset ℕ, s ⊆ range (L.B n+1) ∧ (s.card : ℝ) ≤ M * step L n ∧
    ∑ i ∈ s, c i = 1

theorem cost_min {n : ℕ} {M : ℝ} {c : ℕ → ℝ} (h : unitWeight L n M c) :
    1 ≤ M * (step L n:ℝ) * ∑ i ∈ range (L.B n+1), c i^2 := by
  obtain ⟨s,hs,hc,h⟩ := h
  have k := sq_sum_le_card_mul_sum_sq (s:=s) (f:=c)
  rw [h,one_pow] at k
  exact k.trans (mul_le_mul hc (sum_le_sum_of_subset_of_nonneg hs
    (fun _ _ _ => sq_nonneg _)) (sum_nonneg fun _ _ => sq_nonneg _)
    ((Nat.cast_nonneg _).trans hc))

theorem floor_avg {n : ℕ} {M : ℝ} {c : ℕ → ℝ}
    (hn : 8 ≤ side L n) (h : unitWeight L n M c) :
    Noise.floorCost ≤ M * (step L n:ℝ) * Q (L.β n) (assembled L n c) := by
  have k := (Noise.variance_bounds (L.β n) (B:=L.B n+1) rfl hn (L.bp n) c).1
  have d := mul_le_mul_of_nonneg_right (cost_min L h) Noise.strictly.le
  obtain ⟨s,_,b,_⟩ := h
  have m := mul_le_mul_of_nonneg_left k ((Nat.cast_nonneg _).trans b)
  unfold assembled
  linarith only [d,m]

#print axioms cost_min
#print axioms floor_avg
end Averages
end ObliqueWilson.Time.Staple.Radius
