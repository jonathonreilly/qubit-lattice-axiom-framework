import RadiusNoiseSquare

/-! A forecast omitting the time-four plane cannot see both private links of the shifted clover. -/
noncomputable section
open MeasureTheory YangMills.Wilson Finset
namespace ObliqueWilson.Time.Staple.Radius
open Fold Wave Information Response Shear
open Strip _root_.ObliqueWilson.Time.Staple.Binary
attribute [local instance] Response.countable Response.prob
variable {N : ℕ} [NeZero N] (β : ℝ) {f : Obs G N}

namespace Noise
open Columns

def cell (hn : 8 ≤ N) : Slab N := ⟨3,5,le_rfl,le_rfl,hn⟩
def center (N : ℕ) := slide 2 (4:ZMod N) (clover N)

variable (hn : 8 ≤ N)

theorem on_boundary {g : Obs G N} (h : (cell hn).around.reads g) :
    Separate (slide 2 (-3) g) := by
  intro U u t
  have e (s) : slide 2 (-3) g (stir U (u s) (t true)) =
      slide 2 (-3) g (stir U (u s) (t false)) := by
    apply Band.same_kept (cell hn).depth h
    intro x hx
    have a := ((cell hn).in_around x).mp hx
    change (x 2).val ≤ 3 ∨ 5 ≤ (x 2).val at a
    have k : Pi.single 2 (-3) + x ≠ Tube.axisAt N 2 + Tube.axisAt N 0 := by
      intro b
      have l := congrFun b 2
      simp only [Pi.add_apply,Tube.axisAt,Pi.single_eq_same,
        Pi.single_eq_of_ne (show (2:Fin 4) ≠ 0 by decide),add_zero] at l
      have w : x 2 = ↑(4:ℕ) := by push_cast; linear_combination l
      rw [w,ZMod.val_natCast_of_lt (by omega : 4 < N)] at a
      omega
    have w (r m n : G.Carrier) : Tube.twist U 1 1 1 r m (Pi.single 2 (-3) + x) =
        Tube.twist U 1 1 1 r n (Pi.single 2 (-3) + x) := by
      funext i
      simp only [Tube.twist,Tube.turns,if_neg k]
    exact w (u s) (t true) (t false)
  simp only [delta,e,sub_self]

theorem center_cost {g : Obs G N} (h : (cell hn).around.reads g) (bp : 0 ≤ β) :
    floorCost ≤ (max 1 β)^2 * Q β (center N - g) := by
  have e : slide 2 (-3) (center N) = mark N := by
    rw [center,← slide_add,show (-3:ZMod N)+4=1 by ring]
    rfl
  have a := cost β (by omega : 4 ≤ N) bp (on_boundary hn h)
  rw [← e,← map_sub] at a
  exact a.trans_eq (congrArg ((max 1 β)^2 * ·) (invariant β _ _ _))

#print axioms on_boundary
#print axioms center_cost
end Noise
end ObliqueWilson.Time.Staple.Radius
