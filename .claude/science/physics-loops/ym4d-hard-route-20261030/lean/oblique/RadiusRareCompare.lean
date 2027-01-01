import RadiusRareRoutes

/-! The deleted and original correlations are close in a common normalization uniformly in the lag. The retained correlation can have either sign. -/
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


def scaledRead (S : Deletions L) (n j : ℕ) :=
  (p.u 1).V * (remaining L S n j / referenceSize L n)

theorem compare_reads (live : 0 < (p.u 1).V) {S : Deletions L} {n : ℕ} {u : ℝ}
    (room : L.β n/2 ≤ 2^(side L n)) (size : Real.exp (-u) ≤ referenceSize L n)
    (ms : MeasurableSet (S n)) (rare : (law G (side L n) (L.β n)).real (S n) ≤
      Real.exp (-(2*u))) (j : ℕ) :
    |((p.u 1).V / unitLag L n (step L n)) * unitLag L n (height L n j)
      - scaledRead p L S n j| ≤ (p.u 1).V * budget u := by
  have d := Board.delete_event (L.β n) (B:=L.B n+1) rfl (L.bp n) room
    ms rare (2 * height L n j)
  have c : (L.β n/128)^2 ≠ 0 := by
    intro h
    have z := (Real.exp_pos _).trans_le size
    simp [referenceSize,h] at z
  have w := loss_relative size d
  change |(L.β n/128)^2 * unitLag L n (height L n j) / referenceSize L n -
    remaining L S n j / referenceSize L n| ≤ _ at w
  unfold scaledRead referenceSize at *
  rw [mul_div_mul_left _ _ c] at w
  rw [div_mul_eq_mul_div,mul_div_assoc,← mul_sub,abs_mul,abs_of_pos live]
  exact mul_le_mul_of_nonneg_left w live.le

theorem kept_limit (g : Local p L) (live : 0 < (p.u 1).V) {S : Deletions L}
    (h : Negligible L S) (j : ℕ) :
    Tendsto (fun n => scaledRead p L S n j) atTop (𝓝 (p.u (R j)).V) := by
  obtain ⟨u,t,a⟩ := h
  have raw := raw_dyadic p L g live j
  have z := (budget_limit.comp t).const_mul (p.u 1).V
  rw [mul_zero] at z
  have w := raw.sub z
  have v := raw.add z
  rw [sub_zero] at w
  rw [add_zero] at v
  apply tendsto_of_tendsto_of_tendsto_of_le_of_le' w v
  · filter_upwards [a] with n b
    exact sub_le_comm.mp (abs_le.mp (compare_reads p L live b.1 b.2.1 b.2.2.1 b.2.2.2 j)).2
  filter_upwards [a] with n b
  have l := (abs_le.mp (compare_reads p L live b.1 b.2.1 b.2.2.1 b.2.2.2 j)).1
  dsimp only [Function.comp_apply]
  linarith only [l]

#print axioms compare_reads
#print axioms kept_limit
end Averages
end ObliqueWilson.Time.Staple.Radius
