import ArmWindow

/-! An explicit source on one periodic Wilson mesh. Its squared
conditional expectation is exactly the short quadratic form. -/
noncomputable section
open MeasureTheory YangMills.Wilson Finset
namespace ObliqueWilson.Time.Shear.Ward
namespace Arm

open Smear Probe Probe.LocalTime StressCharge Filter Topology
open Probe.LocalTime.Recovery
namespace Distant.Single.Packet
open Real Polynomial
variable {α : Type*} [MeasurableSpace α] (p : FaceRay.Data α)

open Wave Response Columns Information
attribute [local instance] Response.countable Response.prob

variable (L : Mesh) (X : Block L)


def depth (n : ℕ) := L.B n + 1 - 4

def Room (n j : ℕ) := 4 ≤ Probe.step L n ∧
  LocalTime.pos L n j (LocalTime.width j) + X.depth n + 4 ≤ L.B n+1

def mask {n j : ℕ} (h : Room L X n j) : Region (side L n) :=
  (slab (N:=side L n) (B:=L.B n+1) (d:=depth L n) rfl (by
    have b : 4 ≤ LocalTime.pos L n j (LocalTime.width j) := h.1.trans (Nat.le_add_right _ _)
    have a := h.2
    unfold depth
    omega) (by have a := h.2; unfold depth; omega)).closed

def field (n j k : ℕ) : Obs G (side L n) :=
  ∑ a ∈ range (LocalTime.width j+1), (half j k).coeff a •
    ∑ i : Fin (X.depth n), front (depth L n) (LocalTime.pos L n j a + i.val) (X.f n i)

theorem gram {n j : ℕ} (h : Room L X n j) (k : ℕ) :
    form j k (table L X n j) =
      Q (L.β n) ((mask L X h).given ct (L.β n) (field L X n j k)) := by
  have per : side L n = 2*(L.B n+1) := rfl
  have b : 4 ≤ LocalTime.pos L n j (LocalTime.width j) := h.1.trans (Nat.le_add_right _ _)
  have r := h.2
  have lo : 4 ≤ depth L n := by unfold depth; omega
  have hi : depth L n+4 ≤ L.B n+1 := by unfold depth; omega
  let V (i : ℕ) := Probe.packet (L.β n) per lo hi (X.f n) (LocalTime.pos L n j i)
  let s := range (LocalTime.width j+1)
  have place (i : ℕ) (a : i ∈ s) :
      4 ≤ LocalTime.pos L n j i ∧ LocalTime.pos L n j i + X.depth n ≤ depth L n := by
    have p : i ≤ LocalTime.width j := Nat.le_of_lt_succ (mem_range.mp a)
    have u : LocalTime.pos L n j i ≤ LocalTime.pos L n j (LocalTime.width j) :=
      Nat.add_le_add_left (Nat.mul_le_mul_right _ p) _
    exact ⟨h.1.trans (Nat.le_add_right _ _),by unfold depth; omega⟩
  have e : (mask L X h).given ct (L.β n) (field L X n j k) =
      ∑ i ∈ s, (half j k).coeff i • V i := by
    simp only [field,map_sum,map_smul]
    rfl
  rw [e,Q,bil_sum,form]
  refine sum_congr rfl fun i a => ?_
  rw [map_sum]
  refine sum_congr rfl fun l t => ?_
  rw [map_smul,Columns.sym,map_smul,Columns.sym,smul_eq_mul,smul_eq_mul]
  have g : bil (L.β n) (V i) (V l) = table L X n j (i+l) := by
    rw [table,← sum_pos]
    exact packets _ per lo hi _ _ (X.odd n) (X.odd n)
      (place i a).1 (place i a).2 (place l t).1 (place l t).2
  rw [g]
  ring

#print axioms gram
end Distant.Single.Packet
end Arm
end ObliqueWilson.Time.Shear.Ward
