import RadiusCountDrops

/-! Pass strict continuum inequalities to the same box
at finitely many scales and test for the strip alternative. -/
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


open CloverPath

def reading (n j : ℕ) := unitLag L n (height L n j)

def Good (r n j : ℕ) :=
  0 < reading L n (j+1) ∧
  Alternative (L.β n) (side L n) (L.B n+1) (height L n j) (threshold r)

open scoped Classical in
def missed (r m n : ℕ) := ((range m).filter (fun j => ¬Good L r n j)).card

theorem twice_height (n j : ℕ) : height L n (j+1) = height L n j + height L n j := by
  unfold Shear.Probe.height
  rw [pow_succ',mul_assoc,two_mul]

theorem radial (g : Local p L) (live : ∀ x, 0 < x → 0 < (p.u x).V) (j : ℕ) :
    ∀ᶠ n in atTop, 0 < reading L n j ∧
      4 * reading L n (j+1) < reading L n j := by
  have h := fun i => raw_dyadic p L g (live _ one_pos) i
  have a := live _ (R_pos j)
  filter_upwards [raw_live p L g (live _ one_pos),(h j).eventually (lt_mem_nhds a),
    ((h (j+1)).const_mul 4).eventually_lt (h j) (CloverPath.twice p j a)] with n z t u
  have q := div_pos (live _ one_pos) z
  rw [mul_left_comm] at u
  exact ⟨pos_of_mul_pos_right t q.le,lt_of_mul_lt_mul_left u q.le⟩

theorem good_or_costly (r j : ℕ) (g : Local p L)
    (live : ∀ x, 0 < x → 0 < (p.u x).V) :
    ∀ᶠ n in atTop, 4 * reading L n (j+1) ≤ reading L n j ∧
      (¬Good L r n j → threshold r * reading L n (j+1) ≤ reading L n j) := by
  filter_upwards [radial p L g live j,radial p L g live (j+1),room_all L (j+2),
    safe_height L j] with n z k a lo
  refine ⟨z.2.le,fun fail => le_of_not_gt fun d => fail ⟨k.1,?_⟩⟩
  obtain ⟨v,w⟩ := k
  have room := a.2 (j+2) le_rfl
  simp only [reading,twice_height L n (j+1),twice_height L n j] at room v w d
  rw [← two_mul (height L n j + height L n j)] at w
  exact alternative (L.β n) rfl lo (by omega) v d w

#print axioms twice_height
#print axioms radial
#print axioms good_or_costly
end Averages
end ObliqueWilson.Time.Staple.Radius
