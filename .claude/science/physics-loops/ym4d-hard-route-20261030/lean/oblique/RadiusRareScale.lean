import RadiusRareShear

/-! Small probabilities are compared with the actual scaled Wilson reference, before any extrapolation in physical distance. -/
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


def referenceSize (n : ℕ) := (L.β n / 128)^2 * unitLag L n (step L n)

abbrev Deletions := (n : ℕ) → Set (Field G (side L n))

def Negligible (S : Deletions L) :=
  ∃ u : ℕ → ℝ, Tendsto u atTop atTop ∧ ∀ᶠ n in atTop,
    L.β n/2 ≤ 2^(side L n) ∧
    Real.exp (-u n) ≤ referenceSize L n ∧ MeasurableSet (S n) ∧
    (law G (side L n) (L.β n)).real (S n) ≤ Real.exp (-(2*u n))

def remaining (S : Deletions L) (n j : ℕ) :=
  Board.retained (L.β n) (S n) (2 * height L n j)

def budget (u : ℝ) := (2*(3500+2*u)^2+8) * Real.exp (-u)

theorem budget_limit : Tendsto budget atTop (𝓝 0) := by
  have w := (((Real.tendsto_pow_mul_exp_neg_atTop_nhds_zero 2).const_mul 8).add
    ((Real.tendsto_pow_mul_exp_neg_atTop_nhds_zero 1).const_mul 28000)).add
    (Real.tendsto_exp_neg_atTop_nhds_zero.const_mul 24500008)
  simp only [mul_zero,add_zero] at w
  exact w.congr' (.of_forall fun x => by unfold budget; ring)

theorem loss_split (u : ℝ) : Board.loss (2*u) = Real.exp (-u) * budget u := by
  unfold Board.loss budget
  rw [show -(2*u) = -u + -u by ring,Real.exp_add]
  ring

theorem loss_relative {u s x y : ℝ} (e : Real.exp (-u) ≤ s)
    (k : |x-y| ≤ Board.loss (2*u)) :
    |x/s - y/s| ≤ budget u := by
  have p := (Real.exp_pos _).trans_le e
  rw [← sub_div,abs_div,abs_of_pos p,div_le_iff₀ p,mul_comm]
  rw [loss_split] at k
  exact k.trans (mul_le_mul_of_nonneg_right e (by unfold budget; positivity))

#print axioms budget_limit
#print axioms loss_split
#print axioms loss_relative
end Averages
end ObliqueWilson.Time.Staple.Radius
