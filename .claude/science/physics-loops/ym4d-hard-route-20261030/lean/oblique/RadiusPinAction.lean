import RadiusPinLinks

/-! Write the two-link difference as the signed sum over individual pairs of oriented plaquettes. -/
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

variable (U : Field G N) (p q : Bool → G.Carrier)

def change (F : Field G N → ℝ) := Noise.delta fun i j => F (twoLinks U (p i) (q j))

def piece (x : Site N) (b : Fin 4) (s t u v : Bool) (V : Field G N) :=
  contraction (plaquette (Fold.move x V) 2 b s t) (plaquette (Fold.move x V) 0 b u v)

def contrast (x : Site N) (b : Fin 4) :=
  alt fun s t => alt fun u v => change U p q (piece x b s t u v)

theorem alt_change (F : Bool → Bool → Field G N → ℝ) :
    change U p q (fun V => alt fun a b => F a b V) = alt fun a b => change U p q (F a b) := by
  unfold change Noise.delta alt
  ring

theorem clover_change (x : Site N) :
    change U p q (tr x (clover N)) = contrast U p q x 1 + contrast U p q x 3 := by
  have a (b : Fin 4) :
      change U p q (fun V => term (Fold.move x V) b) = contrast U p q x b := by
    let F := fun s t V => alt fun u v => piece x b s t u v V
    rw [show (fun V => term (Fold.move x V) b) = (fun V => alt fun s t => F s t V) by rfl,
      alt_change]
    refine congrArg alt ?_
    funext s t
    exact alt_change U p q (piece x b s t)
  rw [← a,← a]
  change change U p q (fun V => term (Fold.move x V) 1 + term (Fold.move x V) 3) = _
  unfold change Noise.delta
  ring

theorem vanish_piece (hn : 5 ≤ N) (x : Site N) {b : Fin 4} (hb : b = 1 ∨ b = 3)
    (s t u v : Bool)
    (ne : ¬(x = 0 ∧ b = 1 ∧ s = true ∧ t = true ∧ u = true ∧ v = false)) :
    change U p q (piece x b s t u v) = 0 := by
  by_cases e : reaches (axisAt N 1) x 2 b s t
  · have m : ¬reaches (-axisAt N 1) x 0 b u v := fun h => ne (only_one hn e h)
    have w (i j) : plaquette (Fold.move x (twoLinks U (p i) (q j))) 2 b s t =
        plaquette (Fold.move x (twoLinks U (p i) 1)) 2 b s t := by
      rw [plaquette,plaquette,side_edge _ _ _ _ hb,side_edge _ _ _ _ hb,
        side_edge _ _ _ _ hb,side_edge _ _ _ _ hb]
      simp [edge_at,twoLinks]
    simp only [change,Noise.delta,piece,fixed_magnetic U _ _ x hb m,w,sub_self]
  have w (i j) : plaquette (Fold.move x (twoLinks U (p i) (q j))) 0 b u v =
      plaquette (Fold.move x (twoLinks U 1 (q j))) 0 b u v := by
    rw [plaquette,plaquette,side_edge _ _ _ _ hb,side_edge _ _ _ _ hb,
      side_edge _ _ _ _ hb,side_edge _ _ _ _ hb]
    simp [edge_at,twoLinks]
  simp only [change,Noise.delta,piece,fixed_electric U _ _ x hb e,w,sub_self]

#print axioms alt_change
#print axioms clover_change
#print axioms vanish_piece
end Pin
end ObliqueWilson.Time.Staple.Radius
