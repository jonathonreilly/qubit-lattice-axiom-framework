import RadiusPinUnique

/-! An independent rotation of each distinguished link. Every other outgoing direction is unchanged. -/
noncomputable section
open MeasureTheory YangMills.Wilson Finset
namespace ObliqueWilson.Time.Staple.Radius
open Fold Wave Information Response Shear
open Strip _root_.ObliqueWilson.Time.Staple.Binary
attribute [local instance] Response.countable Response.prob
variable {N : ℕ} [NeZero N] (β : ℝ) {f : Obs G N}

namespace Pin
open Overlap.Two Tangent Spatial.Spin Information.Junction Columns

open Tube
omit [NeZero N]

def twoLinks (U : Field G N) (p q : G.Carrier) : Field G N :=
  fun x j => if j = 2 ∧ x = axisAt N 1 then p * U x j else
    if j = 0 ∧ x = -axisAt N 1 then q * U x j else U x j

variable (U : Field G N) (p q : G.Carrier) (x : Site N)

theorem as_moves :
    twoLinks U p q = changeLinks (Temporal.leg 0 q) (-axisAt N 1)
        (changeLinks (Temporal.leg 2 p) (axisAt N 1) U) := by
  funext y j
  by_cases a : j = 2
  · subst j
    by_cases k : y = axisAt N 1 <;> by_cases l : y = -axisAt N 1 <;>
      simp [twoLinks,changeLinks,Temporal.leg,k,l]
  by_cases b : j = 0
  · subst j
    by_cases k : y = axisAt N 1 <;> by_cases l : y = -axisAt N 1 <;>
      simp [twoLinks,changeLinks,Temporal.leg,k,l]
  by_cases k : y = axisAt N 1 <;> by_cases l : y = -axisAt N 1 <;>
    simp [twoLinks,changeLinks,Temporal.leg,k,l,a,b]

theorem edge_at (a : Fin 4) (s : Bool) (y : Site N) :
    Shear.edge (Fold.move x U) y a s =
      let z := U (x + y + lead N a s) a
      if s then z else z⁻¹ := by
  cases s <;> simp [Shear.edge,lead,axisAt,Fold.move,sub_eq_add_neg,add_assoc]

theorem side_edge {b : Fin 4} (hb : b = 1 ∨ b = 3) (y : Site N) (t : Bool) :
    Shear.edge (Fold.move x (twoLinks U p q)) y b t = Shear.edge (Fold.move x U) y b t := by
  rcases hb with rfl|rfl <;> simp [edge_at,twoLinks]

theorem fixed_electric {b : Fin 4} (hb : b = 1 ∨ b = 3) {s t : Bool}
    (miss : ¬reaches (axisAt N 1) x 2 b s t) :
    plaquette (Fold.move x (twoLinks U p q)) 2 b s t = plaquette (Fold.move x U) 2 b s t := by
  rw [plaquette,plaquette,side_edge _ _ _ _ hb,side_edge _ _ _ _ hb]
  have k := not_or.mp miss
  simp [edge_at,twoLinks,k.1,k.2]

theorem fixed_magnetic {b : Fin 4} (hb : b = 1 ∨ b = 3) {u v : Bool}
    (miss : ¬reaches (-axisAt N 1) x 0 b u v) :
    plaquette (Fold.move x (twoLinks U p q)) 0 b u v = plaquette (Fold.move x U) 0 b u v := by
  rw [plaquette,plaquette,side_edge _ _ _ _ hb,side_edge _ _ _ _ hb]
  have k := not_or.mp miss
  simp [edge_at,twoLinks,k.1,k.2]

#print axioms as_moves
#print axioms edge_at
#print axioms side_edge
#print axioms fixed_electric
#print axioms fixed_magnetic
end Pin
end ObliqueWilson.Time.Staple.Radius
