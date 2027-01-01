import ArmRelative
import ArmResolution
import RecoveryMean

/-! Specialize to the single clover block. Factor out the common
normalization at each refinement before comparing the lists. -/
noncomputable section
open MeasureTheory YangMills.Wilson Finset
namespace ObliqueWilson.Time.Shear.Ward
open Fold Wave Response Columns Information Information.Junction Overlap.Two
attribute [local instance] Response.countable Response.prob
namespace Arm
variable {N : ℕ} [NeZero N] (β : ℝ)

open Smear Probe Probe.LocalTime StressCharge Filter
open Probe.LocalTime.Recovery
variable (L : Mesh)

def bare (n j : ℕ) :=
  V (L.β n) (stress (L.β n) (side L n)) (2 * height L n j)

def spatialLag (n s j : ℕ) :=
  Columns.time (L.β n) (wallScore (L.β n) s (side L n)) (height L n j)

def signed (f : ℕ → ℝ) (m : ℕ) :=
  ∑ j ∈ range m, R j ^ 8 * (f j - 64 * f (j+1))

theorem at_origin (f : Obs G N) :
    Columns.expand (fun x => if x = 0 then 1 else 0) f = f := by
  classical
  simp [Columns.expand,ite_smul,tr_zero]

theorem sample_eq (n j : ℕ) :
    lag L (Circle.localBlock L) n (2^j) = L.Z n ^ 2 * bare L n j := by
  let F := L.Z n • stress (L.β n) (side L n)
  let U := (L.Z n * L.β n) • Columns.expand (fun x => if x = 0 then 1 else 0)
    (clover (side L n))
  have a : U = F := by
    unfold U
    rw [at_origin,mul_smul]
    rfl
  change Probe.pair (L.β n) (fun _ : Fin 1 => U) (fun _ : Fin 1 => U)
    (Probe.height L n j + Probe.height L n j) = _
  rw [a,Probe.pair,Fin.sum_univ_one,Fin.sum_univ_one]
  simp only [Fin.val_zero,add_zero]
  change V (L.β n) F (Probe.height L n j + Probe.height L n j) = _
  rw [← two_mul]
  exact rescale _ _ _ _

theorem list_eq (m n : ℕ) :
    sumDiff L (Circle.localBlock L) m n = L.Z n ^ 2 * signed (bare L n) m := by
  unfold sumDiff signed
  rw [mul_sum]
  refine sum_congr rfl fun j _ => ?_
  unfold Recovery.difference
  rw [sample_eq,sample_eq,show R 1 = 2 by norm_num [R]]
  ring

theorem room_all (m : ℕ) : ∀ᶠ n in atTop,
    4 ≤ step L n ∧ ∀ j ≤ m, 4 * height L n j ≤ L.B n + 1 := by
  filter_upwards [safe L,Circle.space L (m+2)] with n a b
  refine ⟨a,fun j h => ?_⟩
  have v : height L n j ≤ height L n m :=
    Nat.mul_le_mul_right _ (Nat.pow_le_pow_right (by decide : 0 < 2) h)
  rw [show height L n (m+2) = 4 * height L n m by unfold Probe.height; rw [pow_add]; ring] at b
  omega

#print axioms sample_eq
#print axioms list_eq
#print axioms room_all
end Arm
end ObliqueWilson.Time.Shear.Ward
