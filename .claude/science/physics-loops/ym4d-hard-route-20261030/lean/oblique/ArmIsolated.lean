import ArmDivergence

/-! Only two dyadic lags besides the common reference. The outer
list may be arbitrarily sparse. No uniform bound on the
unsampled differences is required. -/
noncomputable section
open MeasureTheory YangMills.Wilson Finset
namespace ObliqueWilson.Time.Shear.Ward
open Fold Wave Response Columns Information Information.Junction Overlap.Two
attribute [local instance] Response.countable Response.prob
namespace Arm
variable {N : ℕ} [NeZero N] (β : ℝ)

open Smear Probe Probe.LocalTime StressCharge Filter
open Probe.LocalTime.Recovery
namespace Distant
variable {α : Type*} [MeasurableSpace α] (p : FaceRay.Data α)

variable (L : Mesh) (X : Block L)

def isolatedCost (j n : ℕ) := R j^2 * Recovery.difference L X j (5*j) n

def Isolated : Prop := ∃ C : ℝ, ∃ᶠ j in atTop, ∃ᶠ n in atTop,
  isolatedCost L X j n ≤ C * lag L X n 1

theorem contrast_eq (j : ℕ) : contrast p j = R j^2 * fall p j (5*j) := by
  rw [contrast,profile,profile,fall,show j+5*j = 6*j by omega]
  ring

variable (g : Tables p L X) (ok : Probe.LocalTime.Aligned L) (rev : Recovery.Symmetric L X)
variable {A : Axis} {D : ℕ} (J : Rotation A D) (hd : 6 ≤ D)
  (rad : Radial p) (upper : ∀ t, 0 < t → A.signal t ≤ (p.u t).H)

include g ok rev

theorem paired {C : ℝ} {j : ℕ} (h : ∃ᶠ n in atTop,
    isolatedCost L X j n ≤ C * lag L X n 1) : contrast p j ≤ C * (p.u 1).V := by
  have a : 0 < R j^2 := pow_pos (R_pos _) _
  have u : testAt L X j (5*j) (C / R j^2) := by
    refine h.mono fun n hn => ?_
    rw [div_mul_eq_mul_div,le_div_iff₀ a,mul_comm]
    exact hn
  rw [contrast_eq,mul_comm,← le_div_iff₀ a,← div_mul_eq_mul_div]
  exact Recovery.transfer p L X g ok rev u

include J hd rad upper in
theorem obstruction (low : ¬ Gap A) (C : ℝ) :
    ∀ᶠ j in atTop, ∀ᶠ n in atTop, C * lag L X n 1 < isolatedCost L X j n := by
  filter_upwards [(divergence p J hd rad upper low).eventually
    (eventually_gt_atTop (C * (p.u 1).V))] with j h
  by_contra e
  exact h.not_ge (paired p L X g ok rev (by simpa [Filter.Frequently] using e))

include J hd rad upper in
theorem gap_of_isolated (a : Isolated L X) : Gap A := by
  by_contra low
  obtain ⟨C,t⟩ := a
  obtain ⟨j,f,q⟩ := (t.and_eventually (obstruction p L X g ok rev J hd rad upper low C)).exists
  obtain ⟨n,h,u⟩ := (f.and_eventually q).exists
  exact u.not_ge h

#print axioms contrast_eq
#print axioms paired
#print axioms obstruction
#print axioms gap_of_isolated
end Distant
end Arm
end ObliqueWilson.Time.Shear.Ward
