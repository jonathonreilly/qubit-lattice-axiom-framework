import RadiusRareScale

/-! The cost of excluding all long paths with high mean scaled action, allowing every origin on the torus. -/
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


def routeSet (k : ℕ → ℕ) : Deletions L := fun n =>
  ⋃ x : Site (side L n), Board.hotRoute (L.β n) x (k n) (k n+1) 6

def Visible (k : ℕ → ℕ) : Prop :=
  Tendsto k atTop atTop ∧ ∀ᶠ n in atTop,
    L.β n/2 ≤ 2^(side L n) ∧ (side L n:ℝ)^4 ≤ Real.exp (k n+1) ∧
    Real.exp (-(k n + 1 : ℝ)) ≤ referenceSize L n

theorem routes_negligible {k : ℕ → ℕ} (h : Visible L k) :
    Negligible L (routeSet L k) := by
  refine ⟨fun n => (k n:ℝ)+1,?_,?_⟩
  · exact tendsto_atTop_mono (fun n => le_add_of_nonneg_right zero_le_one)
      (tendsto_natCast_atTop_atTop.comp h.1)
  filter_upwards [h.2] with n a
  refine ⟨a.1,a.2.2,MeasurableSet.iUnion (fun x => Board.route_meas _ x _ _ _),?_⟩
  have t (x : Site (side L n)) :
      (law G _ (L.β n)).real (Board.hotRoute (L.β n) x (k n) (k n+1) 6) ≤
        Real.exp (-3*(k n + 1)) := by
    simpa only [show (3:ℝ)+3=6 by norm_num] using Board.simple_average (L.β n) x
      (B:=L.B n+1) rfl (L.bp n) a.1 (k n) (by norm_num : (0:ℝ) ≤ 3)
  unfold routeSet
  refine (measureReal_iUnion_fintype_le _).trans
    ((sum_le_sum (fun x _ => t x)).trans ?_)
  rw [sum_const,nsmul_eq_mul,Line.card_sites,Nat.cast_pow]
  refine (mul_le_mul_of_nonneg_right a.2.1 (Real.exp_pos _).le).trans ?_
  rw [← Real.exp_add,Real.exp_le_exp]
  linarith only

#print axioms routes_negligible
end Averages
end ObliqueWilson.Time.Staple.Radius
