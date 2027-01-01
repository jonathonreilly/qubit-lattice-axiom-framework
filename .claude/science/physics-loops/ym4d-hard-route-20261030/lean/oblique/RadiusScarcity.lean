import RadiusThreshold

/-! Failure of the contraction tests bounds the product on
every fitting arc. The tolerance can depend on C but is then
fixed for every sufficiently fine mesh and every arc length. -/
noncomputable section
open MeasureTheory YangMills.Wilson Finset
namespace ObliqueWilson.Time.Staple.Radius
open Fold Wave Information Response Columns Shear
open Strip _root_.ObliqueWilson.Time.Staple.Binary
attribute [local instance] Response.countable Response.prob
variable {N : ℕ} [NeZero N] (β : ℝ) {f : Obs G N}

namespace Spatial
open Response.Screen
open Sweep

open Shear.Smear Shear.Probe Shear.Probe.LocalTime StressCharge Filter Topology
open Shear.Probe.LocalTime.Recovery Shear.Ward.Arm Shear.Ward.Arm.Distant
variable {α : Type*} [MeasurableSpace α] (p : FaceRay.Data α) (L : Mesh)

variable {C η ε : ℝ} {B s : ℕ}

def Rare (C η : ℝ) : Prop :=
  ∀ᶠ n in atTop, let s := Shear.Probe.step L n
    ∀ m : ℕ, 2*(m*s) ≤ L.B n+1 →
      η*unitLag L n s ≤
        4 * rateAt C ^ Spatial.count (L.β n) (side L n) (L.B n+1) s m C η

theorem increase (z : 0 ≤ V β (clover N) (2*s)) (le : 2048*η ≤ ε)
    (h : Control β N B s (rateAt C) (2048*η)) :
    Control β N B s (rateAt C) ε := by
  obtain ⟨τ,i,j,l,r,q,a,b,c,d,e,f,g,t⟩ := h
  exact ⟨τ,i,j,l,r,q,a,b,c,d,e,f,g,t.trans (mul_le_mul_of_nonneg_right le z)⟩

theorem scarce (nn : 0 ≤ C) (failure : ¬ Tests L (rateAt C)) :
    ∃ η : ℝ, 0 < η ∧ Rare L C η := by
  unfold Tests at failure
  push Not at failure
  obtain ⟨ε,ep,f⟩ := failure
  let η := min 1 (ε/2048)
  have p : 0 < η := by unfold η; positivity
  have u : η ≤ 1 := min_le_left _ _
  have le : 2048*η ≤ ε := by linarith only [show η ≤ ε/2048 from min_le_right _ _]
  refine ⟨η,p,?_⟩
  unfold Rare
  filter_upwards [f,room_mul L 3,safe L] with n bad hi lo
  dsimp only
  intro m room
  by_contra! h
  apply bad
  exact increase _ (Shear.Smear.pos _ (B:=L.B n+1) rfl lo (by omega) Shear.odd) le
    (threshold _ rfl (by omega) lo (by omega) room nn p u h)

#print axioms increase
#print axioms scarce
end Spatial
end ObliqueWilson.Time.Staple.Radius
