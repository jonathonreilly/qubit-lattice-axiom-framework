import RadiusBackArc

/-! Two planes with a variable rate on the return arc. -/
noncomputable section
open MeasureTheory YangMills.Wilson Finset
namespace ObliqueWilson.Time.Staple.Radius
open Fold Wave Information Response Columns Shear
open Strip _root_.ObliqueWilson.Time.Staple.Binary
attribute [local instance] Response.countable Response.prob
variable {N : ℕ} [NeZero N] (β : ℝ) {f : Obs G N}

namespace ReturnPath
open Local

open Shear.Ward.Arm.Mixing
variable {p : ℝ} {B r t : ℕ} (per : N = 2*B)

include per in
theorem back (lo : 4 ≤ t) (hi : t+4 ≤ B) (h : f ∈ oddSlab) (bnd : ∀ U, |f U| ≤ 2)
    (hp : 1 ≤ p) (weak : 16000*|β| * p ≤ 1) :
    V β f (2*t) - Q β ((Staple.plane N t).given ct β f) ≤
      16 * (N:ℝ)^4 / p^(B-t-1) := by
  let D := both (slab per lo hi)
  let A := sourceAndPlane N t
  let H := Staple.plane N t
  have x (i : Site N) : D.has i ↔ (i 2).val = t ∨ (i 2).val = B+t := at_both _ _
  have ha : H.sub A := fun i p => (union_has i t).mpr (Or.inr p)
  have hb : H.sub D := fun i p => (x i).mpr (Or.inl ((on_plane _ _).mp p))
  have a (i) (p : A.has i) (q : ¬ H.has i) : (temporal N).r i ≤ 1 :=
    ((union_has i t).mp p).resolve_right q
  have b (i) (p : D.has i) (q : ¬ H.has i) : B-t ≤ (temporal N).r i := by
    have w := ((x i).mp p).resolve_left (mt (on_plane i t).mpr q)
    change _ ≤ min (i 2).val (N-(i 2).val)
    omega
  rw [← walls β per lo hi h]
  exact added β hp weak (temporal N) ha hb a b (union_reads t h) bnd

include per in
theorem two_planes (low : 4 ≤ r) (rt : r ≤ t) (room : 2*t ≤ B)
    (small : |β| ≤ 1/64000) (hp : 1 ≤ p) (weak : 16000*|β| * p ≤ 1) :
    V β (clover N) (2*t) ≤ rate (t-r)^2 * V β (clover N) (2*r) +
      16 * (N:ℝ)^4 / p^(B-t-1) := by
  have a := near_bound β per low rt room Shear.odd small
  have b := back β per (show 4 ≤ t by omega) (by omega) Shear.odd Shear.bounded hp weak
  linarith only [a,b]

#print axioms back
#print axioms two_planes
end ReturnPath
end ObliqueWilson.Time.Staple.Radius
