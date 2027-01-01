import RadiusRawClock

/-! Recover point values of the original clover
inside the band. No lower bound on the unscaled reference
and no matching of the time parities are required. -/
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


variable {w : ℕ → ℝ} {l : ℕ → ℕ} {c d t : ℝ}

theorem point_limit (nn : ∀ n, 0 ≤ w n) (h : Enclose p L w c d)
    (ht : 0 < t) (lo : c < t) (hi : t < d) (v : AtTime L l t) :
    Tendsto (fun n => w n * raw L n (l n)) atTop (𝓝 (p.u t).V) := by
  let a := fun n => l n/2-1
  let b := fun n => l n/2+1
  have r := nearby L (u:=a) v (fun n => by unfold a; omega)
  have s := nearby L (u:=b) v (fun n => by unfold b; omega)
  apply tendsto_of_tendsto_of_tendsto_of_le_of_le'
    (squeeze p L nn h ht lo hi s) (squeeze p L nn h ht lo hi r)
  · filter_upwards [fit L r ht,fit L s ht] with n u z
    exact mul_le_mul_of_nonneg_left (bounds L (k:=l n) u.1 (by unfold a at *; omega)
      (by unfold b; omega) z.2).1 (nn n)
  filter_upwards [fit L r ht,fit L s ht] with n u z
  exact mul_le_mul_of_nonneg_left (bounds L (k:=l n) u.1 (by unfold a at *; omega)
    (by unfold b; omega) z.2).2 (nn n)

def single : Block L where
  depth _ := 1
  f n _ := clover (side L n)
  odd _ _ := Shear.odd
  fits := Circle.space L

theorem single_rev : Recovery.Symmetric L (single L) := .of_forall fun _ => rfl

theorem single_pair (n t : ℕ) :
    Shear.Probe.pair (L.β n) ((single L).f n) ((single L).f n) t = raw L n t := by
  let F := fun _ : Fin 1 => clover (side L n)
  change Shear.Probe.pair (L.β n) F F t = _
  rw [Shear.Probe.pair,Fin.sum_univ_one,Fin.sum_univ_one]
  rfl

theorem single_lag (n k : ℕ) :
    lag L (single L) n k = unitLag L n (k*step L n) := by
  rw [lag,single_pair,← two_mul]
  rfl

#print axioms point_limit
#print axioms single_rev
#print axioms single_pair
#print axioms single_lag
end Averages
end ObliqueWilson.Time.Staple.Radius
