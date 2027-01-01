import RadiusOddShift

/-! A shifted Gram entry for the odd source.
The same formula works for all pairs of admissible heights. -/
noncomputable section
open MeasureTheory YangMills.Wilson Finset
namespace ObliqueWilson.Time.Staple.Radius
open Fold Wave Information Response Columns Shear
open Strip _root_.ObliqueWilson.Time.Staple.Binary
attribute [local instance] Response.countable Response.prob
variable {N : ℕ} [NeZero N] (β : ℝ) {f : Obs G N}

namespace LinkMirror
open Overlap.Two

variable {B i j : ℕ} (per : N = 2*B) (bp : 0 ≤ β) (inv : Band.invariant f)
  (h : f ∈ oddSlab)

theorem entry (h : f ∈ oddSlab) (i j : ℕ) :
    bil β (rho (slide 2 (i:ZMod N) f)) (slide 2 (j:ZMod N) f) =
      V β f (i+j+1) := by
  rw [J_slide h,Columns.sym,map_neg,Columns.sym,slide_pair,V]
  congr 2
  push_cast
  ring

include per bp inv h

theorem odd_sign (lo : 1 ≤ i) (hi : i+3 ≤ B) : 0 ≤ V β f (2*i+1) := by
  rw [two_mul,← entry β h]
  exact positive β per (by omega) bp (moved_gauge inv _) (moved_reads per h.1 lo hi)

theorem pair_form (li : 1 ≤ i) (ui : i+3 ≤ B) (lj : 1 ≤ j) (uj : j+3 ≤ B)
    (z : ℝ) : 0 ≤ V β f (2*i+1) - 2*z*V β f (i+j+1) + z^2*V β f (2*j+1) := by
  let a := slide 2 (i:ZMod N) f
  let b := slide 2 (j:ZMod N) f
  have g : Band.invariant (a - z • b) := by
    intro k U
    simp only [a,b,ContinuousMap.sub_apply,ContinuousMap.smul_apply,moved_gauge inv _ k]
  have r : reads B (a - z • b) := by
    intro U W e
    simp only [a,b,ContinuousMap.sub_apply,ContinuousMap.smul_apply,
      moved_reads per h.1 li ui U W e,moved_reads per h.1 lj uj U W e]
  have p : 0 ≤ bil β (rho a - z • rho b) (a - z • b) :=
    positive β per (by omega) bp g r
  rw [map_sub,map_smul,Columns.sym β _ a,Columns.sym β _ b,map_sub,map_sub,map_smul,
    map_smul] at p
  simp only [smul_eq_mul,a,b,Columns.sym β (slide 2 _ f) (rho _),entry β h,add_comm j i,
    ← two_mul] at p
  linarith only [p]

#print axioms entry
#print axioms odd_sign
#print axioms pair_form
end LinkMirror
end ObliqueWilson.Time.Staple.Radius
