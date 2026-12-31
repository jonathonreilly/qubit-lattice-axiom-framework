import WilsonShearEnvelope

/-! The exact Hankel functional of the Wilson block. The common
walls need only contain translates up to the order of the form. -/
noncomputable section
open MeasureTheory Real Finset StressCharge Filter Topology
namespace ObliqueWilson.Time.Shear.Probe.LocalTime
open Smear
namespace Moments
open Polynomial
open YangMills.Wilson Fold Wave Response Columns
attribute [local instance] Response.countable Response.prob
variable (L : Mesh) (X : Block L)

def row (n a l i : ℕ) :=
  Probe.pair (L.β n) (X.f n) (X.f n) (2*a+i*l)

theorem predicted {n a l d : ℕ} (ha : 4 ≤ a)
    (space : a+d*l+X.depth n+4 ≤ L.B n+1) :
    Positive (functional (row L X n a l)) d := by
  have per : side L n = 2*(L.B n+1) := rfl
  let w := L.B n+1-4
  have lo : 4 ≤ w := by unfold w; omega
  have hi : w+4 ≤ L.B n+1 := by unfold w; omega
  let V (i : ℕ) := packet (L.β n) per lo hi (X.f n) (a+i*l)
  let s := range (d+1)
  have place (i : ℕ) (u : i ∈ s) : a+i*l+X.depth n ≤ w := by
    have b := Nat.mul_le_mul_right l (Nat.le_of_lt_succ (mem_range.mp u))
    unfold w
    omega
  intro p hp
  rw [hankel _ p hp]
  apply (nonneg (L.β n) (∑ i ∈ s, p.coeff i • V i)).trans_eq
  rw [Q,bil_sum]
  refine sum_congr rfl fun i h => ?_
  rw [map_sum]
  refine sum_congr rfl fun k b => ?_
  rw [map_smul,Columns.sym,map_smul,Columns.sym,smul_eq_mul,smul_eq_mul]
  have y : bil (L.β n) (V i) (V k) = row L X n a l (i+k) := by
    rw [row,show 2*a+(i+k)*l = a+i*l+(a+k*l) by ring]
    exact packets _ per lo hi _ _ (X.odd n) (X.odd n)
      (by omega) (place i h) (by omega) (place k b)
  rw [y]
  ring

theorem finite {n a l j : ℕ} (ha : 4 ≤ a)
    (space : a+spanDegree j*l+X.depth n+4 ≤ L.B n+1) :
    form j (fun i => row L X n a l (2*before j + 2*i)) ≤
      row L X n a l (2*spanDegree j) + fee j * row L X n a l 0 :=
  reduction j _ (predicted L X ha space)

#print axioms predicted
#print axioms finite
end Moments
end ObliqueWilson.Time.Shear.Probe.LocalTime
