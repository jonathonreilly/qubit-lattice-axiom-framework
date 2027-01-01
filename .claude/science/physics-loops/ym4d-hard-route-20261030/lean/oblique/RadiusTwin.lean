import RadiusPhysical

/-! Raw Wilson time averages without a parity restriction.
Two adjacent copies of the clover yield trapezoidal weights
on the original consecutive time lags. -/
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


def twin : Block L where
  depth _ := 2
  f n _ := clover (side L n)
  odd _ _ := Shear.odd
  fits j := by
    filter_upwards [room_all L j,safe_height L j] with n v a
    have := v.2 j le_rfl
    omega

theorem rev : Recovery.Symmetric L (twin L) := .of_forall fun _ => rfl

def raw (n d : ℕ) := V (L.β n) (clover (side L n)) d
def sample (n t : ℕ) := atHeight L (twin L) n t / 4
def trapezoid (n a m : ℕ) :=
  (∑ i ∈ range (2*m), (raw L n (2*a+i) + raw L n (2*a+i+1))) / (4*m)

theorem three (n t : ℕ) :
    atHeight L (twin L) n t =
      raw L n (2*t) + 2 * raw L n (2*t+1) + raw L n (2*t+2) := by
  let F := fun _ : Fin 2 => clover (side L n)
  change Shear.Probe.pair (L.β n) F F (t+t) = _
  simp only [Shear.Probe.pair,Fin.sum_univ_two,F,Fin.val_zero,Fin.val_one,
    add_zero,← two_mul,raw,V]
  ring

theorem by_pairs (n a m : ℕ) :
    (∑ i ∈ range (2*m), (raw L n (2*a+i) + raw L n (2*a+i+1))) =
      ∑ i ∈ range m, atHeight L (twin L) n (a+i) := by
  induction m with
  | zero => simp
  | succ m ih =>
    rw [Nat.mul_succ,sum_range_succ _ (2*m+1),sum_range_succ _ (2*m),ih,
      sum_range_succ _ m,three,mul_add]
    simp only [← Nat.add_assoc]
    ring

theorem formula (n a m : ℕ) : trapezoid L n a m =
    (∑ i ∈ range m, sample L n (a+i)) / m := by
  rw [trapezoid,by_pairs]
  simp only [sample,← sum_div,div_div]

#print axioms rev
#print axioms three
#print axioms by_pairs
#print axioms formula
end Averages
end ObliqueWilson.Time.Staple.Radius
