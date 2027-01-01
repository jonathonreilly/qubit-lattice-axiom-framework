import StapleNear

/-! The second plane can be added with an error decreasing
exponentially in the length of the return path. -/
noncomputable section
open MeasureTheory YangMills.Wilson Finset
namespace ObliqueWilson.Time.Staple
open Fold Wave Information Response Columns Shear
attribute [local instance] Response.countable Response.prob
variable {N : ℕ} [NeZero N] (β : ℝ) {f : Obs G N}
open Shear.Ward.Arm.Mixing

def sourceAndPlane (N : ℕ) [NeZero N] (t : ℕ) :=
  times N (fun i => min i (N-i) ≤ 1 ∨ i = t)

theorem union_has (x : Site N) (t : ℕ) :
    (sourceAndPlane N t).has x ↔ (temporal N).r x ≤ 1 ∨ (plane N t).has x := by
  rw [on_plane]
  exact at_time (fun i => min i (N-i) ≤ 1 ∨ i = t) _

theorem union_reads (t : ℕ) (h : f ∈ oddSlab) :
    (sourceAndPlane N t).reads f := by
  intro U V
  refine h.1 _ _ ?_
  intro x hx
  have e : radius (0:ZMod N) = 0 := by simp [radius]
  have l : radius (x 2) ≤ 1 := by
    rcases hx with a|a|a <;> rw [a]
    · have z := (radius_step (-1:ZMod N)).2
      simpa [e] using z
    · omega
    · simpa [e] using (radius_step (0:ZMod N)).1
  have a := (union_has x t).mpr (Or.inl l)
  unfold Region.has at a
  simp only [sew,a,↓reduceIte]

variable {B r t : ℕ} (per : N = 2*B) (lo : 4 ≤ t) (hi : t+4 ≤ B)
  (h : f ∈ oddSlab) (small : |β| ≤ 1/64000)

include per lo hi h small in
theorem far_bound :
    let q := Q β ((plane N t).given ct β f)
    V β f (2*t) - q ≤ rate (B-t-1)^2 * (Q β f - q) := by
  let D := both (slab per lo hi)
  let A := sourceAndPlane N t
  let H := plane N t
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
  exact conditional ct β (su_bound 2 (by decide)) small _ ha hb a b (union_reads t h)

include per h small in
theorem moving (low : 4 ≤ r) (rt : r ≤ t) (room : 2*t ≤ B) :
    V β f (2*t) ≤ rate (t-r)^2 * V β f (2*r) + rate (B-t-1)^2 * Q β f := by
  have a := near_bound β per low rt room h small
  have b := far_bound β per (show 4 ≤ t by omega) (by omega) h small
  dsimp only at b
  linarith only [a,b,mul_nonneg (sq_nonneg (rate (B-t-1))) (Columns.nonneg β
    ((plane N t).given ct β f))]

#print axioms far_bound
#print axioms moving
end ObliqueWilson.Time.Staple
