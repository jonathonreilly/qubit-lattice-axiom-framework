import RadiusConsecutivePatch

/-! The inward halves lie within the two walls. After recentering neither depends on the upper link in the two-link test. -/
noncomputable section
open MeasureTheory YangMills.Wilson Finset
namespace ObliqueWilson.Time.Staple.Radius
open Fold Wave Information Response Shear
open Strip _root_.ObliqueWilson.Time.Staple.Binary
attribute [local instance] Response.countable Response.prob
variable {N : ℕ} [NeZero N] (β : ℝ) {f : Obs G N}

namespace Noise
open Columns

def inward (N : ℕ) (s : Bool) :=
  slide 2 (4 - (if s then 1 else -1)) (petal N s)

variable (hn : 8 ≤ N) (s : Bool)

theorem inward_reads : (cell hn).closed.reads (inward N s) := by
  intro U W
  let d : ZMod N := if s then 1 else -1
  let v : Site N := Pi.single 2 (4-d)
  apply petal_agree (s:=s) (U:=Fold.move v ((cell hn).closed.join U W)) (W:=Fold.move v U)
  intro x a
  have h : (cell hn).closed.has (v + x) := by
    rw [Slab.in_closed,Pi.add_apply]
    change 3 ≤ (v 2 + x 2).val ∧ (v 2 + x 2).val ≤ 5
    simp only [v,Pi.single_eq_same]
    rcases a with k|⟨k,_⟩
    · rw [k,add_zero]
      cases s
      · rw [show (4-d) = (↑(5:ℕ) : ZMod N) by simp [d]; ring,
          ZMod.val_natCast_of_lt (by omega : 5 < N)]
        omega
      rw [show (4-d) = (↑(3:ℕ) : ZMod N) by simp [d]; ring,
        ZMod.val_natCast_of_lt (by omega : 3 < N)]
      omega
    change x 2 = d at k
    rw [k,sub_add_cancel,show (4:ZMod N) = ↑(4:ℕ) by norm_num,
      ZMod.val_natCast_of_lt (by omega : 4 < N)]
    omega
  exact if_pos h

include hn
omit [NeZero N] in
theorem inward_private : Separate (slide 2 (-3) (inward N s)) := by
  rw [inward,← slide_add]
  let d : ZMod N := if s then 1 else -1
  let v : Site N := Pi.single 2 (-3 + (4-d))
  intro U u t
  have a (b) : petal N s (Fold.move v (stir U (u b) (t true))) =
      petal N s (Fold.move v (stir U (u b) (t false))) := by
    apply petal_agree
    intro x k
    have f : v+x ≠ Tube.axisAt N 2 + Tube.axisAt N 0 := by
      intro w
      have z := Tube.z1 (show 4 ≤ N by omega)
      rcases k with e|⟨_,e⟩
      · have q := congrFun w 2
        simp [v,e,Tube.axisAt] at q
        have r : d = 0 := by linear_combination -q
        cases s <;> simp [d,z] at r
      have q := congrFun w 0
      simp [v,e,Tube.axisAt,Ne.symm z] at q
    have w (m r l : G.Carrier) : Tube.twist U 1 1 1 m r (v+x) =
        Tube.twist U 1 1 1 m l (v+x) := by
      funext i
      simp only [Tube.twist,Tube.turns,if_neg f]
    exact w (u b) (t true) (t false)
  change delta (fun b r => petal N s (Fold.move v (stir U (u b) (t r)))) = _
  simp only [delta,a,sub_self]

#print axioms inward_reads
#print axioms inward_private
end Noise
end ObliqueWilson.Time.Staple.Radius
