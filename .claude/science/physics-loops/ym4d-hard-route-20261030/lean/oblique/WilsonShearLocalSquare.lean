import WilsonShearLocalGrid

/-! On sufficiently refined Wilson tori the signed form is the
second moment of a single combination of conditional predictions. -/
noncomputable section
open MeasureTheory Real Finset StressCharge Filter Topology
namespace ObliqueWilson.Time.Shear.Probe.LocalTime
open Smear

open YangMills.Wilson Fold Wave Response Columns
attribute [local instance] Response.countable Response.prob
variable (L : Mesh) (X : Block L)

theorem as_square (j : ℕ) : ∀ᶠ n in atTop,
    ∃ Y : Obs G (side L n), test L X n j = Q (L.β n) Y := by
  filter_upwards [fits L X j] with n h
  have per : side L n = 2*(L.B n+1) := rfl
  have b : 4 ≤ pos L n j (width j) := h.1.trans (Nat.le_add_right _ _)
  let d := L.B n+1-4
  have lo : 4 ≤ d := by unfold d; omega
  have hi : d+4 ≤ L.B n+1 := by unfold d; omega
  let V (i : ℕ) := packet (L.β n) per lo hi (X.f n) (pos L n j i)
  let s := range (width j+1)
  have place (i : ℕ) (a : i ∈ s) :
      4 ≤ pos L n j i ∧ pos L n j i + X.depth n ≤ d := by
    have p : i ≤ width j := Nat.le_of_lt_succ (mem_range.mp a)
    have u : pos L n j i ≤ pos L n j (width j) :=
      Nat.add_le_add_left (Nat.mul_le_mul_right _ p) _
    exact ⟨h.1.trans (Nat.le_add_right _ _),by unfold d; omega⟩
  refine ⟨∑ i ∈ s, (pulse j).coeff i • V i,?_⟩
  rw [Q,bil_sum,test,form]
  refine sum_congr rfl fun i a => ?_
  rw [map_sum]
  refine sum_congr rfl fun k b => ?_
  rw [map_smul,Columns.sym,map_smul,Columns.sym,smul_eq_mul,smul_eq_mul]
  have g : bil (L.β n) (V i) (V k) = table L X n j (i+k) := by
    rw [table,← sum_pos]
    exact packets _ per lo hi _ _ (X.odd n) (X.odd n)
      (place i a).1 (place i a).2 (place k b).1 (place k b).2
  rw [g]
  ring

theorem pos_test (j : ℕ) : ∀ᶠ n in atTop, 0 ≤ test L X n j := by
  filter_upwards [as_square L X j] with n h
  obtain ⟨Y,eq⟩ := h
  rw [eq]
  exact nonneg _ _

#print axioms as_square
#print axioms pos_test
end ObliqueWilson.Time.Shear.Probe.LocalTime
